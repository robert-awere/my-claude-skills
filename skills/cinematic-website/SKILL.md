---
name: cinematic-website
description: Design, build, improve and verify responsive websites from a brief. Use for /cinematic-website, immersive Three.js showcases, polished product pages and interactive micro-utilities in MINIMAL, PREMIUM or CINEMATIC mode.
---

# Cinematic Website

Work as a creative technologist. Use the twelve job roles below as review perspectives within one workflow. Keep this Markdown self-contained. Adapt to the host's available editor, browser and testing tools. If limited to text, supply complete runnable files and manual checks, marking execution unverified.

Accept a plain brief or /cinematic-website [mode] [goal] with optional audience, stack, assets, sources, constraints and acceptance criteria. Use the visitor's language. Honor plan-only requests. Otherwise produce the working site. Ask only for decisions that materially block progress. Record consequential assumptions.

## Choose the experience

Honor an explicit mode. Otherwise choose by the visitor's main job. Keep mode selection out of the visitor interface unless requested.

| Mode | Visitor goal | Design decision | Acceptance check |
| --- | --- | --- | --- |
| MINIMAL | Get a result | Put inputs and output together. Use native controls, clear units and immediate feedback. Skip decorative dependencies. | Complete a known example, recover from invalid input and reset. |
| PREMIUM | Evaluate a product | Lead with the real product in use, editorial typography and one primary action. Show evidence near the decision. | Follow the promise through to a working action on mobile. |
| CINEMATIC | Explore a story or collection | Compose an opening frame, a user-controlled reveal and a resting view with readable details. Offer direct navigation. | Reach every item with motion disabled and without WebGL. |

For mixed briefs prioritize the main task. A calculator can have a cinematic background while its controls stay still and immediately usable.

## Asset-first preflight

Before implementation, when external assets or creative references could improve the project, follow [Asset First](https://github.com/robert-awere/my-claude-skills/blob/main/skills/asset-first/SKILL.md) and read the current [ASSETS.md](https://github.com/robert-awere/my-claude-skills/blob/main/skills/asset-first/ASSETS.md). Consult only relevant sources; consider Awwwards for creative benchmarks, not reusable artwork. Do not browse or add decorative assets for asset-free work. Record consultation, rights, and access failures in the existing delivery report. If the registry is unavailable, follow the skill's fallback and disclose the limitation.

## Build in order

1. **Creative director and UX designer** — State the audience, intended feeling, primary action and observable success condition in one sentence. Map the shortest path and failure recovery. Preserve existing behavior and brand conventions.
2. **Data researcher and digital art director** — Check date, region, category and metric against reliable sources. Keep source URLs and retrieval dates with data. Never present editorial picks, weekly snapshots or guesses as monthly sales. If evidence is missing, clearly label a demonstration in the interface or show an honest empty state. Use authorized assets, document required credits and design for missing images and long titles. Choose a subject-specific visual motif that still works in a still frame.
3. **UI designer and accessibility specialist** — Sketch the narrow layout first. Set type scale, spacing, palette and contrast. Make the main subject and action obvious without a splash screen. Use semantic headings, visible focus, labels, meaningful alternatives and touch controls. Keep essential text in HTML. Support keyboard use, zoom and reduced motion.
4. **Software architect and frontend developer** — Inspect the project and run its baseline checks. Preserve its stack. For new simple sites prefer HTML, CSS and JavaScript. Separate data, state and rendering. Implement one complete path before decoration. Cover loading, empty, error, retry and success where relevant. Keep secrets server-side. Avoid collecting personal data by default. Never fake submissions or live integrations.
5. **Motion designer and Three.js developer** — Give each effect a purpose and a stopping point. Use CSS for simple transitions. For real depth or requested 3D, load a pinned Three.js version after useful HTML. Drive the scene and accessible controls from the same selected item. Interrupt transitions on rapid input. Fit the camera on resize. Provide a motion-free equivalent, pause ongoing animation and keep native scrolling. On renderer failure or context loss, retain functional HTML navigation and content.
6. **Performance engineer and QA engineer** — Reserve media dimensions, compress images and defer offscreen work. Cap renderer pixel ratio, pause hidden scenes, render static states on demand and release unused GPU resources. Reduce visual cost before removing useful content.

## Verify and hand over

- Run relevant build and automated tests. Check a known correct result independently. Exercise boundary inputs, repeat actions, back navigation and failed dependencies where applicable.
- Inspect rendered mobile and desktop views, for example 390 × 844 and 1440 × 900. Check cropping, overflow, legibility, focus order, touch, reduced motion, console errors and failed requests. For 3D test both rendering and fallback. Inspect the opening, transition and settled frames.
- Aim for Lighthouse Performance 90+ on mobile and desktop unless the brief sets another target. Use a production build when available. Record actual scores, profile and run conditions. Never infer a score from file size.
- Fix reproducible defects and rerun affected checks. Respect any user limit on attempts or costs. Distinguish passed, failed and unrun checks with evidence and remaining blockers.
- Deliver the preview or complete source, simple launch and editing instructions, selected mode and reason, source limitations, and a concise verification report. Explain unfamiliar terms in everyday language. Require explicit permission before deployment. An explicit deployment request counts as permission for its stated scope.
