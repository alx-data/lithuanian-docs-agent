# Gramatika, skyryba, rašyba ir LLM klaidų prevencija

Konsoliduota iš `Darth-Carrotpie/language-skill-LT` (gramatikos ir rašybos santraukų) bei papildyta dažniausiomis techninio ir LLM generuojamo lietuviško teksto klaidomis.

## 1. Linksnių valdymas ir derinimas

- **Valdymas nuo pagrindinio žodžio:** *padėti kam* (*komandai*), *laukti ko* (*atsakymo*), *domėtis kuo* (*duomenimis*), *ieškoti ko* (*sprendimo*).
- **Vieta, kryptis, šaltinis:** *dirba Vilniuje* (vietininkas), *siunčia į saugyklą* (galininkas), *gauna iš sistemos* (kilmininkas).
- **Derinimas ir santykiniai įvardžiai:** *nauja sutartis → naują sutartį → naujoje sutartyje*. Santykinis įvardis giminę ir skaičių ima iš pagrindinio žodžio, o linksnį – iš savo sakinio dalies: *sutartis, kurią pasirašėme, įsigaliojo*.
- **Neiginio kilmininkas:** tiesioginis neiginys keičia galininką į kilmininką (*gavome laišką → negavome laiško*). Leksikinis naudininkas ar įnagininkas nesikeičia (*nepadėjome komandai*, *nesidomėjome tuo*). Esant įterptai bendračiai, pirmiausia nustatyk, kuris veiksmažodis paneigtas ir kuris valdo daiktavardį.

## 2. Žodžių tvarka ir sakinio fokusas

- Nauja ar pabrėžiama informacija paprastai eina sakinio pabaigoje: *Planą pristatė Rasa* atsako į klausimą *Kas pristatė?*, o *Rasa pristatė planą* – *Ką pristatė?*.
- Dalelytės *tik* vieta keičia prasmę: *Tik Rasa perskaitė* vs. *Rasa perskaitė tik įvadą*.
- *Ne visi sutiko* (dalis pritarė) skiriasi nuo *Niekas nesutiko*.
- Nekartok asmeninio įvardžio (*aš*, *mes*, *jis*, *ji*), kai veikėjas aiškus iš veiksmažodžio galūnės: *Peržiūrėjau dokumentą ir pataisiau nuorodą*.

## 3. Laikai, veikėjai ir sangrąža

- **Veikslas:** *rašau / rašiau* (procesas), *parašiau* (baigtas rezultatas), *perrašiau* (pakartotas ar pakeistas rezultatas).
- **Pusdalyvis** (*-damas, -dama*): tuo pačiu metu vykstantis to paties veikėjo veiksmas (*Tikrindama duomenis sistema rado klaidą* – derinamas pagal giminę ir skaičių).
- **Dalyvis** (*-ęs, -usi*): ankstesnis to paties veikėjo veiksmas (*Patikrinusi duomenis sistema sugeneravo ataskaitą*).
- **Padalyvis** (*-ant, -int, -us*): kitų veikėjų foninis veiksmas su naudininku (*Sistemai patikrinus duomenis, ataskaita išsiunčiama*) arba beasmenė instrukcija (*Pildant formą reikia nurodyti adresą*). Jei veikėjai gali susipainioti – rašyk šalutinį sakinį (*Kai sistema patikrino duomenis...*).
- **Sangrąžinis *savo*:** *Rasa įkėlė savo ataskaitą* (pačios Rasos); *Rasa įkėlė jos ataskaitą* (kitos moters).

## 4. Skyryba ir rašyba

- **Šalutinis sakinys ir įterpinys:** *Kai baigsis diegimas, paleiskite testus.* *Failas, kurį pakeitėme, yra šaknyje.* *Ačiū, Rasa, už pastabą.*
- **Vienarūšiai tariniai:** *Perskaičiau tekstą ir pataisiau klaidas* (be kablelio prieš *ir*, kai tas pats veiksnys). Kablelis prieš *ir* atsiranda tik tada, kai uždaro prieš jį buvusį šalutinį sakinį: *Perskaičiau tekstą, kurį atsiuntei, ir pataisiau klaidas.*
- **Išplėstinės dalyvinės aplinkybės:** pagal VLKK taisykles skyryba dažnai pasirenkama pagal intonacinę pauzę (*Baigusi darbą Rasa išėjo* arba *Baigusi darbą, Rasa išėjo*). Tikslią normą visada pasitikrink oficialiose skyrybos taisyklėse.
- **Dažnos rašybos klaidos:** *vis dėlto* (du žodžiai), *iš tikrųjų*, *iš naujo*, *grįžti*, *siųsti*, *tęsti*, *įgyvendinti*.
- **Didžiosios raidės ir kabutės:** oficialių įstaigų pavadinimuose – tik pirmas žodis ir tikriniai vardai (*Vilniaus universitetas*), simboliniuose pavadinimuose – didžioji raidė ir lietuviškos kabutės (*projektas „Atvira mokykla“*).

## 5. Dažniausios LLM kalkės ir kanceliaritai (vengti → geriau)

| Vengti (kalkė / kanceliaritas) | Geriau |
|---|---|
| *atlikti analizę / patikrinimą / diegimą* | *išanalizuoti / patikrinti / įdiegti* |
| *įtakoti* (rezultatą) | *turėti įtakos, lemti, veikti* |
| *pilnai* (veikia, palaikoma) | *visiškai, visapusiškai* |
| *dėka* (klaidos, vėlavimo) | *dėl* (klaidos, vėlavimo) – *dėka* tinka tik teigiamam rezultatui |
| *duomenys yra apdorojami sistemos* | *sistema apdoroja duomenis* |
| *šiuo metu vykdomas diegimas* | *dabar diegiame* / *diegimas vyksta* |
| *kaip minėta aukščiau* | *kaip minėta anksčiau* / *pirmiau* |
| *sekančiame žingsnyje* | *kitame žingsnyje* / *toliau* |
| *tame tarpe* | *be kita ko*, *įskaitant*, *tarp jų* |
| *peržiūrėti žemiau esančią lentelę* | *žr. toliau pateiktą lentelę* |
