# Lithuanian Docs Agent (`lithuanian-docs-agent`)

Lietuviškos dokumentacijos, repozitorijų aprašymų (`README.md`, `DEPLOY.md`, `docs/`) ir sukurtų sprendimų (architektūros, ADR, *runbook*) aprašymų įgūdis, suderintas su **Antigravity**, **Gemini CLI** ir **Gemini aplikacija (Skills)** per tą patį atvirą `SKILL.md` standartą.

## Palaikomos platformos

| Platforma | Veikimo būdas | Diegimas |
|---|---|---|
| **Gemini aplikacija (Skills)** | Švarus `SKILL.md` + `references/*.md` paketas (`.zip`, be skriptų) | **Menu > Customize > Skills > Create > Upload** pagal [gemini-app/SETUP.md](gemini-app/SETUP.md) |
| **Antigravity** | *On-demand* pluginas (`plugin.json` + `SKILL.md`) su lokalia VLKK paieška | `git clone` į `plugins/` arba `.agents/plugins/` |
| **Gemini CLI** | Standartinis `SKILL.md` + `gemini-extension.json` | Klonavimas į `~/.gemini/extensions/` arba `.gemini/skills/` |

---

## Greitas startas A: Gemini aplikacija (Skills: `.zip` įkėlimas)

1. Atsisiųskite paruoštą archyvą `lithuanian-docs-gemini-app.zip` ([iš GitHub Releases](https://github.com/alx-data/lithuanian-docs-agent/releases/latest)) arba sugeneruokite jį lokaliai:
   ```bash
   python scripts/build_gemini_skill.py --zip
   ```
2. Atidarykite [gemini.google.com](https://gemini.google.com) → **Menu** → **Customize** → **Skills** → **Create** → **Upload** ir įkelkite `.zip` archyvą (išsamiau – [gemini-app/SETUP.md](gemini-app/SETUP.md)).
3. Pokalbyje kvieskite `/lithuanian-docs` arba `@lithuanian-docs`, arba leiskite Gemini įgūdį aktyvuoti automatiškai.

---

## Greitas startas B: Antigravity ir Gemini CLI

### Globalus diegimas (visiems projektams)

**Windows (PowerShell):**
```powershell
git clone https://github.com/alx-data/lithuanian-docs-agent.git "$env:USERPROFILE\.gemini\config\plugins\lithuanian-docs-agent"
```

**macOS / Linux:**
```bash
git clone https://github.com/alx-data/lithuanian-docs-agent.git ~/.gemini/config/plugins/lithuanian-docs-agent
```

### Komandinis diegimas konkrečiame projekte

Įkelkite arba prijunkite repozitoriją į projekto `.agents/plugins/lithuanian-docs-agent` (arba užregistruokite per `.agents/plugins.json`).

### Pasirenkama: lokali VLKK taisyklių paieška (offline)

Į viešą repozitoriją nekeliame pilnų išorinių leidinių tekstų. Jei Antigravity ar Gemini CLI aplinkoje norite naudotis greita vietine VLKK punktų paieška (`lookup_rule.py`), vieną kartą paleiskite:

```bash
# Oficialios VLKK skyrybos taisyklės (be papildomų Python paketų):
python skills/lithuanian-docs/scripts/sync_vlkk.py --only skyryba

# Jei įdiegta pdfplumber ir norite ir 2022 m. rašybos taisyklių:
python skills/lithuanian-docs/scripts/sync_vlkk.py --only all
```

Patikra:
```bash
python skills/lithuanian-docs/scripts/lookup_rule.py --source skyryba --section 9.1
```

---

## Kaip prisitaikyti savo poreikiams

1. **Savo stilius ir terminų žodynas (neperrašomas atnaujinant):**
   - **Konkrečiame projekte (Antigravity):** susikurkite `.agents/lt-style.md` ir `.agents/lt-glossary.md` pagal šablonus iš [`examples/`](examples/). Jie automatiškai turi aukščiausią prioritetą.
   - **Globaliai plugine:** nukopijuokite šablonus į `custom/style.local.md` ir `custom/glossary.local.md` (šie failai įtraukti į `.gitignore`, todėl `git pull` jų neištrins).
   - **Gemini aplikacijoje:** susikurkite atskirą organizacijos žodyno įgūdį pagal [`examples/glossary.template.md`](examples/glossary.template.md) ir derinkite juos kartu pokalbyje (*skill stacking*).
2. **IT / inžinerinis, duomenų architektūros vs. viešojo sektoriaus tonas:**
   - Pasirinkite paruoštą pavyzdį [`examples/style-tech-docs.md`](examples/style-tech-docs.md), [`examples/style-public-sector.md`](examples/style-public-sector.md) arba duomenų architektūros žodyną [`examples/glossary-data-engineering.md`](examples/glossary-data-engineering.md).
3. **Aktyvavimo ribų keitimas:**
   - Redaguokite [`skills/lithuanian-docs/SKILL.md`](skills/lithuanian-docs/SKILL.md) arba [`templates/gemini-app-skill.tmpl.md`](templates/gemini-app-skill.tmpl.md) `description` lauką (išlaikant ≤ 1 024 simbolių ribą).

---

## Repozitorijos struktūra

```text
lithuanian-docs-agent/
├── plugin.json                         # Antigravity plugino manifestas
├── gemini-extension.json               # Gemini CLI plėtinio manifestas
├── assets/logo.svg                     # Plugino logotipas
├── skills/lithuanian-docs/             # Bendras žinių šaltinis (Single Source of Truth)
│   ├── SKILL.md                        # Antigravity / Gemini CLI instrukcija
│   ├── references/                     # Neutralios kalbos ir dokumentacijos žinios
│   ├── resources/                      # Lokaliai parsiunčiami VLKK šaltiniai (.gitignored)
│   └── scripts/                        # lookup_rule.py ir sync_vlkk.py
├── templates/gemini-app-skill.tmpl.md  # Gemini App Skill šablonas
├── gemini-app/                         # Sugeneruotas paketas Gemini aplikacijai (be skriptų)
│   ├── SETUP.md
│   ├── SKILL.md
│   └── references/                     # 5 neutralūs .md failai
├── examples/                           # Stiliaus ir žodyno šablonai
├── custom/                             # Vartotojo *.local.md failai (.gitignored)
├── scripts/build_gemini_skill.py       # Sugeneruoja gemini-app/ ir .zip archyvą
└── tests/test_scripts.py               # Automatiniai patikrinimai
```

## Atnaujinimas ir vystymas

Pakeitus failus kataloge `skills/lithuanian-docs/references/` arba `templates/gemini-app-skill.tmpl.md`, pergeneruokite Gemini aplikacijos paketą ir paleiskite testus:

```bash
python scripts/build_gemini_skill.py --zip
python scripts/build_gemini_skill.py --check
python -m unittest discover -s tests -v
```

## Licencija ir priskyrimas

[MIT](LICENSE). Šis projektas sukurtas remiantis [Darth-Carrotpie/language-skill-LT](https://github.com/Darth-Carrotpie/language-skill-LT) (MIT licencija). Išsami informacija apie šaltinius ir autorių teises – faile [NOTICE.md](NOTICE.md).
