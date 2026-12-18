# Priskyrimas ir šaltinių pastabos (NOTICE)

## Pirminis šaltinis

Šis projektas yra sukurtas remiantis ir pritaikant [Darth-Carrotpie/language-skill-LT](https://github.com/Darth-Carrotpie/language-skill-LT) (MIT licencija, Copyright (c) 2026 Darth-Carrotpie).

Pagrindiniai pakeitimai ir papildymai šiame projekte:
- Aprėptis pritaikyta techninei, repozitorijų (`README.md`, `DEPLOY.md`, `docs/`) ir sukurtų sprendimų (architektūros, ADR, *runbook*) dokumentacijai bei dalykiniams aprašymams.
- Pridėtas Antigravity plugino manifestas (`plugin.json`) ir Gemini CLI suderinamumas (`gemini-extension.json`).
- Pridėtas *overlay* mechanizmas vartotojo stiliui ir žodynui (`.agents/lt-*.md` bei `custom/*.local.md`), kad atnaujinimai neperrašytų lokalių taisyklių.
- Sukurtas `scripts/build_gemini_skill.py`, leidžiantis iš to paties žinių šaltinio automatiškai sugeneruoti švarų `SKILL.md` + `.zip` paketą Gemini aplikacijai (Skills).
- Pridėtas vietinis VLKK taisyklių paruošimo (`sync_vlkk.py`) ir paieškos (`lookup_rule.py`) įrankis.

## Teisinės pastabos dėl išorinių VLKK šaltinių

Į šią viešą repozitoriją **nėra keliami** pilni išorinių norminių leidinių ar žodynų tekstai:
- Valstybinės lietuvių kalbos komisijos (VLKK) nutarimas Nr. N-8 (178) *„Dėl Lietuvių kalbos skyrybos taisyklių“* pasiekiamas oficialiame Teisės aktų registre (`e-tar.lt`).
- Leidinys *„Lietuvių kalbos rašyba: taisyklės, komentarai, patarimai“* (VLKK nutarimas Nr. N-1 (190), 2022) ir kiti žodynai (`ekalba.lt`, `terminai.vlkk.lt`, VLE) lieka savo autorių ir leidėjų nuosavybe.

Naudotojas gali pats lokaliai susigeneruoti asmeninę offline kopiją paieškai naudodamas `skills/lithuanian-docs/scripts/sync_vlkk.py` arba prisegdamas oficialius dokumentus prie savo Gemini įgūdžio.
