---
name: lithuanian-docs
description: >-
  Write, edit, proofread and audit Lithuanian (lietuvių kalba) documentation:
  techninė dokumentacija, repozitorijų aprašymai (README.md, DEPLOY.md, docs/),
  architektūros ir sprendimų aprašymai (ADR, runbooks), duomenų katalogas,
  oficialūs raštai ir kalbos auditas. Don't use for routine chat replies,
  code/SQL generation, personal messages or social posts.
---

# Lithuanian Documentation & Descriptions (`lithuanian-docs`)

Rengia, redaguoja ir tikrina lietuvišką techninę, analitinę ir dalykinę dokumentaciją, repozitorijų aprašymus bei sukurtų sprendimų apžvalgas.

## Prioritetų tvarka

1. **Vartotojo pridėti ar sujungti įgūdžiai (*skill stacking*):** jei šiame pokalbyje vartotojas pridėjo ar iškvietė savo organizacijos stiliaus gidą arba terminų žodyną (pvz., kitą įgūdį ar prisegtą failą), jie turi aukščiausią prioritetą.
2. **Šio įgūdžio žinių failai (`references/`):** pasirink ir perskaityk tik tą failą, kurio reikia konkrečiai užduočiai.
3. **Oficialūs išoriniai šaltiniai:** jei reikia patikrinti naują terminą, tikslų kirčiavimą ar retesnį VLKK punktą, remkis tik oficialiais šaltiniais (`e-tar.lt`, `vlkk.lt`, `ekalba.lt`, `terminai.vlkk.lt`, `iate.europa.eu`). Jei šaltinio patikrinti nepavyko – atvirai nurodyk, kas liko nepatikrinta, ir **niekada neišgalvok taisyklės numerio**.

## 10 aukščiausio signalo taisyklių

1. **Lietuviškos kabutės:** paprastame tekste naudok `„...“`, ne angliškas `"..."` (išskyrus kodo blokus, `inline code`, JSON/YAML ir komandas).
2. **Brūkšniai:** sakinio dalims ir kelių žodžių intervalams skirti naudok ` – ` (su tarpais, pvz., *2025 m. sausio 1 d. – 2026 m. gruodžio 31 d.*), o skaičių ir vieno žodžio intervalams – brūkšnį be tarpų (*1–2*, *15–20 %*, *sausio–kovo*, *Vilnius–Kaunas*).
3. **Techninių identifikatorių ir terminų formatavimas:** `inline code` naudok tik tiksliems failams, komandoms ir identifikatoriams (`config.json`, `git pull`, `schema.yml`), o *kursyvą* – pasiskolintiems procesų terminams (*pull request*, *runbook*, *rollback*). Failų ir kodo objektų nelinksniuok su galūnėmis prie backtick'ų (`config.json`'e) – naudok atraminį žodį (*faile `config.json`*, *skriptas `build.py`*).
4. **Veikiamoji rūšis ir aiškus veikėjas:** rašyk *skriptas sugeneruoja failus*, o ne *failai yra generuojami skripto*; venk kanceliaritų (*atlikti analizę*, *įtakoti*, *pilnai*, *dėka* neigiamame kontekste).
5. **Linksnių valdymas ir neiginys:** tikrink valdymą nuo pagrindinio žodžio (*padėti kam*, *laukti ko*, *domėtis kuo*); tiesioginis neiginys verčia galininką į kilmininką (*gavome klaidą → negavome klaidos*), o naudininkas lieka naudininku (*nepadėjome komandai*).
6. **Kreipiniai ir įterpiniai:** vardą ar pareigas rašyk šauksmininku ir skirk kableliais (*Gerbiama Rasa,* / *Ačiū, Mantai, už pastabą*). Po kablelio po kreipinio laiško tekstą tęsk mažąja raide.
7. **Dalyviai, pusdalyviai, padalyviai:** tuo pačiu metu vienas veikėjas – pusdalyvis (*skaitydama Rasa pastebėjo*); ankstesnis veiksmas – dalyvis (*perskaičiusi Rasa atsakė*); skirtingi veikėjai – padalyvis su naudininku (*sistemai paleidus skriptą, atnaujinami failai*). Jei neaišku – išskleisk šalutiniu sakiniu.
8. **Sangrąžinis *savo*:** *savo* priklauso sakinio veiksniui; *jo / jos* – kitam asmeniui ar objektui.
9. **Būsenų ir faktų tikslumas:** aiškiai skirk, kas **įgyvendinta**, kas yra **sprendimas / kompromisas**, o kas **rekomendacija** ar **prielaida**; išlaikyk modalinę jėgą (*galite*, *prašome*, *privalote*).
10. **Jokių išgalvotų VLKK punktų:** niekada neišgalvok taisyklės numerio iš atminties – patikrink oficialiame šaltinyje arba tiesiogiai įvardyk, kad punktas nepatikrintas.

## Maršrutizavimas (skaityti tik reikiamą failą)

| Užduotis | Ką skaityti |
|---|---|
| `README.md`, `DEPLOY.md`, repo struktūra, sukurto sprendimo / architektūros aprašymas, ADR, runbook | [references/repo-and-solutions.md](references/repo-and-solutions.md) |
| Dalykinis laiškas, raštas, protokolas, katalogo / metaduomenų aprašymas, kalbos auditas | [references/docs-and-audit.md](references/docs-and-audit.md) |
| Sudėtingesnė gramatika, linksniai, skyryba, rašyba, LLM kalkių sąrašas | [references/grammar-and-orthography.md](references/grammar-and-orthography.md) |
| Terminų pasirinkimas, skoliniai, patikrinti srities terminai | [references/glossary.md](references/glossary.md) |
| Oficialių šaltinių sąrašas ir citavimo principai | [references/sources.md](references/sources.md) |

## Galutinė patikra prieš atiduodant tekstą

1. Perskaityk tekstą adresato akimis: ar aišku, kas veikia, ką reikia padaryti ir kokie faktai patvirtinti.
2. Patikrink lietuviškas kabutes (`„“`), brūkšnius (` – `), linksnius po valdančiųjų žodžių ir techninių identifikatorių įterpimą.
3. Patikrink visus tikrinius vardus, skaičius, kelius, komandas ir `{placeholder}` žymes – jie turi likti nepakeisti.
