# meal-prep — a meal planner that runs in your AI chat

`meal-prep` is an [Agent Skill](https://agentskills.io) that turns your chatbot into a meal planner (the *Planer posiłków* app, run in the conversation). It works in **English, Polish or Spanish**.

1. It asks a few onboarding questions: body data, activity, goal, diet, allergies, liked and disliked foods.
2. It computes your daily kcal target.
3. The model proposes dishes as ingredient **proportions**. The skill's scripts then check them (allergens, exclusions, diet, food names) and compute the **grams** to hit your target.
4. You get a **PDF** and a preview with the plan, the recipes and the shopping list.

All numbers and safety checks come from the scripts, never from the model. Nothing is stored anywhere but your own chat: the skill gives you your profile as a `PLANER-PROFIL` block or a `profil.json` file, and you bring it to the next plan.

> Not medical advice. If you have a medical condition, are pregnant or have an eating disorder, consult a doctor or dietitian.

## What the skill needs

The skill runs scripts, so the chatbot must be able to **execute code**:

- **Node.js 18+** for `scripts/planer.mjs` (profile, target, checks, portions)
- **Python 3** with **reportlab** for `scripts/render.py` (the PDF and the preview)

Hosted sandboxes (Claude, ChatGPT) usually have these. On your own machine (Claude Code, Gemini CLI and other agents), install them first:

```
pip install reportlab
```

## Download

- **ZIP for upload:** `meal-prep.zip` from the [latest release](https://github.com/KacperMrochen/ai-toolkit/releases/latest). It holds the `meal-prep/` folder at its root.
- **Folder:** `skills/meal-prep/` in this repository (`git clone https://github.com/KacperMrochen/ai-toolkit`).

## Install

| Platform | Status |
|---|---|
| Claude (web, desktop) | Tested on Claude Pro |
| Claude Code | Supported (same skill format) |
| ChatGPT | Not tested yet |
| Gemini CLI | Not tested yet |
| Gemini app (gemini.google.com) | No skill support |

### Claude (claude.ai, desktop app)

Works on every plan, Free included.

1. Turn on code execution: **Settings → Capabilities → Code execution and file creation**.
2. Download `meal-prep.zip` from the [latest release](https://github.com/KacperMrochen/ai-toolkit/releases/latest). Don't unpack it.
3. Go to **Customize → Skills** (on some versions: **Settings → Capabilities → Skills**). Click **+** → **Create skill** → **Upload a skill** and pick the ZIP.
4. Make sure the **meal-prep** toggle is on.
5. In a new chat, ask: *"Make me a meal plan for the week."*

If you make your own ZIP instead, the `meal-prep/` folder must be at its root (`meal-prep/SKILL.md`). A ZIP of the whole repo, or with `SKILL.md` at the root, is rejected.

**Keep your profile:** in a Claude **Project**, paste the `PLANER-PROFIL` block into the project instructions. Every chat in that project will then start from your profile.

### Claude Code

Copy the folder into your personal skills folder:

```bash
# macOS / Linux
git clone https://github.com/KacperMrochen/ai-toolkit
mkdir -p ~/.claude/skills && cp -r ai-toolkit/skills/meal-prep ~/.claude/skills/
```

```powershell
# Windows (PowerShell)
git clone https://github.com/KacperMrochen/ai-toolkit
Copy-Item -Recurse ai-toolkit\skills\meal-prep "$HOME\.claude\skills\"
```

Restart Claude Code and ask for a meal plan, or type `/meal-prep`. For one project only, copy it to `.claude/skills/` in that project instead.

The skill saves files for download in `/mnt/user-data/outputs/`, the Claude app's download folder. Locally, ask Claude to save the PDF to a folder of your choice.

### ChatGPT

> Not tested yet. ChatGPT skills follow the same Agent Skills standard, so the skill should load. Whether its sandbox has Node.js is still unchecked.

Skills are available on ChatGPT **Business, Enterprise and Edu** plans. On Enterprise and Edu an admin may need to turn them on.

1. Download `meal-prep.zip` from the [latest release](https://github.com/KacperMrochen/ai-toolkit/releases/latest).
2. In ChatGPT open **Skills**, then **Add** (or **Create**) → **Upload from your computer**, and pick the ZIP. ChatGPT scans it before it becomes available.
3. Add it separately on desktop and on web or mobile, because skills don't sync between them.
4. In a new chat, ask for a meal plan.

**Without skills** (Free, Plus): upload the files from `skills/meal-prep/` to a chat or a Project and say *"Follow SKILL.md"*. This only works if the chat can run Node.js. If it can't, the skill can't compute the portions.

### Gemini CLI

> Not tested yet.

Clone the repository and link the skill folder:

```bash
git clone https://github.com/KacperMrochen/ai-toolkit
gemini skills link ./ai-toolkit/skills/meal-prep
```

Or copy it into your user skills folder:

```bash
mkdir -p ~/.gemini/skills && cp -r ai-toolkit/skills/meal-prep ~/.gemini/skills/
```

Then in Gemini CLI run `/skills reload` and `/skills list` to check that `meal-prep` is listed, and ask for a meal plan. See the [Gemini CLI skills docs](https://geminicli.com/docs/cli/using-agent-skills/). Antigravity CLI replaced Gemini CLI in June 2026, so if you use it, check its docs for the skills folder.

### Gemini app (gemini.google.com)

The Gemini app has no Agent Skills and can't run the skill's Node.js scripts, so the skill doesn't work there. Use Gemini CLI instead.

### Other agents (Codex CLI, Cursor, pi, …)

Any agent that supports [Agent Skills](https://agentskills.io) and can run shell commands can use it. Copy `skills/meal-prep/` to that agent's skills folder (often `~/.agents/skills/`) and install the requirements above.

## Usage

- *"Plan my meals for the next 5 days."*
- *"Zrób mi jadłospis na tydzień, 3 posiłki dziennie."*
- *"Hazme un menú semanal sin gluten."*
- Paste your `PLANER-PROFIL` block, or attach `profil.json`, to skip the questions.

## Contents

```
skills/meal-prep/
  SKILL.md                  the flow the model follows
  references/onboarding.md  the onboarding questions and the profile format
  scripts/planer.mjs        profile, target, checks, portions (generated, don't edit)
  scripts/render.py         the PDF and the HTML preview
  assets/                   DejaVu fonts for the PDF (see LICENSE_DEJAVU.txt)
```
