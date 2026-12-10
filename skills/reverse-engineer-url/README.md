# reverse-engineer-url — V1.1.0

**Give an AI a link. Learn how it works. Plan something original.**

## What does it do?

Imagine seeing a brilliant Reel, an interesting app or a clever article. Instead of asking AI to summarise it, ask it to work out how it was created and what makes it useful.

The skill has two parts. The Markdown instructions guide the AI. An optional Python tool handles the boring technical work: measuring videos, collecting frames (still pictures), checking sound, preparing transcripts and keeping a record of the evidence. The AI still has to read and analyse that evidence.

## Step 1 — Install or update

If you already installed V1.0, update your copy of the repository instead of cloning it again:

~~~bash
cd my-claude-skills
git pull --ff-only
~~~

If you are new, clone it:

~~~bash
git clone https://github.com/robert-awere/my-claude-skills.git
cd my-claude-skills
~~~

Run the next commands from the repository folder.

### Claude Code — Mac or Linux

~~~bash
mkdir -p ~/.claude/skills
cp -R skills/reverse-engineer-url ~/.claude/skills/
~~~

This copies the whole skill, including the optional scripts. Restart the agent or reload its skills if needed. For a single project, use that project's .claude/skills/ folder instead.

### Hermes — Mac, Linux or VPS

~~~bash
mkdir -p ~/.hermes/skills
cp -R skills/reverse-engineer-url ~/.hermes/skills/
~~~

If you use a custom Hermes profile, use its configured skills folder instead. Refresh or restart the agent and check its skill list. Use the slash command only if your version supports it.

### Windows PowerShell (Claude Code)

~~~powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills"
Copy-Item -Recurse -Force skills/reverse-engineer-url "$HOME/.claude/skills/"
~~~

### ChatGPT, Kimi, Claude chat or another AI

Open [SKILL.md](SKILL.md) and copy its contents into a project or a reusable prompt. If the app supports custom skill folders, import the whole folder.

No coding is required to use the instructions. The AI uses its available web, vision and media tools. If it cannot run the optional helper, it must use another approved tool or clearly tell you what it could not inspect.

## Step 2 — Use the skill

| Mode | Type this | What you get |
| --- | --- | --- |
| QUICK | /reverse-engineer-url URL --quick | Short explanation and useful techniques. |
| DEEP | /reverse-engineer-url URL | Detailed investigation. This is the default. |
| REBUILD | /reverse-engineer-url URL --rebuild | Full investigation plus a plan and prompts for an original version. |

Replace URL with the real link. You can paste several links, one per line. You can also say "Use deep mode" if the agent does not recognise slash commands.

Example:

~~~text
/reverse-engineer-url --deep
https://example.com/
https://example.org/
Compare the layout and writing style. No paid calls.
~~~

A video production example:

~~~text
/reverse-engineer-url [public video link] --rebuild
Focus on the editing, opening hook and visual storytelling.
Plan an original 45-second educational faceless video.
Do not build or publish it.
~~~

You may add a budget such as "Use at most $2 of approved provider costs." The agent must check the price first. The $20 test budget from December 2026 does not carry forward to new runs.

## Step 3 — Optional technical helper

Skip this step if your AI can already prepare media evidence with its own tools. Otherwise, install Python 3.10+ and FFmpeg/ffprobe using your system's trusted package manager. Ask your agent for the exact command for your OS if unsure. FFmpeg reads and processes media; ffprobe measures what's inside it.

Open a terminal in the skill folder:

~~~bash
cd skills/reverse-engineer-url
python3 scripts/engine.py doctor
~~~

This tells you whether the main tools are installed. It does not prove internet, browser or model access.

For speech recognition, create a Python virtual environment (a separate place to install packages), then install Faster-Whisper:

~~~bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install faster-whisper
~~~

On Windows, activate with .venv\Scripts\Activate.ps1 and use python instead of python3 if necessary. Only install software and download models with permission. The helper does not download a speech model unless you explicitly add --allow-model-download. Downloads and compute may have costs.

### What the helper can do

Run these commands from the skill folder. Use a new output folder for each run. Input files must already exist locally and be permitted for analysis. Do not feed untrusted playlists or network URLs to the helper.

| Command | What it does |
| --- | --- |
| doctor | Checks installed tools. |
| route | Suggests platform-specific methods; no network request. |
| budget | Checks known cost against a dollar cap. |
| media | Measures audio/video and creates still images and audio evidence. |
| carousel | Processes ordered local image and video slots. |
| validate | Checks the structure of a generated evidence record. |

Check a route:

~~~bash
python3 scripts/engine.py route "https://www.instagram.com/reel/EXAMPLE/"
~~~

This is just a route suggestion. The agent still has to get permission, check the network destination and retrieve the real media.

Process a video (no speech model required):

~~~bash
python3 scripts/engine.py media input.mp4 --out evidence/video1 --frames 12
~~~

The output folder contains manifest.json, frame images, and speech.wav if audio exists. Use a vision-capable AI to look at the actual images; the script cannot interpret them. It checks sound levels and possible scene changes. It does not detect every edit.

Generate timestamped speech using the locally installed Base model:

~~~bash
python3 scripts/engine.py media input.mp4 --out evidence/video2 --asr
~~~

If the model is not cached, and you approve downloading it, add --allow-model-download. The transcript stays in the output folder. Do not publish it. AI speech recognition can be wrong, especially if people switch languages. Check the original audio and written captions.

For a Spanish passage starting at 28 seconds:

~~~bash
python3 scripts/engine.py media input.mp4 --out evidence/spanish --asr --start 28 --duration 7 --language es
~~~

For a longer podcast, process windows up to 600 seconds (10 minutes). Only claim the time ranges you actually processed. The file limit is 200 MiB. Do not claim automatic speaker identification or music recognition.

### Process a carousel

Save a file named slides.json. Keep the order and record missing slides. Example:

~~~json
[
  {"kind":"image","file":"slide1.jpg"},
  {"kind":"missing"},
  {"kind":"video","file":"slide3.mp4"}
]
~~~

Then run:

~~~bash
python3 scripts/engine.py carousel slides.json --out evidence/carousel --frames 3
~~~

The tool keeps the missing second slide in place. It saves images and separate video evidence folders. Add --asr if speech is needed and the model is available. The final visual review is still the AI's job.

### Reuse evidence

Run the exact same media command with the same file, output folder and options, adding --reuse. The helper checks file fingerprints and the recorded output files before returning the existing result. If anything changes, choose a new output folder. This is not a shared online cache and does not check whether an online source is still current.

~~~bash
python3 scripts/engine.py media input.mp4 --out evidence/video1 --frames 12 --reuse
python3 scripts/engine.py validate evidence/video1/manifest.json
~~~

### Check a budget

~~~bash
python3 scripts/engine.py budget --cap 2000 --spent 300 --next 50
~~~

Amounts are USD cents. This asks whether $0.50 fits in a $20 budget after $3 has already been spent. Leave --next out if the price is unknown; the result will say it is not allowed. The helper does not connect to billing or turn off paid tools. The agent must track actual prices and credits itself.

## Step 4 — Read the results

A manifest is a simple receipt of what was processed. It records file fingerprints, frames, times, sound measurements and limitations. A complete manifest means the preparation succeeded, not that the AI has watched the video. Review the report for:

- Confirmed facts (what was actually seen or measured).
- Interpretations (what the AI thinks it means).
- Unknowns (what it could not check).

The report should mark COMPLETE, PARTIAL or BLOCKED and explain why. If the agent cannot get a video, it must not pretend it watched it.

## Step 5 — Run the regression tests (optional)

From the skill folder:

~~~bash
python3 -m unittest discover -s scripts -p 'test_engine.py' -v
~~~

These are repeatable checks using small generated files. They need no network, paid provider or speech model. If FFmpeg is missing, media tests are skipped, not passed. See [VALIDATION.md](VALIDATION.md) for the results and limits of live tests.

## When things go wrong

| Problem | What to do |
| --- | --- |
| Link cannot be opened | Use a permitted export or another authorised source. Do not bypass restrictions. |
| A video URL is returned but not downloaded | Treat it as a lead, not a completed video analysis. |
| No audio or silent track | Report the difference; don't invent a transcript. |
| Speech is wrong | Try a larger multilingual model, a smaller language-specific window and compare visible text. |
| Mobile page cannot be rendered | Report desktop observations separately. CSS alone does not prove mobile behaviour. |
| Provider wants credits | Check cost and approval before calling it. |
| No browser or vision | Use an authorised alternative or return a clearly marked partial report. |

Keep outputs in an approved temporary folder. Remove them when no longer needed. Never commit credentials, signed media links, downloaded copyrighted media or generated third-party transcripts to GitHub.

**Important:** this skill is not a universal downloader. Some platforms block access. Read the [platform registry](scripts/platforms.json) and [validation report](VALIDATION.md) to understand which routes have actually worked.

[Change history](CHANGELOG.md) · [Agent instructions](SKILL.md)
