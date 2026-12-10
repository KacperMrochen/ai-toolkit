# meal-prep — a meal planner that runs in your AI chat

`meal-prep` is an [Agent Skill](https://agentskills.io) that turns your chatbot into a meal planner (the Meal Planner app, run in the conversation). It works in **English, Polish or Spanish**.

1. It asks a few onboarding questions: body data, activity, goal, diet, allergies, liked and disliked foods.
2. It computes your daily kcal target and your protein, carbohydrate and fat targets.
3. The model proposes dishes as ingredient **proportions**. The skill's scripts then check them (allergens, exclusions, diet, food names) and compute the **grams** (raw weight) to hit your targets.
4. You get a **PDF** and a preview with the plan, the recipes, the nutrition per day and the shopping list.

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

## Where the numbers come from

| What | Source |
|---|---|
| kcal, protein, carbohydrates, fat, sugars, fibre, saturated fat, salt per 100 g | [Ciqual 2025](https://doi.org/10.57745/RDMHWY), the French national food composition table (Anses), licence Etalab 2.0. 326 foods. Readable in [`data/nutrients.json`](data/nutrients.json), one food per line. |
| Daily kcal target | Mifflin-St Jeor basal metabolic rate × activity factor (1.2–1.9) × goal (lose −15 %, gain +10 %), never below 1200/1500 kcal, the basal rate, or 75 % of daily needs. |
| Protein | 1.0 g/kg to maintain, 1.4 g/kg to lose, 1.6 g/kg to gain (at least EFSA's 0.83 g/kg), on body weight capped at BMI 25. |
| Fat and carbohydrates | Fat 30 % of energy, moved within 20–35 % (EFSA) so carbohydrates, the rest, stay within 45–60 %. |
| Limits | Fibre at least 25 g (EFSA); saturated fat below 10 % of energy and salt below 5 g (WHO). Sugars are shown only: the source gives total sugars, WHO's limit is for free sugars. |

- **Weights are raw:** grains, rice, pasta and pulses dry, meat and fish before cooking, as the table lists them.
- **Portions:** each meal gets an equal share of the day. Every ingredient may move up to ±50 % from the recipe's proportions to bring protein, carbohydrates and fat close to the targets; kcal always meets the target.
- **Portion weight:** a meal weighs at most 800 g of raw food. The model gets the energy density this needs, dishes that would be heavier are flagged and made denser, and the portions shift toward the denser ingredients within the ±50 %. The PDF shows each portion's weight.
- **Food choice:** the model gets the protein sources you may eat (filtered by diet, allergens and dislikes, ranked by protein per kcal) and builds every meal around one. Dishes too low in protein, and fresh foods used in only one meal, are flagged and fixed before you see the plan. There are no prices in the data, so cost is guided by sensible choices (staples, foods that keep), not computed.
- **Health flags** (kidney disease, diabetes, pregnancy, under 18, eating disorder history) switch the macro targets off: the plan shows the values but leaves the targets to a doctor or dietitian.

Credits and the exact source file: [`data/ATTRIBUTION.md`](data/ATTRIBUTION.md).

## Install

**ZIP for Claude and ChatGPT, on a phone too:** [meal-prep.zip](https://raw.githubusercontent.com/KacperMrochen/ai-toolkit/main/skills/meal-prep.zip)

Follow the [install steps in the main README](../../README.md#install) with `<skill>` = `meal-prep`. What's specific to this skill:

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
  scripts/meal-prep.mjs     profile, targets, checks, portions (generated, don't edit)
  scripts/render.py         the PDF and the HTML preview
  data/foods.json           the food table: names, kcal, allergens, diet tags
  data/nutrients.json       protein, fat, carbohydrates and more per 100 g
  data/ATTRIBUTION.md       sources and licence
  assets/                   DejaVu fonts for the PDF (see LICENSE_DEJAVU.txt)
```
