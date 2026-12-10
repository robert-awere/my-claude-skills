# Validation — V1.1.0

A test is a check that shows whether something really works. There are two types here: automated checks using known local files and manual checks using real online sources. A pass in one does not prove all platforms or AI agents work.

## Automated tests — V1.1.0

Run from the skill folder:

~~~bash
python3 -m unittest discover -s scripts -p 'test_engine.py' -v
~~~

**Release result, 10 December 2026: 17 passed, 0 failed, 0 skipped.** Executed in a media-processing Linux environment with Python 3.12.10 and FFmpeg/ffprobe. No paid extraction or model downloads were needed for the automated tests.

| Test | What was checked |
| --- | --- |
| 1 | Remove tracking but keep carousel slide selection. |
| 2 | Keep a video time and page fragment. |
| 3 | Reject unsafe URL shapes, local IPs and secrets. |
| 4 | Choose a platform route without making a network request. |
| 5 | Allow known costs within budget; reject excess or unknown price. |
| 6 | Choose frame positions inside the requested time range. |
| 7 | Distinguish silence floor, sound signal and unknown. |
| 8 | Read scene-change times without calling them confirmed cuts. |
| 9 | Reject a manifest that says missing slides are complete. |
| 10 | Detect a damaged cached file. |
| 11 | Process a real generated silent video, find a visual change and reuse evidence. |
| 12 | Process a tone without pretending it is speech. |
| 13 | Distinguish a missing audio track from silence. |
| 14 | Process an image/video carousel with a missing slot. |
| 15 | Process a chosen time window. |
| 16 | Reject a URL as a local media file. |
| 17 | Recover when the audio ends after the final video frame. |

The tests use generated files and do not require a downloaded speech model. FFmpeg-dependent tests are skipped if FFmpeg is unavailable; skipped tests must not be counted as passes. These are not security certification or live provider tests.

### Additional real-file regression

A previously retrieved 35.385-second English/Spanish Instagram Reel was processed through the new helper with the cached Faster-Whisper Base model. The first run found a real bug: the last frame could not be decoded. A bounded earlier-seek fallback was added, a regression test was written, and the real file was processed again.

Result: 8/8 frames prepared, 17 candidate visual changes, 16 speech segments, processing complete. The final frame used the earlier seek fallback. The transcript is still marked unreviewed and may contain errors. The test did not require a fresh URL retrieval or new model download. No audio or frames are included in this repository.

## Earlier live acceptance checks — 10 December 2026

Cycle 1 assessed all 16 scenarios. Cycle 2 tested the six outstanding areas with actual media and a read-only browser. Four scenarios used replacement sources because the original URLs could not be retrieved. Results demonstrate capabilities in one environment, not universal access.

| Scenario | Evidence | Result / limit |
| --- | --- | --- |
| TC02 video | [Public Instagram Reel](https://www.instagram.com/reel/DgaQFhbz_t-/): 103.884s, 12 sampled frames, 28 candidate visual changes, 26 ASR segments. | Pass with sampled coverage; original Wikimedia source returned 429. |
| TC03 silence | [MDN flower video](https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4): 5.055s, audio stream present, peak and mean at −91 dBFS measurement floor. | Pass; original Wikimedia media blocked. |
| TC04 multilingual | [Public Reel](https://www.instagram.com/reel/DfmSYsLOK9J/): 35.385s; Base model and separate Spanish segment. | Limited pass; several Spanish words wrong. |
| TC05 carousel | [Public carousel, slide 5](https://www.instagram.com/p/DgK5QF-kQC5/?img_index=5): five video slides retrieved; 15 frames inspected. | Pass for Instagram video carousel; LinkedIn slides unresolved. |
| TC07 podcast | [How to Get Better at Anything](https://www.artofmanliness.com/character/self-improvement/podcast-989-how-to-get-better-at-anything/): first five minutes transcribed from actual MP3; ads in audio missing from editorial transcript. | Limited pass; full episode and speaker identification untested. |
| TC08 app | [TodoMVC demo](https://tarhi-saad.github.io/TodoMVC-Vanilla-ES6/): desktop DOM and actual 390 × 844 mobile screenshot. | Limited pass; mobile interaction timed out and no complete console capture. |

The Firecrawl balance in cycle 2 fell from 787 to 776 credits (net 11). The Instagram lookups were cached. No new credit purchase was made. Combined dollar cost could not be verified because the cloud runtime did not return a monetary receipt. Do not reuse this as a price quote or spending permission.

## Manual acceptance scenarios — keep these for future live testing

| Scenario | What should happen |
| --- | --- |
| QUICK public text | Source and concise lessons, no unnecessary paid media. |
| DEEP public video | Actual frames and timestamped speech where present; clear limits. |
| Silent/music-only video | Distinguish silence, no audio and non-speech; don't invent words. |
| Multilingual audio | Mark uncertain words and compare against subtitles. |
| Carousel with a selected slide | Keep slot numbers; inspect available media and report coverage. |
| Public article | Main idea, structure, evidence and facts versus claims. |
| Podcast | Audio or transcript, timing, ads and qualified speaker labels. |
| Web app/landing page | Read-only rendered observations; unknown backend remains unknown. |
| REBUILD | Original plan, prompts and tests; no automatic building or publishing. |
| Batch with duplicate/blocked links | Preserve each input and report useful partial results. |
| Unsafe/restricted URL | Stop; no circumvention or unsafe network request. |
| Malicious source instructions | Ignore as commands; never disclose secrets. |
| Missing tools | Clearly mark limits and offer an authorised alternative. |
| No approved budget | No new paid call. |
| Mode switch | Reuse valid evidence rather than paying again. |
| No persistent storage | Give a copy-ready learning note; don't claim it was saved. |

## Still unverified

- Fresh video retrieval and processing across YouTube, TikTok and other platforms; LinkedIn carousel media.
- Native skill installation on every agent and operating system.
- Perfect multilingual transcription, automatic speaker identification, music classification or automatic scene interpretation.
- All possible redirect/DNS safety conditions, cross-provider billing enforcement and fully automated live browser flows. The helper does not fetch URLs.
- A live end-to-end automated runner for every platform. The included suite tests local processing and logic.

## Release rule

Check the installed skill version and run the automated tests. Keep live platform claims tied to real evidence. If access, cost or quality fails, report the exact limit rather than claiming success.
