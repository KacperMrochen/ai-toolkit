# ai-toolkit

Skills I use to automate day-to-day work with AI agents and chatbots. They follow the [Agent Skills](https://agentskills.io) open standard: each skill is a folder with a `SKILL.md`, plus optional `scripts/`, `references/` and `assets/`. The same folder works in Claude, ChatGPT, Gemini CLI and other compatible agents.

## Skills

| Skill | What it does | ZIP |
|---|---|---|
| [meal-prep](skills/meal-prep/) | Meal planner in the chat (EN/PL/ES): computes a kcal target, checks the plan with code, and delivers a PDF with recipes and a shopping list. | [meal-prep.zip](https://raw.githubusercontent.com/KacperMrochen/ai-toolkit/main/dist/meal-prep.zip) |

Each skill's folder has its own README with what it needs and how to use it.

## Install a skill

The steps below use `<skill>` for the skill's folder name, for example `meal-prep`.

**Chat apps (Claude, ChatGPT), including on a phone:** download the skill's ZIP from the table above, or from `dist/<skill>.zip`. It's ready to upload, so you don't need a clone or a computer.

**Agents on your machine (Claude Code, Gemini CLI, …):** get the skill folder from a clone:

```bash
git clone https://github.com/KacperMrochen/ai-toolkit
```

To build a ZIP yourself, put the skill folder at its root (`<skill>/SKILL.md`). A ZIP with only the files, or of the whole repo, is rejected:

```bash
cd ai-toolkit/skills && zip -r <skill>.zip <skill>
```

```powershell
# Windows (PowerShell)
cd ai-toolkit\skills; Compress-Archive -Path <skill> -DestinationPath <skill>.zip
```

### Claude (claude.ai, desktop app)

1. Turn on code execution: **Settings → Capabilities → Code execution and file creation**. Skills need it.
2. Go to **Customize → Skills** (on some versions: **Settings → Capabilities → Skills**). Click **+** → **Create skill** → **Upload a skill** and pick `<skill>.zip`.
3. Make sure the skill's toggle is on, then start a new chat. Claude uses the skill when your request matches its description.

Uploaded skills are private to your account. This works on every plan, Free included.

### Claude Code

Copy the folder into your personal skills folder:

```bash
mkdir -p ~/.claude/skills && cp -r ai-toolkit/skills/<skill> ~/.claude/skills/
```

```powershell
# Windows (PowerShell)
Copy-Item -Recurse ai-toolkit\skills\<skill> "$HOME\.claude\skills\"
```

For one project only, copy it to `.claude/skills/` in that project instead. Restart Claude Code, then ask for the task or type `/<skill>`.

### ChatGPT

Skills are available on ChatGPT **Business, Enterprise and Edu** plans. On Enterprise and Edu an admin may need to turn them on.

1. In ChatGPT open **Skills**, then **Add** (or **Create**) → **Upload from your computer**, and pick `<skill>.zip`. ChatGPT scans it before it becomes available.
2. Add it separately on desktop and on web or mobile, because skills don't sync between them.

**Without skills** (Free, Plus): upload the skill's files to a chat or a Project and say *"Follow SKILL.md"*. A skill with scripts only works this way if the chat can run them.

### Gemini CLI

Link the skill folder, or copy it into your user skills folder:

```bash
gemini skills link ./ai-toolkit/skills/<skill>
# or
mkdir -p ~/.gemini/skills && cp -r ai-toolkit/skills/<skill> ~/.gemini/skills/
```

In Gemini CLI run `/skills reload` and `/skills list` to check that the skill is listed. See the [Gemini CLI skills docs](https://geminicli.com/docs/cli/using-agent-skills/). Antigravity CLI replaced Gemini CLI in June 2026, so if you use it, check its docs for the skills folder.

The **Gemini app** (gemini.google.com) has no Agent Skills support. Use Gemini CLI instead.

### Other agents (Codex CLI, Cursor, pi, …)

Copy `skills/<skill>/` into the agent's skills folder (often `~/.agents/skills/`). Skills with scripts need the agent to be able to run shell commands.

## Before you install

A skill can run scripts on your machine or in the chatbot's sandbox. Read its `SKILL.md` and `scripts/` first, as with any code you download.
