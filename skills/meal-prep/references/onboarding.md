# Onboarding: the app's questions, step by step

The same steps, options and order as the app's onboarding (diet-app spec 10 sections 4.2–4.6, app strings `apps/web/src/strings/pl.ts`). Ask one step per message, in the user's language, with the labels of that language's column. Accept free-form answers („170 cm, 68 kg, 30 lat”, "I'm 30, 170, 68 kg") and map them to the values in the first column. Values go into the profile file and are never shown to the user.

Texts the user must read word for word (disclaimer, health warnings, target notices) come from the scripts in the right language. Show them as printed, never your own version.

## Step 1 of 5 · About you

Show the full disclaimer first. It is `target.disclaimer` of `profile`, so before a profile exists, use the line of the chosen language:
- en: "This is not medical advice. The kcal target is an approximate estimate from a formula and does not replace a consultation with a doctor or dietitian."
- pl: „To nie jest porada medyczna. Cel kcal to orientacyjne wyliczenie ze wzoru i nie zastępuje konsultacji z lekarzem lub dietetykiem.”
- es: «Esto no es un consejo médico. El objetivo de kcal es una estimación aproximada a partir de una fórmula y no sustituye la consulta con un médico o dietista.»

| Value | English | Polski | Español |
|---|---|---|---|
| `sex`: `female` / `male`, no default (only used in the Mifflin-St Jeor formula) | Sex for the formula: Female / Male | Płeć do wzoru: Kobieta / Mężczyzna | Sexo para la fórmula: Mujer / Hombre |
| `age`: 14–100, whole years (under 18 gets the `under18` warning automatically) | Age | Wiek | Edad |
| `heightCm`: 120–230, whole cm | Height (cm) | Wzrost (cm) | Altura (cm) |
| `weightKg`: 30–300, one decimal at most | Weight (kg) | Waga (kg) | Peso (kg) |

## Step 2 of 5 · Activity and goal

"Describe a usual week, not your best one" / „Opisz zwykły tydzień, nie ten najlepszy.” / «Describe una semana normal, no la mejor.» No option is preselected.

| `activity` | English | Polski | Español |
|---|---|---|---|
| `sedentary` | Little movement: desk job, no regular training | Mało ruchu: praca siedząca, bez regularnych treningów | Poco movimiento: trabajo sentado, sin entrenar con regularidad |
| `light` | Some movement: walks or training 1–2 times a week | Trochę ruchu: spacery albo trening 1–2 razy w tygodniu | Algo de movimiento: paseos o entrenar 1–2 veces por semana |
| `moderate` | Moderate: training 3–4 times a week or a lot of walking | Umiarkowanie: trening 3–4 razy w tygodniu albo dużo chodzenia | Moderado: entrenar 3–4 veces por semana o caminar mucho |
| `high` | A lot: training 5–6 times a week or physical work | Dużo ruchu: trening 5–6 razy w tygodniu albo praca fizyczna | Mucho: entrenar 5–6 veces por semana o trabajo físico |
| `veryHigh` | Very much: hard training every day or heavy physical work | Bardzo dużo ruchu: intensywny trening codziennie albo ciężka praca fizyczna | Muchísimo: entrenamiento intenso a diario o trabajo físico pesado |

| `goal` | English | Polski | Español |
|---|---|---|---|
| `lose` | Lose weight: we subtract 15% of your needs | Schudnąć: odejmiemy 15% zapotrzebowania | Adelgazar: restamos un 15 % de tus necesidades |
| `maintain` | Maintain: target equal to your needs | Utrzymać: cel równy zapotrzebowaniu | Mantener: objetivo igual a tus necesidades |
| `gain` | Gain weight: we add 10% to your needs | Przytyć: dodamy 10% zapotrzebowania | Ganar peso: sumamos un 10 % a tus necesidades |

Use only the percentages. Give no weight-loss estimates and no macro talk.

## Step 3 of 5 · What to avoid

Say that these are hard exclusions: the planner rejects a dish that contains them. Also say that the planner does not know product labels and does not exclude traces of allergens, so with a strong allergy the user should read the label. "None" is a valid answer in every group.

**Allergens** (`allergens`), the 14 of the EU list:

| Value | English | Polski | Español |
|---|---|---|---|
| `cerealsWithGluten` | Gluten | Gluten | Gluten |
| `crustaceans` | Crustaceans | Skorupiaki | Crustáceos |
| `eggs` | Eggs | Jaja | Huevos |
| `fish` | Fish | Ryby | Pescado |
| `peanuts` | Peanuts | Orzeszki ziemne | Cacahuetes |
| `soybeans` | Soy | Soja | Soja |
| `milk` | Milk | Mleko | Leche |
| `treeNuts` | Tree nuts | Orzechy | Frutos de cáscara |
| `celery` | Celery | Seler | Apio |
| `mustard` | Mustard | Gorczyca | Mostaza |
| `sesame` | Sesame | Sezam | Sésamo |
| `sulphites` | Sulphites | Dwutlenek siarki | Sulfitos |
| `lupin` | Lupin | Łubin | Altramuces |
| `molluscs` | Molluscs | Mięczaki | Moluscos |

- **Other allergen** (goes into `excludedFoods`): it must be a table food. Run `foods --lang <lang>` and let the user pick one of the matches by its `label`. Store its `name`. Only table foods can be excluded by code; if nothing matches, say so.
- **Intolerances** (`intolerances`, free text): lactose, fructose, histamine, sorbitol, or the user's own words. Say that they go to Claude as written, but the script does not check them.
- **Diet** (`dietType`): `omnivore` Everything / Wszystko / De todo; `vegetarian` Vegetarian / Wegetariańska / Vegetariana; `pescatarian` Pescatarian / Pescowegetariańska / Pescetariana; `vegan` Vegan / Wegańska / Vegana.
- **Health** (`healthFlags`). It helps plan safely; in these cases the target is set by a doctor or dietitian.

| Value | English | Polski | Español |
|---|---|---|---|
| `pregnancyOrBreastfeeding` | Pregnancy or breastfeeding | Ciąża lub karmienie piersią | Embarazo o lactancia |
| `diabetes` | Diabetes | Cukrzyca | Diabetes |
| `kidneyDisease` | Kidney disease | Choroba nerek | Enfermedad renal |
| `eatingDisorderHistory` | History of eating disorders | Zaburzenia odżywiania w przeszłości | Antecedentes de trastornos alimentarios |
| `under18` | Under 18 (set automatically from the age) | Wiek poniżej 18 lat (automatycznie) | Menor de 18 años (automático) |

With `eatingDisorderHistory`, do not offer "lose weight". A chosen `lose` is counted as `maintain`, and the script returns the notice. Flags never block anything. Their warnings come from `profile` (`target.notices`) together with the action `target.action`: if the user has a daily kcal from a specialist, store it as `ownTargetKcal` (whole number, 500–6000).

- **Don't suggest** (`blocked`, optional): names of dishes the user never wants proposed.

## Step 4 of 5 · Tastes and routine

Everything here is optional and has a default. Offer the defaults and let the user accept them in one answer.

- **I like / I don't like** (`taste.likedFoods`, `taste.dislikedFoods`): table foods only, via `foods --lang <lang>`. "Don't like" is a preference that Claude avoids; hard exclusions belong in step 3.
- **Cuisines** (`taste.cuisines`): free words, for example Polish, Italian, Asian. Default: none.
- **Meals per day** (`taste.mealsPerDay`): 2–5, default 3. Slots: 2 = lunch, dinner; 3 adds breakfast; 4 adds a snack; 5 adds a second breakfast.
- **Equipment** (`taste.equipment`): default oven, microwave, blender. Store them in the user's words.
- **Cooking time on weekdays** (`taste.weekdayCookingMinutes`): 15 / 30 / 45+ min (store 45), default 30.
- **Cooking time at the weekend** (`taste.weekendCookingMinutes`): 30 / 60 min / no limit (store 0), default 60.

## Step 5 of 5 · Your daily target

Write the profile file and run `profile`. Show:

- `target.label` and the target as one large number;
- `target.derivation` (how it was calculated);
- every line of `target.notices`, and with them `target.action`;
- the macros: when `target.macros.enabled`, its `label` with protein, carbohydrates and fat in grams, then `derivation` and `limits` as printed; otherwise its `note`, as printed;
- `target.disclaimer`.

Offer to adjust: the user may enter their own target (500–6000 kcal) instead of the formula, or go back to the formula by removing it.

## The profile file

Food names in the profile are the canonical `name`s that `foods` returns, never the labels.

```json
{
  "format": "meal-profile.v1",
  "language": "en",
  "sex": "female",
  "age": 34,
  "heightCm": 168,
  "weightKg": 70,
  "activity": "light",
  "goal": "lose",
  "allergens": ["peanuts"],
  "intolerances": ["lactose"],
  "excludedFoods": ["kiwi"],
  "dietType": "omnivore",
  "healthFlags": [],
  "taste": {
    "likedFoods": ["brokuł"],
    "dislikedFoods": [],
    "cuisines": ["Italian"],
    "mealsPerDay": 3,
    "equipment": ["oven", "microwave", "blender"],
    "weekdayCookingMinutes": 30,
    "weekendCookingMinutes": 60
  },
  "blocked": []
}
```

`ownTargetKcal` is added only when the user gives a target from a specialist.
