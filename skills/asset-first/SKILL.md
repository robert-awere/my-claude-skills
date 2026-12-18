---
name: asset-first
description: Consult the shared asset registry before designing or implementing websites, visual apps, interactive experiences, videos, motion graphics or media-rich projects that need external assets or creative references. Use automatically when relevant, or explicitly via /asset-first. Skip for text-only, backend-only and asset-free tasks.
---

# Asset First — v1.0.0

Mandatory consultation when relevant; discretionary use; evidence-based verification. No extra infrastructure or paid services required.

## Workflow

1. **Trigger.** Before implementation or asset sourcing, decide if external imagery, typography, footage, audio, textures, icons, 3D assets or design references could improve the brief. If not, skip. For tiny functional utilities or a bug fix with no creative change, do not browse for decoration. Honor plan-only requests, supplied assets, cost limits and explicit instructions not to browse.
2. **Read the registry.** Fetch the current default-branch version of [ASSETS.md](https://github.com/robert-awere/my-claude-skills/blob/main/skills/asset-first/ASSETS.md) (raw: https://raw.githubusercontent.com/robert-awere/my-claude-skills/main/skills/asset-first/ASSETS.md). Use an authorised GitHub connector, web reader or git checkout. If remote access fails, use the installed sibling ASSETS.md and mark it as a cached copy. If neither is readable, report unavailable and continue with authorised alternatives. Never claim a lookup that did not occur. Read once per project; refresh if requirements change or the registry changes.
3. **Select selectively.** Identify asset types, then inspect one to three relevant sources first. For creative web design, consider Awwwards as an inspiration and quality benchmark, not a stock library. Extract useful design principles without copying featured work. For documentary or archival projects prefer authentic, verified media. Use other sources, original work or generated assets only as appropriate to the brief; respect explicit no-AI requirements. Do not force assets into a project.
4. **Check rights and quality.** Verify item-level licensing, commercial reuse, attribution, creator, original URL and date of access before integrating third-party media. If unclear, choose a permitted alternative. Check relevance, resolution, responsive crop, accessibility, file weight and offline/fallback behavior where applicable. Avoid hotlinking unless allowed; retain provenance in existing project documentation. Never bypass access controls or incur paid costs without permission.
5. **Build and verify.** Integrate only useful, suitable assets. Run the existing build and relevant visual/performance checks. Report one compact line in the existing delivery report: `Asset review: consulted [sources + registry ref/date] | used [item/source + rights] | outcome [passed / skipped / unavailable]`. Include specific blockers or rights not verified; no claim of clearance without evidence. If references only were used, say so. If no asset was selected, give the reason.
6. **Improve the registry.** If a newly verified source fills a useful gap, deduplicate against ASSETS.md and suggest one row (name, URL, best use, rights). Commit that row only with authorisation to update the shared registry. Never commit secrets, private media or user data.

## One-time integration (for agent owners)

Install this folder in the agent's skill directory where supported. The canonical files remain on GitHub; keep them accessible. For Claude Code, copy or symlink `skills/asset-first` into `~/.claude/skills/`; for Hermes use the agent's skill directory (commonly `~/.hermes/skills/`) and check skill discovery. For Codex use an available skill installation mechanism and/or AGENTS.md. For ChatGPT, Dot, Kimi or other chat agents, add the following standing instruction to the relevant project/agent configuration where supported, and ensure the agent can fetch the link:

> Before relevant visual, web or media builds, automatically follow https://github.com/robert-awere/my-claude-skills/blob/main/skills/asset-first/SKILL.md. Read the current ASSETS.md, use appropriate references or assets, and report consultation, rights and any access failure. Skip irrelevant tasks.

This instruction must be loaded in each agent's actual workflow; hosting a file alone does not guarantee invocation. /asset-first is optional where supported. Do not claim installation on a remote agent without testing it.

## Acceptance checks

| Scenario | Expected behavior |
| --- | --- |
| Cinematic portfolio website | Registry lookup before implementation; Awwwards benchmark considered, not copied |
| Documentary with real archival imagery | Consult historical sources; check item-level rights; no generated imagery if prohibited |
| Plain arithmetic API | Skip; no asset lookup or decoration |
| GitHub unavailable | Use cached registry if available; identify cache or report unavailable |
| Interesting asset with unclear rights | Reject for publication or replace; record uncertainty |
| New useful source | Suggest deduplicated entry; update only with authorisation |

These are manual workflow acceptance cases, not evidence that an external agent has run them.
