"""Run small, repeatable tests. No network, paid calls or model downloads."""
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
import engine

class LogicTests(unittest.TestCase):
    def test_tracking_removed_and_slide_kept(self):
        self.assertEqual(engine.public_url("https://www.instagram.com/p/ABC/?img_index=5&utm_source=x"),"https://www.instagram.com/p/ABC/?img_index=5")
    def test_time_and_fragment_kept(self):
        self.assertEqual(engine.public_url("https://youtube.com/watch?v=abc&t=12#part"),"https://youtube.com/watch?v=abc&t=12#part")
    def test_reject_unsafe_urls(self):
        for url in ["file:///etc/passwd","http://127.0.0.1/","http://[::1]/","http://169.254.169.254/","http://localhost/","https://user:pw@example.com/","https://example.com/?token=abc","http://0x7f000001/","https://a.internal/","http://127.1/"]:
            with self.subTest(url=url),self.assertRaises(ValueError):engine.public_url(url)
    def test_registry(self):
        self.assertEqual(engine.route("https://www.instagram.com/reel/ABC/")["platform"],"Instagram")
        self.assertEqual(engine.route("https://example.org/")["platform"],"other")
        self.assertEqual(engine.route("https://instagram.com.example.org/")["platform"],"other")
    def test_budget(self):
        self.assertTrue(engine.budget(2000,1990,10)["allowed"])
        self.assertFalse(engine.budget(2000,1990,11)["allowed"])
        self.assertFalse(engine.budget(2000,0,None)["allowed"])
        with self.assertRaises(ValueError):engine.budget(100,-1,0)
    def test_samples(self):
        x=engine.samples(10,3,3);self.assertEqual(x[0],10);self.assertLess(x[-1],13)
        self.assertEqual(len(x),3)
        with self.assertRaises(ValueError):engine.samples(0,1,0)
    def test_volume(self):
        self.assertEqual(engine.parse_volume("mean_volume: -91.0 dB\nmax_volume: -91.0 dB")["classification"],"at_s16_silence_floor")
        self.assertEqual(engine.parse_volume("max_volume: -10.0 dB")["classification"],"signal_present_speech_unknown")
        self.assertEqual(engine.parse_volume("")["classification"],"unknown")
    def test_scenes(self):
        x=engine.parse_scenes("frame:0 pts:20 pts_time:1.5\nlavfi.scene_score=0.4",10)
        self.assertEqual(x,[{"time_seconds":11.5,"kind":"candidate_visual_change"}])
    def test_bad_manifest(self):
        m={"engine_version":engine.VERSION,"processing_status":"complete","review_status":"pending_human_or_agent_review","slides":[{"slide":1,"status":"missing"}]}
        self.assertTrue(engine.validate(m))
    def test_cache_integrity(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); p=root/"a.txt";p.write_text("good")
            m={"cache_key":"abc","processing_status":"complete","artifacts":[engine.file_record(p,root)]}
            self.assertTrue(engine.valid_cache(m,root,"abc"))
            p.write_text("bad");self.assertFalse(engine.valid_cache(m,root,"abc"))

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),"FFmpeg/ffprobe missing")
class MediaTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
        self.clip=self.root/"clip.mp4"
        # Two coloured shots, no speech, an actual silent audio stream.
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=c=red:s=160x120:r=10:d=1","-f","lavfi","-i","color=c=blue:s=160x120:r=10:d=1","-f","lavfi","-i","anullsrc=r=16000:cl=mono","-filter_complex","[0:v][1:v]concat=n=2:v=1:a=0[v]","-map","[v]","-map","2:a","-t","2","-c:v","mpeg4","-c:a","aac","-y",str(self.clip)],check=True,capture_output=True)
    def tearDown(self):self.tmp.cleanup()
    def test_silent_video_frames_changes_and_cache(self):
        out=self.root/"out"; m=engine.media(self.clip,out,frames=3,asr=True)
        self.assertEqual(m["processing_status"],"complete",m)
        self.assertEqual(m["audio"]["classification"],"at_s16_silence_floor")
        self.assertEqual(m["asr"]["status"],"skipped_silence_floor")
        self.assertEqual(len(m["frames"]),3)
        self.assertTrue(m["candidate_visual_changes"],m)
        self.assertEqual(engine.validate(m),[])
        self.assertTrue(engine.media(self.clip,out,frames=3,asr=True,reuse=True)["cache_hit"])
        (out/m["frames"][0]["file"]).write_bytes(b"corrupt")
        with self.assertRaises(ValueError):engine.media(self.clip,out,frames=3,asr=True,reuse=True)
    def test_audio_only_signal_is_not_claimed_speech(self):
        p=self.root/"tone.wav"
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","sine=frequency=440:duration=1","-y",str(p)],check=True)
        m=engine.media(p,self.root/"audio")
        self.assertIsNone(m["video"]);self.assertEqual(m["frames"],[])
        self.assertEqual(m["audio"]["classification"],"signal_present_speech_unknown")
        self.assertEqual(m["asr"]["status"],"not_requested")
    def test_no_audio_stream(self):
        p=self.root/"noaudio.mp4"
        subprocess.run(["ffmpeg","-v","error","-i",str(self.clip),"-an","-c:v","copy","-y",str(p)],check=True)
        m=engine.media(p,self.root/"noaudio",frames=2,asr=True)
        self.assertEqual(m["audio"]["classification"],"no_audio_stream")
        self.assertEqual(m["asr"]["status"],"skipped_no_audio")
    def test_carousel_mixed_with_gap(self):
        p=self.root/"still.jpg"
        subprocess.run(["ffmpeg","-v","error","-i",str(self.clip),"-frames:v","1","-y",str(p)],check=True)
        spec=self.root/"slides.json";spec.write_text(json.dumps([{"kind":"image","file":p.name},{"kind":"missing"},{"kind":"video","file":self.clip.name}]))
        m=engine.carousel(spec,self.root/"carousel",frames=2)
        self.assertEqual([x["slide"] for x in m["slides"]],[1,2,3])
        self.assertEqual([x["status"] for x in m["slides"]],["prepared","missing","prepared"])
        self.assertEqual(m["processing_status"],"partial")
        self.assertEqual(engine.validate(m),[])
    def test_window(self):
        m=engine.media(self.clip,self.root/"window",start=.5,duration=.75,frames=2)
        self.assertEqual(m["window"],{"start":.5,"duration":.75})
        self.assertEqual(m["frames"][0]["requested_time_seconds"],.5)
    def test_video_ends_before_audio(self):
        p=self.root/"tail.mp4"
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=c=red:s=160x120:r=10:d=1.5","-f","lavfi","-i","anullsrc=r=16000:cl=mono","-t","2","-c:v","mpeg4","-c:a","aac","-y",str(p)],check=True,capture_output=True)
        m=engine.media(p,self.root/"tail",frames=3)
        self.assertEqual(m["processing_status"],"complete",m)
        self.assertTrue(m["frames"][-1]["seek_fallback"])
        self.assertLess(m["frames"][-1]["requested_time_seconds"],m["frames"][-1]["original_target_seconds"])
    def test_invalid_file(self):
        with self.assertRaises(ValueError):engine.media("https://example.org/video.mp4",self.root/"invalid")

if __name__=="__main__":unittest.main()
