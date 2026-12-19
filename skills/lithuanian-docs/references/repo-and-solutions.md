# Repozitorijų ir sukurtų sprendimų aprašymai

Skirta `README.md`, `DEPLOY.md`, `docs/`, architektūros aprašymams, ADR (Architecture Decision Records), *runbook* instrukcijoms ir įgyvendintų sprendimų santraukoms.

## 1. Repozitorijos aprašymo (`README.md`) struktūra

Laikykis glaustumo: skaitytojas per 30 sekundžių turi suprasti, ką projektas daro, kaip jį paleisti ir kur rasti svarbiausius failus.

1. **Paskirtis (1–2 sakiniai):** ką sistema daro, kam skirta ir kokioje aplinkoje veikia.
2. **Katalogų ir komponentų struktūra:** trumpas `tree` blokas arba lentelė su vienos eilutės paaiškinimais (veikiamąja rūšimi).
3. **Reikalavimai ir priklausomybės:** tikslūs įrankiai, versijos, prieigos ar aplinkos kintamieji (be slaptažodžių ar raktų).
4. **Paleidimas ir diegimas:** nukopijuojamos komandos eilės tvarka (atskiriant Windows PowerShell ir Linux/macOS, jei skiriasi).
5. **Konfigūracija ir diagnostika:** pagrindiniai parametrai, testų paleidimas, dažniausios klaidos.
6. **Ribojimai ir nuorodos:** žinomi apribojimai ir nuorodos į detalesnius dokumentus.

## 2. Diegimo vadovas (`DEPLOY.md`) ir *runbook*

Aprašant diegimą ir operacinį palaikymą, pateik tik tai, ko reikia norint saugiai paleisti ir patikrinti sistemą:

1. **Aplinkos kintamieji ir paslaptys:** kintamojo pavadinimas, paskirtis ir ar jis privalomas (be tikrų reikšmių).
2. **Diegimo eiga:** tikslios komandos eilės tvarka pagal aplinką (pvz., *parengiamoji* ir *gamybinė*).
3. **Veikimo patikra (*smoke test*):** kaip įsitikinti, kad diegimas sėkmingas (konkretus galinis taškas, komanda ar veiklos žurnalo (*logs*) įrašas).
4. **Grąžinimas į ankstesnę versiją (*rollback*):** ką daryti, jei diegimas nepavyko arba sukėlė klaidų.

## 3. Sukurto sprendimo ir ADR aprašymas

Aprašydamas įgyvendintą sprendimą, migraciją ar architektūrinį pasirinkimą:

- **Kontekstas ir problema:** koks konkretus poreikis ar ribojimas lėmė sprendimą.
- **Sprendimas ir veikimo srautas:** kaip sistema veikia dabar (esamuoju laiku, jei tai jau veikianti architektūra), kokie komponentai tarpusavyje bendrauja.
- **Alternatyvos ir kompromisai (*trade-offs*):** ką svarstėme, kodėl pasirinktas būtent šis variantas ir ko atsisakėme.
- **Rizikos ir priklausomybės:** kas gali sugesti, nuo ko sprendimas priklauso (pvz., išoriniai API, OS ribojimai, tinklo politika).
- **Palaikymas ir pakeitimų instrukcija (*runbook*):** kaip atnaujinti, patikrinti veikimą ir prireikus grąžinti ankstesnę būseną (*rollback*).

### Būsenos ir faktų tikslumas

- **Faktas (jau įgyvendinta):** *Skriptas `deploy.py` sugeneruoja platinimo paketą į `dist/`.*
- **Sprendimas / riba:** *Palikome atskirą `local/` katalogą, kad atnaujinimai neperrašytų vietinių nustatymų.*
- **Rekomendacija / tolesnis žingsnis:** *Prieš keliant į pagrindinę šaką verta paleisti automatinius testus.*
- Niekada nerašyk „įgyvendinta“ arba „patikrinta“, jei pakeitimas tik suplanuotas ar nebuvo paleistas.

## 4. Praktinės techninės dokumentacijos konvencijos

- **Antraštės (*Sentence case*):** lietuviškose Markdown antraštėse didžiąja raide rašyk tik pirmą žodį ir tikrinius vardus (*Diegimo eiga ir patikra*, ne *Diegimo Eiga ir Patikra*).
- **Diagramos (pvz., Mermaid):** mazgų etiketes ir ryšių aprašus rašyk lietuviškai, išskyrus tikslius sistemų, servisų ar lentelių identifikatorius.
- **SQL ir kodo komentarai:** derink pagal projekto standartą; lietuviškuose komentaruose išlaikyk diakritikus.
- **Klaidų pranešimai ir veiklos žurnalas (*logs*):** sistemos klaidos tekstą cituok tiksliai originalo kalba, o paaiškinimą pateik lietuviškai.

## 5. Techninių terminų ir identifikatorių jungimas

Techninėje dokumentacijoje **dirbtinai neversk** programavimo kalbų, įrankių, CLI komandų, failų pavadinimų ir kodo identifikatorių (`Python`, `SQL`, `schema.yml`, `CI/CD`). Formatavimo standartas: įterptinio kodo stilių (*inline code*) naudok tik tiksliems failams, komandoms ir kodo identifikatoriams, o *kursyvą* – pasiskolintiems procesų ir metodologijų terminams (*pull request*, *commit*, *branch*, *runbook*, *rollback*, *skill stacking*). Kad lietuviškas sakinys skambėtų natūraliai:

| Vengti | Geriau | Kodėl |
|---|---|---|
| `plugin.json`'e nurodoma versija | Faile `plugin.json` nurodoma versija | Atraminis žodis priima linksnį, identifikatorius lieka tikslus. |
| Paleidus `build.py`ą | Paleidus skriptą `build.py` | Be dirbtinių galūnių prie failų plėtinių. |
| API's yra sukonfigūruotas | Sukonfigūruota API prieiga (arba Sukonfigūruotas API) | Be pleonazmo „API sąsaja“ ir be žargono galūnės. |
| Šis PR'as buvo sumergintas | Šis *pull request* jau prijungtas / sulietas | Be žargono priesagų prie angliškų trumpinių. |
| Atlikti testų paleidimą | Paleisti testus | Tiesus veiksmažodis vietoj daiktavardinio kanceliarito. |
| Konfigūracija yra saugoma JSON formate | Konfigūracija saugoma JSON formatu | Įnagininkas *formatu*, o ne *formate*. |
