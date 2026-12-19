# Gramatika, skyryba, rašyba ir LLM klaidų prevencija

Praktinės lietuvių kalbos taisyklės ir dažniausių dirbtinio intelekto generuojamo teksto klaidų prevencija.

## 1. Linksnių valdymas ir derinimas

- **Valdymas nuo pagrindinio žodžio:** *padėti kam* (*komandai*), *laukti ko* (*atsakymo*), *domėtis kuo* (*duomenimis*), *ieškoti ko* (*sprendimo*).
- **Vieta, kryptis, šaltinis:** *dirba Vilniuje* (vietininkas), *siunčia į saugyklą* (galininkas), *gauna iš sistemos* (kilmininkas).
- **Derinimas ir santykiniai įvardžiai:** *nauja sutartis → naują sutartį → naujoje sutartyje*. Santykinis įvardis giminę ir skaičių ima iš pagrindinio žodžio, o linksnį – iš savo sakinio dalies: *sutartis, kurią pasirašėme, įsigaliojo*.
- **Neiginio kilmininkas:** tiesioginis neiginys keičia galininką į kilmininką (*gavome laišką → negavome laiško*). Leksikinis naudininkas ar įnagininkas nesikeičia (*nepadėjome komandai*, *nesidomėjome tuo*). Esant įterptai bendračiai, pirmiausia nustatyk, kuris veiksmažodis paneigtas ir kuris valdo daiktavardį.

## 2. Žodžių tvarka, fokusas ir registras

- Nauja ar pabrėžiama informacija paprastai eina sakinio pabaigoje: *Planą pristatė Rasa* atsako į klausimą *Kas pristatė?*, o *Rasa pristatė planą* – *Ką pristatė?*.
- Dalelytės *tik* vieta keičia prasmę: *Tik Rasa perskaitė*, palyginti su *Rasa perskaitė tik įvadą*.
- *Ne visi sutiko* (dalis pritarė) skiriasi nuo *Niekas nesutiko*.
- Nekartok asmeninio įvardžio (*aš*, *mes*, *jis*, *ji*), kai veikėjas aiškus iš veiksmažodžio galūnės: *Peržiūrėjau dokumentą ir pataisiau nuorodą*.
- **Kreipinio *Jūs* didžioji raidė ir registro nuoseklumas:** *Jūs* (ir *Jūsų*, *Jums*) didžiąja raide rašyk tik oficialiai kreipiantis į vieną konkretų asmenį laiške ar rašte; techninėje dokumentacijoje ir kreipiantis į grupę (daugiskaita) rašyk *jūs* mažąja raide. Visame dokumente išlaikyk vieną kreipimosi stilių (nepainiok *tu* ir *jūs*).

## 3. Laikai, veikėjai ir sangrąža

- **Veikslas:** *rašau / rašiau* (procesas), *parašiau* (baigtas rezultatas), *perrašiau* (pakartotas ar pakeistas rezultatas).
- **Pusdalyvis** (*-damas, -dama*): tuo pačiu metu vykstantis to paties veikėjo veiksmas (*Tikrindama duomenis sistema rado klaidą* – derinamas pagal giminę ir skaičių).
- **Dalyvis** (*-ęs, -usi*): ankstesnis to paties veikėjo veiksmas (*Patikrinusi duomenis sistema sugeneravo ataskaitą*).
- **Padalyvis** (*-ant, -int, -us*): kitų veikėjų foninis veiksmas su naudininku (*Sistemai patikrinus duomenis, ataskaita išsiunčiama*) arba beasmenė instrukcija (*Pildant formą reikia nurodyti adresą*). Jei veikėjai gali susipainioti – rašyk šalutinį sakinį (*Kai sistema patikrino duomenis...*).
- **Sangrąžinis *savo*:** *Rasa įkėlė savo ataskaitą* (pačios Rasos); *Rasa įkėlė jos ataskaitą* (kitos moters).

## 4. Skyryba, rašyba, skaičiai ir datos

- **Šalutinis sakinys ir įterpinys:** *Kai baigsis diegimas, paleiskite testus.* *Failas, kurį pakeitėme, yra šaknyje.* *Ačiū, Rasa, už pastabą.*
- **Vienarūšiai tariniai:** *Perskaičiau tekstą ir pataisiau klaidas* (be kablelio prieš *ir*, kai tas pats veiksnys). Kablelis prieš *ir* atsiranda tik tada, kai uždaro prieš jį buvusį šalutinį sakinį: *Perskaičiau tekstą, kurį atsiuntei, ir pataisiau klaidas.*
- **Išplėstinės dalyvinės aplinkybės:** pagal VLKK taisykles skyryba dažnai pasirenkama pagal intonacinę pauzę (*Baigusi darbą Rasa išėjo* arba *Baigusi darbą, Rasa išėjo*). Tikslią normą visada pasitikrink oficialiose skyrybos taisyklėse.
- **Ilgasis (`—`) ir vidutinis (`–`) brūkšniai:** nenaudok angliško ilgojo brūkšnio `—` be tarpų. Lietuviškame tekste sakinio dalims skirti naudok tik vidutinį brūkšnį ` – ` su tarpais.
- **Antraštės (*Sentence case*):** antraštėse didžiąja raide rašyk tik pirmą žodį ir tikrinius vardus (*Duomenų valdysenos architektūra*, ne *Duomenų Valdysenos Architektūra*).
- **Dažnos rašybos klaidos:** *vis dėlto* (du žodžiai), *iš tikrųjų*, *iš naujo*, *grįžti*, *siųsti*, *tęsti*, *įgyvendinti*.
- **Didžiosios raidės ir kabutės:** oficialių įstaigų pavadinimuose – tik pirmas žodis ir tikriniai vardai (*Vilniaus universitetas*), simboliniuose pavadinimuose – didžioji raidė ir lietuviškos kabutės (*projektas „Atvira mokykla“*).
- **Skaičiai, procentai, vienetai ir intervalai:**
  - dešimtainę dalį skirk kableliu (`1,5`, `0,5 %`, `10,18 €`, ne `1.5`);
  - tarpą dėk prieš `%`, `‰`, `°C`, `€` ir matavimo vienetus (`50 %`, `10 ms`, `−5 °C`), bet kampo laipsnius rašyk be tarpo (`90°`);
  - didelius skaičius (išskyrus metus ir identifikatorius) skirk tarpu (`10 000`, `2 458 €`, ne `10,000`); rišliame tekste keturženklius skaičius leidžiama rašyti ir be tarpo (`2458`), o lentelėse laikykis nuoseklumo;
  - skaičių ir vieno žodžio intervalus rašyk su brūkšniu be tarpų (`1–2`, `15–20 %`, `§ 33–38`, *sausio–kovo*, *Vilnius–Kaunas*), o kelių žodžių intervalus – su tarpais (*2025 m. sausio 1 d. – 2026 m. gruodžio 31 d.*).
- **Datos, laikas ir santrumpos:**
  - lentelėse, metaduomenyse ir techninėse ataskaitose tinka ISO data `2026-12-18`, o rišliame tekste ir oficialiuose raštuose – `2026 m. gruodžio 18 d.`;
  - laiką dokumente rašyk nuosekliai vienu formatu (`14.30 val.` arba `14:30`);
  - grafinės žodžių santrumpos rašomos su tašku (VLKK 10.2.3 p.): `pvz.,`, `t. y.` (su tarpu po pirmo taško), `kt.`, `tūkst.`, `mln.`, `mlrd.` (*5 mln.*, *3,5 mlrd.*, *250 tūkst.*), skirtingai nei tarptautiniai matavimo vienetų simboliai be taško (`kg`, `ms`, `GB`).

## 5. Dažniausios LLM kalkės ir kanceliaritai (vengti → geriau)

| Vengti (kalkė / kanceliaritas) | Geriau |
|---|---|
| *atlikti analizę / patikrinimą / diegimą* | *išanalizuoti / patikrinti / įdiegti* |
| *įtakoti* (rezultatą) | *turėti įtakos, lemti, veikti* |
| *pilnai* (veikia, palaikoma) | *visiškai, visapusiškai* |
| *dėka* (apie įrankius, sprendimus ar klaidas: *naujos architektūros dėka*) | *dėl* arba tiesus veiksmažodis (*dėl naujos architektūros*, *nauja architektūra sumažino...*) – *dėka* tinka tik apie asmenį teigiamame kontekste (*kolegų dėka*) |
| *duomenys yra apdorojami sistemos* | *sistema apdoroja duomenis* |
| *šiuo metu vykdomas diegimas* | *dabar diegiame* / *diegimas vyksta* |
| *kaip minėta aukščiau* | *kaip minėta anksčiau* / *pirmiau* |
| *sekančiame žingsnyje* | *kitame žingsnyje* / *toliau* |
| *tame tarpe* | *be kita ko*, *įskaitant*, *tarp jų* |
| *peržiūrėti žemiau esančią lentelę* | *žr. toliau pateiktą lentelę* |
| *tikslu* (*tikslu patikrinti*) | *siekiant patikrinti*, *kad patikrintume* |
| *kaip taisyklė* | *paprastai*, *dažniausiai* |
| *paskutinė versija* (turint omenyje naujausią) | *naujausia versija*, *dabartinė versija* |
| *raktinis veiksnys / žodis* | *esminis veiksnys*, *pagrindinis / reikšminis žodis* |
| *svarbu pažymėti, kad...* / *verta paminėti, kad...* | praleisti tuščią įžangą ir eiti tiesiai prie fakto |
| *iššūkis* (vietoje *problemos* ar *kliūties*) | *problema*, *kliūtis*, *uždavinys* |
| *per paskutinius metus* | *pastaraisiais metais* |
| *šis sprendimas leidžia naudotojui...* | *naudotojas gali...* (arba tiesus veiksmažodis) |
