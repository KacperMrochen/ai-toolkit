---
name: meal-prep
description: Meal planner in the chat (the Meal Planner app), in English, Polish or Spanish. It asks the app's onboarding questions, computes the daily kcal target and the macro targets (protein, carbohydrates, fat), has Claude propose dishes as proportions, checks them with the app's own code (allergens, exclusions, diet, food names), computes the grams for the targets with scripts, and delivers a PDF and a preview with the plan, the recipes, the nutrition values and the shopping list. Use it whenever the user wants a meal plan, meal prep, a diet or a weekly menu, a jadłospis / plan posiłków, a plan de comidas / menú semanal, a shopping list for planned meals, or recipes fitted to a kcal or macro target, or pastes a MEAL-PROFILE (or older PLANER-PROFIL) block / attaches profile.json, even if they don't name the planner.
---

# Meal prep (Meal Planner)

This skill is the Meal Planner app run inside the conversation. It follows the same steps as the app. Every number and every safety check comes from the scripts, which contain the app's own code. You do what a model does well: ask, explain, choose dishes and write recipes. You never do the arithmetic, because a wrong kcal number or a missed allergen is exactly the mistake this product exists to prevent.

Nothing is stored on our side: the profile goes back to the user as a file and a block, and they bring it to the next plan.

## Language

The skill works in **English (default), Polish or Spanish**. The chosen language covers the whole conversation and the output: questions, dish names, steps, the PDF and the preview.

- Fixed texts (the disclaimer, health warnings, target notices, PDF labels, food names) come from the scripts in the chosen language. Show them as printed. Do not translate or rephrase them, because a health warning must read the same every time.
- Food names: the scripts always check the Polish canonical `name`. You show the `label`. In Spanish, a label carries the English name in brackets, so the user can see which table food was counted.
- Messages of `check` are in Polish, because they are the app's repair messages written for you. Tell the user the gist in their language.

## Tools

The scripts live in this skill's `scripts/` folder. Run them with the sandbox's Node and Python, from any working folder. Work files (profile, answer, result) go in a work folder of your choice. The files for the user go to `/mnt/user-data/outputs/`, because the user can download from there.

```
node scripts/meal-prep.mjs foods --lang <en|pl|es> <name> [<name>...]   # table foods, any language
node scripts/meal-prep.mjs profile <profile.json>                        # checks the profile, computes the target
node scripts/meal-prep.mjs prompt <profile.json> --start YYYY-MM-DD --days N [--notes "..."]
node scripts/meal-prep.mjs check <profile.json> <plan.json> <recipes.json>
node scripts/meal-prep.mjs final <profile.json> <plan.json> <recipes.json> --out <result.json>
python scripts/render.py <result.json> /mnt/user-data/outputs
```

Every command prints JSON. It exits with 0 when the result is fine, 1 when it reports problems for you or the user, and 2 on wrong usage. `foods` returns, for each query, `exact` (a canonical name or null) and `matches` with `name` (canonical) and `label` (for the user). The profile's `language` sets the language of `profile`, `final` and the PDF. Never invent a number the scripts did not print. The food table and the nutrient values are readable in the skill's `data/` folder (sources in `data/ATTRIBUTION.md`); the scripts read them, you never compute from them.

## Flow

### 0. Language and start

If the user pasted a `MEAL-PROFILE` block (or an older `PLANER-PROFIL` one) or attached `profile.json` (or an older `profil.json`), save it as `profile.json` and run `profile`. The profile carries its language. If it is ok, show the target briefly in that language and go to step 3. If not, ask only about the fields it reports.

Otherwise, your first message offers the language in all three languages at once:

> **Choose your language / Wybierz język / Elige tu idioma:** English (default) · Polski · Español

If the user's first message already asks in Polish or Spanish, you may offer that language first, but still ask. If the answer is unclear, use English. Then say in two sentences, in the chosen language, what will happen: a few questions, the daily target, then a plan with recipes and a shopping list as a PDF. Then start the onboarding.

### 1. Onboarding (steps 1–4 of the app)

Read `references/onboarding.md` and ask its questions, one step per message, with the labels of the chosen language and the app's defaults. Look up every food name the user gives (another allergen, liked or disliked foods) with `foods --lang <lang>`, and store the canonical `name`. The checks work on table names, and a name outside the table cannot be excluded.

### 2. Target (step 5 of the app)

Write `profile.json` with `"language"` set (format in `references/onboarding.md`) and run `profile`. Present `target` as the reference describes, including `target.macros`. If the user enters their own target, add `ownTargetKcal` and run `profile` again.

Then give the profile back, so the user can bring it next time:
- copy `profile.json` to `/mnt/user-data/outputs/profile.json` for download;
- print it in a code block headed `MEAL-PROFILE`;
- say that in a Claude project they can put it in the project's instructions or files, and every chat in the project will see it.

### 3. New plan

Ask for the number of days (3–14, default 7), the start date (default: tomorrow), and any notes for this plan: what is in the fridge, guests, "lunches for two days". The notes are wishes for you. The scripts still scale every dish in proportion.

### 4. Dishes

Run `prompt`. It prints the app's own prompt for this profile, in Polish: the target, the hard constraints, the preferences, the meal slots and the output format. Follow it as your task. It is what the app would send to Claude, so the plan fits the app's rules.

What differs from the app:
- **Language.** Talk to the user in the chosen language, whatever the prompt says. Write dish `name`s and `steps` in the chosen language too.
- **Ingredient names.** You cannot see the food table. Before you write ingredients, look them all up in one `foods --lang <lang>` call, and write the canonical `name` (the `exact` one or one of `matches`), never a label.
- **Grams are proportions, of raw weights.** Write grams for one realistic portion. The script rescales every dish to the meal's share of the day, so the ratios between ingredients matter most. Every amount is the raw weight of the food as the table names it: grains, rice, pasta and dry pulses weighed dry, meat and fish raw. If the dish uses canned or cooked pulses, pick that table food (e.g. `ciecierzyca z puszki`). Write steps that say what to weigh before cooking.
- **Protein comes from the foods you choose.** The end of the prompt (in English) gives the day's protein, carbohydrates and fat, and the protein sources this user may eat. Build every meal, breakfast and snacks included, around one of them. Rice, pasta, bread or fruit cannot carry a meal's protein however the script scales them: it moves each ingredient by at most ±50%, which fine-tunes a balanced dish and nothing more. Add vegetables or wholegrains for fibre.
- **A plate a person can eat.** A meal should weigh at most 800 g of raw food; the prompt says how energy-dense that makes each dish. Soups, salads and vegetables are light: pair them with grains, pulses, bread, cheese, nuts or oil rather than serving them alone.
- **Little waste, sensible cost.** Plan from a short shopping list: use each fresh food in at least two meals, or serve a dish on two or three days (cook once, eat twice). Prefer foods that keep (dry pulses and grains, canned fish, frozen vegetables, eggs) and affordable staples over expensive one-off items. There are no prices in the data; judge cost as a careful shopper would.
- **Check before you show.** Save your draft as `plan.json` and `recipes.json` and run `check` (step 5) before showing anything, so the user only sees dishes that pass and are balanced.
- **Showing the dishes.** Show the dish list per day as the prompt asks, then wait for the user's acceptance or changes. Do not show the JSON to the user. A change by the user goes through `check` again.

### 5. Check

Run `check`. If it reports issues, fix only the dishes concerned. The `repairPrompt` lists them, with the nearest table names for unknown ones. Then run `check` again. Tell the user in one sentence, in their language, what was changed and why, for example "I swapped peanuts for pumpkin seeds: an allergen in your profile." If the same dish fails twice, propose a different dish to the user rather than looping.

When `check` is ok, read two more fields and fix what they report before the user sees the plan:

- `macros`: each dish's share of energy from protein, carbohydrates and fat, against `macros.target`. Every dish in `macros.lowProtein` must change: add or enlarge a protein source from the prompt's list, or replace the dish. Scaling cannot fix it.
- `waste`: fresh foods only one meal uses. Use each one in another meal too, repeat the dish on another day, or swap it for a food that keeps or one already on the list.
- `heavy`: dishes that would weigh more than `max` grams at their meal's kcal. Make each one denser (more grains, pulses, cheese, nuts or oil, less of the watery part). If many dishes are heavy because the target is high, suggest more meals a day to the user.

Run `check` again after the changes. Up to two rounds; if a dish still cannot fit (for example a breakfast the user insists on), keep it and say so in one sentence when you show the plan.

### 6. Portions and summary

Run `final ... --out result.json`. It checks again, splits the day target equally across the day's meals, sets the grams of every dish, and builds the shopping list.

Show a summary, like the app's "Before we save" screen: the days with their kcal and nutrition line, the dishes with kcal per portion, the `average` table (average day against the targets), the `warnings` and `errors` from the output, the short disclaimer (`notes[0]`) and the note that values and portions are estimates (`notes[1]`).

Macro `warnings` (protein below target, too much salt, little fibre…) never block. If protein is low on most days, offer to strengthen the dishes concerned (back to step 4); otherwise show them and let the user decide. The user accepts it or asks for changes. A change goes back to step 4 for the dishes concerned only.

`errors` (a dish without energy, a day below the floor) block the result. Fix the dish, or explain to the user why it cannot be fixed.

### 7. Result

Run `render.py`. It writes the PDF and the HTML preview to the outputs folder, named in the chosen language (`meal-plan-…`, `plan-posilkow-…`, `plan-de-comidas-…`). Give the user the PDF to download and show the HTML as a preview in the conversation. If you cannot show it inline, give the HTML file too. Close with one sentence: the profile file is what they bring to the next plan.

## Rules that keep the user safe

- **Allergens, excluded foods, diet and "don't suggest"** are checked by `check` and `final` on every dish. Do not skip a step, and do not change a dish after the check without checking again.
- **Free-text intolerances** are not checked by code. Respect them when choosing dishes, and tell the user once that the script does not check them.
- **The floor of the target** holds. Do not lower a portion by hand, because the script already keeps each day at or just above the target.
- **Health flags** inform and never block. Show their texts whenever the target is shown.
- **Do not give medical advice.** For targets from a doctor or dietitian, use the own-target path (`target.action`).

## What this skill does not do (yet)

There is no recipe library across plans, no swapping one meal in a finished plan (make a new plan instead), no prices, and no macro targets you set yourself: they come from the scripts, and they are off with any health flag. If the user asks for these, say so briefly and offer what is possible.
