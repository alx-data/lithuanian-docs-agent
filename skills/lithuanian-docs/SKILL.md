---
name: lithuanian-docs
description: >-
  Write, edit, proofread and audit Lithuanian (lietuvių kalba) documentation,
  repository descriptions (README.md, DEPLOY.md, docs/), architecture and
  solution summaries (ADR, runbooks), data catalog descriptions, official
  letters and language audits (techninė dokumentacija, architektūros aprašymas,
  duomenų katalogas, oficialūs raštai, redagavimas, kalbos auditas).
  Don't use for routine chat replies, code/SQL generation, brief Q&A answers,
  personal messages or social media posts.
---

# Lithuanian Documentation & Descriptions (`lithuanian-docs`)

Rengia, redaguoja ir tikrina lietuvišką techninę, analitinę ir dalykinę dokumentaciją, repozitorijų aprašymus bei sukurtų sprendimų apžvalgas.

## Prioritetų tvarka

1. **Aktyvaus projekto pritaikymai:** jei projekte yra `.agents/lt-style.md` arba `.agents/lt-glossary.md` (arba projekto `AGENTS.md` / dokumentacijos šablonas), jie turi aukščiausią prioritetą.
2. **Lokalūs plugino pritaikymai:** jei egzistuoja `custom/style.local.md` arba `custom/glossary.local.md` (plugino šaknyje), taikyk juos prieš numatytąsias taisykles.
3. **Numatytosios žinios (`references/`):** perskaityk tik tuos failus, kurių reikia užduočiai (dažniausiai 1–2).
4. **Lokalios VLKK normos (`lookup_rule.py`):** jei naudotojas yra susigeneravęs lokalius šaltinius per `sync_vlkk.py`, tikrink tikslų punktą skriptu `scripts/lookup_rule.py`.
5. **Išoriniai šaltiniai:** tik kai reikia patikrinti neaiškų oficialų terminą ar formalaus audito punktą, kurio nėra lokaliai – naudok `search_web` su `domain` filtru (`e-tar.lt`, `vlkk.lt`, `ekalba.lt`, `terminai.vlkk.lt`, `iate.europa.eu`), o interaktyvioms paieškos formoms deleguok `browser` subagentui. Jei šaltinis nepasiekiamas – atvirai įvardyk, kas liko nepatikrinta.

## 10 aukščiausio signalo taisyklių

1. **Lietuviškos kabutės:** paprastame tekste naudok `„...“`, ne angliškas `"..."` (išskyrus kodo blokus, įterptinį kodą, JSON/YAML ir komandas).
2. **Brūkšniai:** sakinio dalims ir kelių žodžių intervalams skirti naudok ` – ` (su tarpais, pvz., *2025 m. sausio 1 d. – 2026 m. gruodžio 31 d.*), o skaičių ir vieno žodžio intervalams – brūkšnį be tarpų (*1–2*, *15–20 %*, *sausio–kovo*, *Vilnius–Kaunas*).
3. **Techninių identifikatorių ir terminų formatavimas:** įterptinio kodo stilių (*inline code*) naudok tik tiksliems failams, komandoms ir identifikatoriams (`config.json`, `git pull`, `schema.yml`), o *kursyvą* – pasiskolintiems procesų, metodologijų ir sąvokų terminams (*pull request*, *runbook*, *trade-offs*, *Sentence case*). Failų ir kodo objektų nelinksniuok su galūnėmis prie įterptinio kodo žymių (`` ` ``) – naudok atraminį žodį (*faile `config.json`*, *skriptas `build.py`*).
4. **Veikiamoji rūšis ir aiškus veikėjas:** rašyk *skriptas sugeneruoja failus*, o ne *failai yra generuojami skripto*; venk kanceliaritų (*atlikti analizę*, *įtakoti*, *pilnai*, *dėka* apie įrankius, reiškinius ar neigiamas priežastis).
5. **Linksnių valdymas ir neiginys:** tikrink valdymą nuo pagrindinio žodžio (*padėti kam*, *laukti ko*, *domėtis kuo*); tiesioginis neiginys verčia galininką į kilmininką (*gavome klaidą → negavome klaidos*), o naudininkas lieka naudininku (*nepadėjome komandai*).
6. **Kreipiniai ir įterpiniai:** vardą ar pareigas rašyk šauksmininku ir skirk kableliais (*Gerbiama Rasa,* / *Ačiū, Mantai, už pastabą*). Po kablelio po kreipinio laiško tekstą tęsk mažąja raide.
7. **Dalyviai, pusdalyviai, padalyviai:** tuo pačiu metu vienas veikėjas – pusdalyvis (*skaitydama Rasa pastebėjo*); ankstesnis veiksmas – dalyvis (*perskaičiusi Rasa atsakė*); skirtingi veikėjai – padalyvis su naudininku (*sistemai paleidus skriptą, atnaujinami failai*). Jei neaišku – išskleisk šalutiniu sakiniu.
8. **Sangrąžinis *savo*:** *savo* priklauso sakinio veiksniui; *jo / jos* – kitam asmeniui ar objektui.
9. **Būsenų ir faktų tikslumas:** aiškiai skirk, kas **įgyvendinta**, kas yra **sprendimas / kompromisas**, o kas **rekomendacija** ar **prielaida**; išlaikyk modalinę jėgą (*galite*, *prašome*, *privalote*).
10. **Jokių išgalvotų VLKK punktų:** niekada neišgalvok taisyklės numerio iš atminties – patikrink per `lookup_rule.py` arba oficialų šaltinį, o jei nepatikrinta – taip ir nurodyk.

## Darbo režimai

- **Rašymas:** grąžink gatavą tekstą prašomu formatu, be perteklinių įžangų.
- **Redagavimas:** grąžink švariai perrašytą tekstą išlaikydamas jo struktūrą; trumpą esminių pakeitimų santrauką pridėk tik tada, kai pakeitimai svarbūs ar jų prašoma.
- **Auditas:** grąžink pagal svarbą suskirstytą radinių lentelę (žr. [references/docs-and-audit.md](references/docs-and-audit.md)).

## Maršrutizavimas (skaityti tik reikiamus failus, dažniausiai 1–2)

- `README.md`, `DEPLOY.md`, repo struktūra, sukurto sprendimo / architektūros aprašymas, ADR, *runbook* → [references/repo-and-solutions.md](references/repo-and-solutions.md)
- Dalykinis laiškas, raštas, protokolas, duomenų katalogo / metaduomenų aprašymas, kalbos auditas → [references/docs-and-audit.md](references/docs-and-audit.md)
- Sudėtingesnė gramatika, linksniai, skyryba, skaičių formatavimas, rašyba, LLM kalkių sąrašas → [references/grammar-and-orthography.md](references/grammar-and-orthography.md)
- Terminų pasirinkimas, skoliniai, patikrinti IT ir architektūros terminai → [references/glossary.md](references/glossary.md)
- Oficialių šaltinių sąrašas ir kada tikrinti internete → [references/sources.md](references/sources.md)

## Lokali paieška (`lookup_rule.py`) ir VLKK sinchronizavimas

**Niekada neskaityk pilnų `resources/vlkk-*.md` failų per `read_file`** – jie dideli ir užkimš kontekstą. Naudok greitą lokalią paiešką:

```bash
python skills/lithuanian-docs/scripts/lookup_rule.py --source all --query "valdytojas"
python skills/lithuanian-docs/scripts/lookup_rule.py --source skyryba --section 9.1
python skills/lithuanian-docs/scripts/lookup_rule.py --source rasyba --section 8.5
```

Jei `skyryba` ar `rasyba` dar neparsisiųsti į `resources/`, naudotojas gali vieną kartą paleisti:

```bash
python skills/lithuanian-docs/scripts/sync_vlkk.py --only skyryba
```

## Galutinė patikra prieš atiduodant tekstą

1. Perskaityk tekstą adresato akimis: ar aišku, kas veikia, ką reikia padaryti ir kokie faktai patvirtinti.
2. Patikrink lietuviškas kabutes (`„“`), brūkšnius (` – ` ir `1–2`), linksnius po valdančiųjų žodžių ir techninių identifikatorių įterpimą.
3. Patikrink visus tikrinius vardus, skaičius, kelius, komandas ir kintamųjų žymes (pvz., `{count}`) – jie turi likti nepakeisti.
