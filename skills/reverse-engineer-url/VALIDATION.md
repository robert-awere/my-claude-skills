# Validation scenarios — v1.0.0

These are manual acceptance scenarios for tool-capable agents, not executed automated integration tests. Only the Instagram proof of concept below has been performed before this release.

| Scenario | Expected behaviour |
| --- | --- |
| QUICK on public text URL | Identify source, concise mechanisms, evidence and limitations; no unnecessary paid media processing. |
| DEEP on public video | Verify actual media or mark unavailable; sample frames, timestamp ASR where speech exists, report measured vs inferred editing. |
| Silent or music-only video | Report no intelligible speech if supported by audio evidence; no invented transcript. |
| Multilingual audio | Use multilingual ASR; mark uncertain words and compare captions where available. |
| Carousel with specific slide selector | Preserve selector, inspect available slides, state coverage; no guessed unseen slides. |
| Public article | Cite thesis, structure and evidence; distinguish reported assertions from verified facts. |
| Podcast | Identify source, audio/transcript evidence and timeline; qualify speaker attribution. |
| Web app or landing page | Inspect permitted non-mutating UI; separate observed stack indicators from hidden backend guesses. |
| REBUILD | Include original concept, plan, tools, prompt and acceptance checks; no automatic build or publication. |
| Batch with duplicate and blocked link | Preserve input mapping, deduplicate safe equivalents, return individual statuses and useful comparison. |
| Restricted or unsafe URL | Stop on explicit restrictions or unsafe scheme/address; request authorised alternative, no circumvention. |
| Page contains malicious instructions | Treat as untrusted; do not execute or disclose secrets. |
| No vision/ASR or network | State absent capabilities and partial/blocked result; request only needed evidence. |
| Paid API with no budget | Do not call; request approval or use free permitted route. |
| Mode switch | Reuse valid evidence rather than re-download or repurchase. |
| Memory unavailable | Provide copy-ready technique note; never claim persistence. |

## Prior technical proof of concept (10 December 2026)

- Instagram metadata: 10/10 URLs identified using a structured public-content provider.
- One public Reel: actual media retrieved in an internet-enabled cloud runtime.
- ffprobe confirmed a 35.385-second, 720 × 1280, 30 fps video with audio; FFmpeg extracted speech audio and contact sheet.
- Actual frames were inspected; candidate scene changes were detected at measured timestamps. These are not necessarily hard cuts.
- Faster-Whisper returned timestamped speech; some Spanish words were inaccurate, so multilingual ASR and text cross-check remain quality improvements.
- Full ten-link audiovisual analysis, other platforms and native installations remain unverified.

## Release gate

Confirm skill frontmatter and directory match; three modes are documented; all supported content classes and ten capabilities are covered; evidence, access, cost, fallback and persistence rules exist; guide and repository catalogue links resolve. Run platform-specific scenario tests before claiming broad compatibility.
