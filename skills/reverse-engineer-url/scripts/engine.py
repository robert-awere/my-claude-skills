#!/usr/bin/env python3
"""Measure authorised local media. This tool never downloads URLs or buys credits."""
import argparse
import hashlib
import ipaddress
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qsl, urlencode, urlunsplit

VERSION = "1.1.0"
MAX_BYTES = 200 * 1024 * 1024
TRACKING = {"fbclid", "gclid", "igsh", "igshid", "mc_cid", "mc_eid"}
SECRET = re.compile(r"token|signature|credential|password|api.?key|authorization|^sig$|^key$|^x-amz-|^x-goog-", re.I)
HERE = Path(__file__).resolve().parent

def run(args, timeout=120):
    return subprocess.run(args, check=True, capture_output=True, text=True, timeout=timeout)

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def write_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")

def public_url(value):
    """Check URL shape only. The fetching tool must also check DNS and every redirect."""
    if any(ord(c) < 33 or ord(c) == 127 for c in value) or "\\" in value:
        raise ValueError("Invalid URL characters.")
    p = urlsplit(value)
    if p.scheme not in ("http", "https") or not p.hostname or p.username or p.password:
        raise ValueError("Use a public HTTP(S) URL without credentials.")
    host = p.hostname.lower().rstrip(".")
    try:
        addr = ipaddress.ip_address(host)
    except ValueError:
        addr = None
    if (addr is not None and not addr.is_global) or "." not in host and addr is None or host == "localhost" or host.endswith((".localhost", ".local", ".internal", ".test", ".onion")):
        raise ValueError("Local or non-public address.")
    if "%" in host or (addr is None and (re.fullmatch(r"[0-9.]+", host) or host.startswith("0x"))):
        raise ValueError("Ambiguous address.")
    if p.port not in (None, 80, 443):
        raise ValueError("Non-standard port requires a separate approved workflow.")
    pairs = parse_qsl(p.query, keep_blank_values=True)
    if any(SECRET.search(k) for k, _ in pairs):
        raise ValueError("Do not put signed or secret URLs in a public record.")
    pairs = [(k,v) for k,v in pairs if not (k.lower().startswith("utm_") or k.lower() in TRACKING)]
    return urlunsplit((p.scheme, p.netloc, p.path or "/", urlencode(pairs), p.fragment))

def route(url):
    clean = public_url(url)
    host = urlsplit(clean).hostname.lower().rstrip(".")
    registry = json.loads((HERE / "platforms.json").read_text())
    for item in registry["platforms"]:
        if any(host == d or host.endswith("." + d) for d in item["domains"]):
            return {"canonical_url": clean, "platform": item["name"], "routes": item["routes"], "tested": item["tested"], "note": "URL shape checked only; no request made. Confirm DNS, redirects, access and cost before fetching."}
    return {"canonical_url": clean, "platform": "other", "routes": registry["default"], "tested": "unverified", "note": "URL shape checked only; no request made."}

def budget(cap_cents, spent_cents, next_cents):
    """USD cents only. Unknown price is not approval; credit units stay separate."""
    if any(type(x) is not int or x < 0 for x in (cap_cents, spent_cents)):
        raise ValueError("Cap and spend must be non-negative integer cents.")
    if next_cents is not None and (type(next_cents) is not int or next_cents < 0):
        raise ValueError("Next cost must be non-negative integer cents or unknown.")
    allowed = next_cents is not None and spent_cents + next_cents <= cap_cents
    return {"allowed": allowed, "cap_cents": cap_cents, "spent_cents": spent_cents, "next_cents": next_cents, "reason": "within cap" if allowed else "unknown price" if next_cents is None else "over cap"}

def local_file(value):
    raw = Path(value).expanduser()
    if raw.is_symlink() or not raw.is_file():
        raise ValueError("Provide an existing local file, not a URL or symlink.")
    path = raw.resolve()
    if not 0 < path.stat().st_size <= MAX_BYTES:
        raise ValueError("File is empty or over the 200 MiB limit.")
    return path

def probe(path):
    # Disable network protocols even if a local file refers to remote assets.
    return json.loads(run(["ffprobe","-v","error","-protocol_whitelist","file,pipe","-show_streams","-show_format","-of","json",str(path)]).stdout)

def parse_duration(info):
    try:
        d = float(info["format"]["duration"])
    except (KeyError, ValueError, TypeError):
        raise ValueError("Media has no measurable duration.")
    if not math.isfinite(d) or d <= 0:
        raise ValueError("Media has no positive duration.")
    return d

def samples(start, duration, count):
    if not math.isfinite(start) or not math.isfinite(duration) or start < 0 or duration <= 0 or not 1 <= count <= 60:
        raise ValueError("Invalid frame sampling settings.")
    end = start + max(0, duration - min(.15, duration/2))
    if count == 1:
        return [round(start, 6)]
    return [round(start + i*(end-start)/(count-1), 6) for i in range(count)]

def parse_volume(stderr):
    def val(name):
        m = re.search(name + r":\s*(-?\d+(?:\.\d+)?)\s*dB", stderr)
        return float(m.group(1)) if m else None
    mean, peak = val("mean_volume"), val("max_volume")
    return {"mean_dbfs": mean, "peak_dbfs": peak, "classification": "unknown" if peak is None else "at_s16_silence_floor" if peak <= -90.9 else "signal_present_speech_unknown"}

def parse_scenes(output, start):
    rows = []
    for line in output.splitlines():
        m = re.search(r"pts_time:([0-9.eE+-]+)", line)
        if m:
            t = float(m.group(1))
            if math.isfinite(t) and t >= 0:
                rows.append({"time_seconds": round(start+t, 3), "kind": "candidate_visual_change"})
    return rows

def file_record(path, out):
    return {"file": str(path.relative_to(out)), "sha256": digest(path), "bytes": path.stat().st_size}

def valid_cache(manifest, out, key):
    if manifest.get("cache_key") != key or manifest.get("processing_status") != "complete":
        return False
    artifacts = manifest.get("artifacts", [])
    if not isinstance(artifacts, list):
        return False
    try:
        for a in artifacts:
            p = (out / a["file"]).resolve()
            if not p.is_relative_to(out.resolve()) or not p.is_file() or digest(p) != a["sha256"]:
                return False
    except (OSError, KeyError, TypeError):
        return False
    return True

def media(source, out, *, frames=12, threshold=.12, start=0., duration=None, asr=False, model="base", language=None, allow_model_download=False, reuse=False):
    source = local_file(source)
    if not 1 <= frames <= 60 or not 0 <= threshold <= 1 or not math.isfinite(start) or start < 0:
        raise ValueError("Invalid frame, scene threshold or start settings.")
    if duration is not None and (not math.isfinite(duration) or duration <= 0 or duration > 600):
        raise ValueError("Duration must be between 0 and 600 seconds.")
    if model not in ("tiny","base","small","medium","large-v3","turbo"):
        raise ValueError("Choose a supported multilingual model name.")
    if language is not None and not re.fullmatch(r"[a-z]{2,3}", language):
        raise ValueError("Use a short language code, e.g. en or es.")
    info = probe(source)
    total = parse_duration(info)
    if start >= total:
        raise ValueError("Start is beyond the end of the media.")
    span = min(total-start, duration) if duration is not None else total-start
    if span > 600:
        raise ValueError("Use --duration up to 600 seconds for long media; analyse more windows separately.")
    streams = info.get("streams", [])
    video = next((s for s in streams if s.get("codec_type")=="video" and not s.get("disposition",{}).get("attached_pic")), None)
    audio = next((s for s in streams if s.get("codec_type")=="audio"), None)
    if not video and not audio:
        raise ValueError("No audio or video stream found.")
    options = dict(frames=frames, threshold=threshold, start=start, duration=span, asr=asr, model=model, language=language)
    source_hash = digest(source)
    key = hashlib.sha256(json.dumps([VERSION,source_hash,options],sort_keys=True).encode()).hexdigest()
    out = Path(out).expanduser().resolve()
    mp = out / "manifest.json"
    if out.exists():
        if reuse and mp.is_file():
            old = json.loads(mp.read_text(encoding="utf-8"))
            if valid_cache(old,out,key):
                return dict(old, cache_hit=True)
        if any(out.iterdir()):
            raise ValueError("Output folder is not empty or cache is invalid; choose a fresh folder.")
    out.mkdir(parents=True,exist_ok=True)
    result = {"engine_version":VERSION,"source_sha256":source_hash,"source_bytes":source.stat().st_size,
              "cache_key":key,"cache_hit":False,"media_duration_seconds":total,"window":{"start":start,"duration":span},
              "video":None,"audio":{"classification":"no_audio_stream"},"asr":{"status":"not_requested" if not asr else "not_run"},
              "frames":[],"candidate_visual_changes":[],"artifacts":[],"limitations":[],"processing_status":"complete",
              "review_status":"pending_human_or_agent_review","cost":{"external_paid_calls":0,"usd_cents":0,"note":"Local processing only; host compute or model-download charges may apply separately."}}
    ff = ["ffmpeg","-hide_banner","-nostdin","-protocol_whitelist","file,pipe"]
    def record(p):
        a=file_record(p,out); result["artifacts"].append(a); return a
    def failure(message):
        result["processing_status"]="partial";result["limitations"].append(message)
    if video:
        result["video"]={k:video.get(k) for k in ("width","height","r_frame_rate","avg_frame_rate","codec_name")}
        for i,t in enumerate(samples(start,span,frames),1):
            p=out / ("frame_%03d.jpg"%i)
            # Container duration can include audio after the last video frame.
            # Seek slightly earlier if the requested position cannot be decoded.
            decoded = False
            for seek in dict.fromkeys([t,max(start,t-.5),max(start,t-1.0)]):
                try:
                    p.unlink(missing_ok=True)
                    run(ff+["-loglevel","error","-ss",str(seek),"-i",str(source),"-map","0:"+str(video["index"]),"-frames:v","1","-vf","scale=480:-2","-y",str(p)])
                    if not p.is_file() or not p.stat().st_size: raise ValueError("No frame")
                    result["frames"].append({"requested_time_seconds":seek,"original_target_seconds":t,"seek_fallback":seek!=t,**record(p)})
                    decoded=True
                    break
                except (subprocess.SubprocessError,ValueError):
                    continue
            if not decoded:
                failure("Frame "+str(i)+" could not be decoded after bounded earlier seeks.")
        try:
            s=run(ff+["-loglevel","error","-ss",str(start),"-t",str(span),"-i",str(source),"-map","0:"+str(video["index"]),"-vf","select='gt(scene,"+str(threshold)+")',metadata=print:file=-","-an","-f","null","-"])
            result["candidate_visual_changes"]=parse_scenes(s.stdout,start)
            result["scene_detection"]={"threshold":threshold,"status":"measured","note":"Candidate changes, not confirmed cuts."}
        except subprocess.SubprocessError:
            result["scene_detection"]={"status":"failed"};failure("Scene detection failed.")
        result["limitations"].append("Frame times are requested seek positions. A person or vision model must inspect actual images and confirm edits.")
    if audio:
        wav=out/"speech.wav"
        try:
            run(ff+["-loglevel","error","-ss",str(start),"-t",str(span),"-i",str(source),"-map","0:"+str(audio["index"]),"-vn","-ac","1","-ar","16000","-c:a","pcm_s16le","-y",str(wav)])
            record(wav)
            v=run(ff+["-i",str(wav),"-af","volumedetect","-f","null","-"])
            result["audio"]=parse_volume(v.stderr)
            # Mono can cancel stereo signals. Measure the original channels as well.
            original=run(ff+["-ss",str(start),"-t",str(span),"-i",str(source),"-map","0:"+str(audio["index"]),"-vn","-af","volumedetect","-f","null","-"])
            measured=parse_volume(original.stderr)
            result["audio"]["original_channels"]=measured
            result["audio"]["classification"]=measured["classification"]
            if measured["classification"]=="unknown": failure("Original audio level not measured.")
        except subprocess.SubprocessError:
            result["audio"]={"classification":"unknown"};failure("Audio extraction or level measurement failed.")
        if asr:
            if result["audio"]["classification"]=="at_s16_silence_floor":
                result["asr"]={"status":"skipped_silence_floor"}
            elif result["audio"]["classification"]=="unknown" or not wav.is_file():
                result["asr"]={"status":"blocked"};failure("No verified audio for transcription.")
            else:
                try:
                    from faster_whisper import WhisperModel
                    m=WhisperModel(model,device="cpu",compute_type="int8",local_files_only=not allow_model_download)
                    segs,lang=m.transcribe(str(wav),language=language,beam_size=5,word_timestamps=True,condition_on_previous_text=False)
                    rows=[]
                    for s in segs:
                        rows.append({"start":round(start+s.start,3),"end":round(start+s.end,3),"text":s.text,"avg_logprob":s.avg_logprob,"needs_review":True})
                    p=out/"transcript.json";write_json(p,rows);record(p)
                    result["asr"]={"status":"transcribed_unreviewed" if rows else "no_segments_speech_unknown","detected_language":lang.language,"language_probability":lang.language_probability,"segments":len(rows),"model":model,"file":p.name,"note":"Not a verified transcript; cross-check language switches, names and visible text."}
                    if not rows:failure("No ASR segments; silence or music cannot be assumed.")
                except Exception as e:
                    result["asr"]={"status":"failed","error_type":type(e).__name__};failure("Speech recognition unavailable or failed. Check local model and dependencies.")
        else:
            result["asr"]={"status":"not_requested"}
    elif asr:
        result["asr"]={"status":"skipped_no_audio"}
    write_json(mp,result)
    return result

def carousel(spec, out, *, frames=3, asr=False, allow_model_download=False, reuse=False):
    # The agent supplies the original ordered slots; missing media remains a gap.
    spec=Path(spec)
    items=json.loads(spec.read_text(encoding="utf-8"))
    if not isinstance(items,list) or not 1 <= len(items) <= 50:
        raise ValueError("Carousel must be a list of 1–50 ordered slots.")
    out=Path(out).resolve()
    if out.exists() and any(out.iterdir()):raise ValueError("Use a fresh carousel output folder.")
    out.mkdir(parents=True,exist_ok=True)
    result={"engine_version":VERSION,"slides":[],"review_status":"pending_human_or_agent_review"}
    for i,item in enumerate(items,1):
        row={"slide":i,"status":"missing"}
        if not isinstance(item,dict) or item.get("kind") not in ("image","video","missing"):
            row["status"]="invalid_slot"
        elif item["kind"]!="missing":
            try:
                p=Path(item["file"]);p=p if p.is_absolute() else spec.parent/p
                if item["kind"]=="image":
                    p=local_file(p)
                    # Copy a decoded still, not an arbitrary untrusted file.
                    dest=out/("slide_%03d.jpg"%i)
                    run(["ffmpeg","-v","error","-nostdin","-protocol_whitelist","file,pipe","-i",str(p),"-map","0:v:0","-frames:v","1","-vf","scale=480:-2","-y",str(dest)])
                    if not dest.is_file():raise ValueError("Image not decoded")
                    row.update(status="prepared",kind="image",artifact=file_record(dest,out))
                else:
                    folder=out/("slide_%03d"%i)
                    m=media(p,folder,frames=frames,asr=asr,allow_model_download=allow_model_download)
                    row.update(status="prepared" if m["processing_status"]=="complete" else "partial",kind="video",manifest=str((folder/"manifest.json").relative_to(out)),duration=m["media_duration_seconds"])
            except (OSError,KeyError,ValueError,subprocess.SubprocessError) as e:
                row.update(status="failed",error_type=type(e).__name__)
        result["slides"].append(row)
    result["processing_status"]="complete" if all(r["status"]=="prepared" for r in result["slides"]) else "partial"
    write_json(out/"carousel.json",result)
    return result

def validate(data):
    errors=[]
    if not isinstance(data,dict):return ["Manifest must be an object."]
    if data.get("engine_version")!=VERSION:errors.append("Wrong engine version.")
    if data.get("processing_status") not in ("complete","partial"):errors.append("Missing processing status.")
    if data.get("review_status")!="pending_human_or_agent_review":errors.append("Processing does not prove visual or speech review.")
    if "slides" in data:
        rows=data["slides"]
        if not isinstance(rows,list) or not rows or any(not isinstance(r,dict) or r.get("slide")!=i for i,r in enumerate(rows,1)):errors.append("Slides must retain their original order.")
        elif data.get("processing_status")=="complete" and any(r.get("status")!="prepared" for r in rows):errors.append("Missing slides cannot be complete.")
    else:
        for key in ("source_sha256","window","frames","audio","asr","artifacts"):
            if key not in data:errors.append("Missing "+key+".")
        if data.get("asr",{}).get("status")=="failed" and data.get("processing_status")=="complete":errors.append("Failed ASR cannot be complete.")
        if data.get("video") and not data.get("frames") and data.get("processing_status")=="complete":errors.append("Video without frames cannot be complete.")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    sub.add_parser("doctor",help="Check which tools are installed.")
    p=sub.add_parser("route",help="Suggest a route; no network request.");p.add_argument("url")
    p=sub.add_parser("budget",help="Check a price against a cap in USD cents.");p.add_argument("--cap",type=int,required=True);p.add_argument("--spent",type=int,default=0);p.add_argument("--next",type=int)
    p=sub.add_parser("media",help="Prepare evidence from an authorised local audio or video file.");p.add_argument("file");p.add_argument("--out",required=True);p.add_argument("--frames",type=int,default=12);p.add_argument("--threshold",type=float,default=.12);p.add_argument("--start",type=float,default=0);p.add_argument("--duration",type=float);p.add_argument("--asr",action="store_true");p.add_argument("--model",default="base");p.add_argument("--language");p.add_argument("--allow-model-download",action="store_true");p.add_argument("--reuse",action="store_true")
    p=sub.add_parser("carousel",help="Prepare ordered local image/video slots.");p.add_argument("spec");p.add_argument("--out",required=True);p.add_argument("--frames",type=int,default=3);p.add_argument("--asr",action="store_true");p.add_argument("--allow-model-download",action="store_true")
    p=sub.add_parser("validate",help="Check manifest structure, not truth of analysis.");p.add_argument("manifest")
    a=parser.parse_args()
    try:
        if a.command=="doctor":
            from importlib.util import find_spec
            result={"engine_version":VERSION,"python":sys.version.split()[0],"ffmpeg":bool(shutil.which("ffmpeg")),"ffprobe":bool(shutil.which("ffprobe")),"faster_whisper":find_spec("faster_whisper") is not None,"note":"An installed package does not prove that a speech model or browser is available."}
        elif a.command=="route":result=route(a.url)
        elif a.command=="budget":result=budget(a.cap,a.spent,a.next)
        elif a.command=="media":
            result=media(a.file,a.out,frames=a.frames,threshold=a.threshold,start=a.start,duration=a.duration,asr=a.asr,model=a.model,language=a.language,allow_model_download=a.allow_model_download,reuse=a.reuse)
        elif a.command=="carousel":result=carousel(a.spec,a.out,frames=a.frames,asr=a.asr,allow_model_download=a.allow_model_download)
        else:
            errors=validate(json.loads(Path(a.manifest).read_text(encoding="utf-8")))
            print(json.dumps({"valid":not errors,"errors":errors},indent=2));return 0 if not errors else 2
        print(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False))
        return 2 if result.get("processing_status")=="partial" or result.get("allowed") is False else 0
    except (ValueError,OSError,subprocess.SubprocessError,KeyError,TypeError) as e:
        print(json.dumps({"error":type(e).__name__,"message":str(e)[:500]},ensure_ascii=False),file=sys.stderr);return 2

if __name__=="__main__":
    sys.exit(main())
