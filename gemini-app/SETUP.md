# Naudojimas Gemini aplikacijoje (Skills)

Gemini aplikacija (`gemini.google.com`) palaiko atvirą `SKILL.md` įgūdžių standartą ir `.zip` paketo įkėlimą.

## Įdiegimas (3 žingsniai)

1. Atsisiųskite paruoštą archyvą `lithuanian-docs-gemini-app.zip` ([iš GitHub Releases](https://github.com/alx-data/lithuanian-docs-agent/releases/latest)) **arba** sugeneruokite jį lokaliai:
   ```bash
   python scripts/build_gemini_skill.py --zip
   ```
   *(Archyvo šaknyje turi būti `SKILL.md` ir `references/*.md` – be jokių `.py` skriptų ar paslėptų sistemos failų.)*
2. Atsidarykite [gemini.google.com](https://gemini.google.com) → **Menu** → **Customize** → **Skills** → **Create** → **Upload**.
3. Įkelkite `lithuanian-docs-gemini-app.zip` ir išsaugokite.

## Naudojimas ir derinimas (*skill stacking*)

- **Pokalbyje:** iškvieskite įgūdį tiesiogiai įrašydami `/lithuanian-docs` arba `@lithuanian-docs`, arba leiskite Gemini jį aktyvuoti automatiškai pagal užklausą.
- **Sujungimas su savo taisyklėmis:** vietoj vieno didelio paketo galite susikurti atskirą mažą įgūdį savo įmonės terminų žodynui ar stiliui (pvz., pagal [`../examples/glossary.template.md`](../examples/glossary.template.md)) ir pokalbyje juos naudoti kartu (*skill stacking*).
- **Kodėl `.zip` archyve nėra Python skriptų?** Web Gemini aplikacija riboja išorinius tinklo skriptus ir kodo vykdymą iš įgūdžių paketų, todėl `lookup_rule.py` ir `sync_vlkk.py` palikti tik Antigravity / Gemini CLI aplinkoms, o Gemini aplikacijai paruoštas švarus `SKILL.md` + `references/*.md` rinkinys.
