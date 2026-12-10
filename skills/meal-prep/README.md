# meal-prep — a meal planner that runs in your AI chat

`meal-prep` is an [Agent Skill](https://agentskills.io) that turns your chatbot into a meal planner (the Meal Planner app, run in the conversation). It works in **English, Polish or Spanish**.

1. It asks a few onboarding questions: body data, activity, goal, diet, allergies, liked and disliked foods.
2. It computes your daily kcal target.
3. The model proposes dishes as ingredient **proportions**. The skill's scripts then check them (allergens, exclusions, diet, food names) and compute the **grams** to hit your target.
4. You get a **PDF** and a preview with the plan, the recipes and the shopping list.

All numbers and safety checks come from the scripts, never from the model. Nothing is stored anywhere but your own chat: the skill gives you your profile as a `MEAL-PROFILE` block or a `profile.json` file, and you bring it to the next plan.

> Not medical advice. If you have a medical condition, are pregnant or have an eating disorder, consult a doctor or dietitian.

## What the skill needs

The skill runs scripts, so the chatbot must be able to **execute code**:

- **Node.js 18+** for `scripts/meal-prep.mjs` (profile, target, checks, portions)
- **Python 3** with **reportlab** for `scripts/render.py` (the PDF and the preview)

Hosted sandboxes (Claude, ChatGPT) usually have these. On your own machine (Claude Code, Gemini CLI and other agents), install them first:

```
pip install reportlab
```

## Install

**ZIP for Claude and ChatGPT, on a phone too:** [meal-prep.zip](https://raw.githubusercontent.com/KacperMrochen/ai-toolkit/main/skills/meal-prep.zip)

Follow the [install steps in the main README](../../README.md#install-a-skill) with `<skill>` = `meal-prep`. What's specific to this skill:

| Platform | Status |
|---|---|
| Claude (web, desktop) | Tested on Claude Pro. Works on every plan once code execution is on. |
| Claude Code | Supported (same skill format). |
| ChatGPT | Not tested yet. Whether its sandbox has Node.js is still unchecked. |
| Gemini CLI | Not tested yet. |
| Gemini app | Doesn't work: it can't run the Node.js scripts. |

- **Keep your profile:** in a Claude **Project**, paste the `MEAL-PROFILE` block into the project instructions. Every chat in that project will then start from your profile.
- **Local agents** (Claude Code, Gemini CLI, …): the skill saves files for download in `/mnt/user-data/outputs/`, the Claude app's download folder. Ask the agent to save the PDF to a folder of your choice.

## Usage

- *"Plan my meals for the next 5 days."*
- *"Zrób mi jadłospis na tydzień, 3 posiłki dziennie."*
- *"Hazme un menú semanal sin gluten."*
- Paste your `MEAL-PROFILE` block, or attach `profile.json`, to skip the questions.

## Contents

```
skills/meal-prep/
  README.md                 this file
  SKILL.md                  the flow the model follows
  references/onboarding.md  the onboarding questions and the profile format
  scripts/meal-prep.mjs        profile, target, checks, portions (generated, don't edit)
  scripts/render.py         the PDF and the HTML preview
  assets/                   DejaVu fonts for the PDF (see LICENSE_DEJAVU.txt)
```
