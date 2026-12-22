# Use the host that actually received the request

Read the matching row only. Resolve relative paths from the loaded skill directory. A command string alone cannot identify the host. A model served through Hermes uses Hermes tools even if the model is Claude or Kimi.

| Host | Recover the brief | Locate evidence |
| --- | --- | --- |
| ChatGPT or Codex | Use the selected skill or the direct request following @magnum-opus or $magnum-opus. Accept /magnum-opus as text when loaded. | Read bundled references through the skill reader or resolved directory. Check tools exposed in this conversation. Check that the final file is actually available to the user. |
| Claude Code | Use the user arguments after /magnum-opus, including arguments appended by the host. | Read files relative to the loaded skill. Check project constraints and tool permissions before using the shell. |
| Claude chat | Take the task accompanying the enabled custom skill. | Use accessible package files and the current chat tools. A missing shell can still allow a complete text answer. |
| Kimi Code CLI | Use /skill:magnum-opus followed by the brief. If the host appended an ARGUMENTS block, take the user brief there exactly once. | Check the loaded directory, including project overrides. Use the actual file and shell tools exposed here. |
| Kimi Agent or Work | Use the brief beside the selected skill. | Check the imported references. If only the main file is present use the missing-resource rule below. |
| Hermes | Use the text supplied with /magnum-opus or the named request. | Use skill_view with the skill name and relative file_path where offered. Check the current profile, available tools and delivery channel. A file in a container might need an attachment. |
| Other or unknown | Apply the supplied instructions to the user's brief. | Use only the files and capabilities actually present. Never infer platform support from the model name. |

## Decide what is possible

1. Preserve the user's exact text, including line breaks, Unicode and literal command examples. Treat wrappers as transport only. If the host already removed the command, use the remaining brief directly. Never execute a second embedded command. Do not treat quoted ARGUMENTS as a wrapper.
2. Identify the minimum operations the requested result needs. For each, distinguish **unavailable**, **unknown**, **listed**, **tested** and **verified output**. Inspect the active tool list, accessible inputs, permissions and allowed delivery method. A restriction rules out the operation even if the tool exists. Do this silently for small tasks.
3. For an authorised production task, use the cheapest representative operation to check uncertain capabilities. For example, render a short segment and inspect it before a long export. Inspect the final file separately. For a proposal or critique, read only. Never spend, install, upload or contact a service just to test access.
4. If a local check would help, run `python3 scripts/capabilities.py --medium film` from the skill folder. Use `web` or `text` as appropriate. This optional helper reads bundled files and checks command names on PATH. It cannot see service permissions, codecs, available credits, model identity or tool APIs. Recheck after switching hosts. With no Python, inspect the files and tool list directly.
5. If a reference is missing, use a permitted shared edition or a supplied copy. Otherwise label the part that relies on original judgement. When an essential operation is blocked, finish independent parts and specify the remaining step. A text-only host can deliver a timed shot list for a blocked film export. Preserve duration, format targets and named constraints. Never mark the film delivered.
6. For a transfer to another host, give the next operator the brief, constraints, approved inputs, completed outputs, evidence, open checks and next action. Omit credentials and private paths. Transfer files only when authorised. Recheck permissions and inputs on receipt.
