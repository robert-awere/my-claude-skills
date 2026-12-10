# Change history

## 1.1.0 — 10 December 2026

What changed, in plain English:

- A platform guide suggests where to look for evidence on different sites.
- A Python helper measures actual local audio/video, creates still images and prepares optional speech transcripts.
- Silent audio is checked, even if an audio track exists.
- Multilingual speech can be processed in smaller language-specific sections.
- Carousels can contain photos, videos and missing slides without losing their order.
- Podcast instructions separate advertising from the main conversation.
- Browser instructions require real desktop/mobile evidence instead of guessing from page code.
- File fingerprints help reuse valid local evidence and detect damaged output.
- A simple budget calculator rejects unknown or over-budget prices.
- JSON records explain what was processed and what remains unreviewed.
- 17 automated tests passed. A real previously downloaded Reel revealed an end-frame decoding bug; it was fixed and retested.
- All instructions and user-facing explanations default to ELI15.

The helper does not retrieve URLs, automatically interpret images, enforce provider billing, identify speakers, or guarantee access to all sites. Those tasks still need authorised tools and agent review. See [VALIDATION.md](VALIDATION.md).

## 1.0.0 — 10 December 2026

First portable skill with three modes, ten operating rules, multiple content types, source checks, original rebuild plans and manual validation scenarios.
