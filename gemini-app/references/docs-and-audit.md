# Dalykiniai dokumentai, aprašymai ir kalbos auditas

Skirta oficialiems laiškams, raštams, protokolams, duomenų katalogo / metaduomenų aprašymams ir įrodymais grįstam tekstų redagavimui.

## 1. Dalykiniai dokumentai ir raštai

- Iš užduoties nustatyk siuntėją, gavėją, prašomą veiksmą ir terminą. Laikykis organizacijos šablono ir tikslių juridinių pavadinimų.
- Nežinomam gavėjui tinka neutralus *Laba diena* (be spėliojimo dėl pareigų ar giminės). Žinomam gavėjui kreipinį linksniuok šauksmininku: *Gerbiama direktore,* / *Gerbiamas Tomai,*. Po kablelio laiško tekstą tęsk mažąja raide, jei kitas žodis nereikalauja didžiosios.
- Pradėk nuo esminio veiksmo, ne nuo užuolankų. Vietoj *Norėtume Jus informuoti apie tai, kad susitikimas yra perkeliamas* rašyk *Susitikimą perkeliame į penktadienį* (kai siuntėjas atsakingas už sprendimą).
- Išsaugok tikslų modalumą: *galite pateikti* (galimybė), *prašome pateikti* (prašymas), *privalote pateikti* (pareiga).
- Protokoluose aiškiai skirk pasiūlymą (*pasiūlė atidėti*) nuo sprendimo (*nutarė atidėti*).

## 2. Duomenų katalogo ir metaduomenų aprašymai

Katalogo ir metaduomenų aprašymuose išskleisk angliškus daiktavardžių samplaikus į aiškią lietuvišką frazę (pvz., *Application review deadline* → *paraiškos vertinimo terminas* arba *paskutinė paraiškos pateikimo diena* pagal procesą).

Aprašant lentelę, duomenų rinkinį ar modelį kataloge:
1. **Paskirtis (1 sakinys):** ką objektas aprašo (be perteklinių įžangų *„Ši lentelė skirta...“*).
2. **Granuliškumas:** ką reiškia vienas įrašas / eilutė (pvz., *vienas įrašas atitinka vieną kliento sąskaitą per dieną*).
3. **Šaltinis ir atnaujinimo dažnis:** iš kur gaunami duomenys ir kaip dažnai atnaujinami.
4. **Apribojimai ir išimtys:** trūkstami laukai, istorinė riba, filtravimo sąlygos.
5. **Savininkas / atsakingas padalinys (pasirenkama):** kas atsako už duomenų kokybę ir prieigą.
6. **Pagrindiniai raktai, ryšiai ir jautrumo lygis (pasirenkama):** pirminis raktas, pagrindinės sąsajos ir ar yra asmens / konfidencialių duomenų.

## 3. UI pranešimai ir skaitiniai kintamieji (`{count}`)

Jei tekste yra skaitinių kintamųjų (`{count}`), tikrink tiek CLDR daugiskaitos kategoriją, tiek sakinio linksnį:
- CLDR taisyklės: `one` – baigiasi `1`, išskyrus `11` (`1`, `21`, `31`); `few` – baigiasi `2–9`, išskyrus `12–19` (`2–9`, `22–29`); `many` – trupmenos (pvz., `0,5`, `1,5`); `other` – `0`, `10–20`, `30`, `100`;
- vardininkas: *1 naujas pranešimas*, *2 nauji pranešimai*, *11 naujų pranešimų*;
- galininkas po veiksmažodžio: *Gavote 1 naują pranešimą*, *Gavote 2 naujus pranešimus*, *Gavote 11 naujų pranešimų*;
- trupmenos (CLDR `many` kategorija): *1,5 litro*.

Visada išlaikyk kintamųjų žymes (pvz., `{count}`) ir žymėjimo sintaksę nepakeistas.

## 4. Įrodymais grįstas kalbos auditas ir redagavimas

Dirbk pagal prašomą redagavimo gylį: tikslinant ar taisant tekstą, išsaugok autoriaus faktinius įsipareigojimus, citatas ir sąmoningą stilių.

### Tikrinimo tvarka
1. **Prasmė ir faktai:** ar aiškūs veikėjai, atitikmenys (*referents*), neigimas, terminai ir skaičiai.
2. **Gramatika:** valdymas nuo pagrindinio žodžio, derinimas, dalyvinių konstrukcijų veikėjai, įterpiniai ir sakinio ribos.
3. **Rašyba ir terminija:** diakritikai, didžiosios raidės, kabutės, terminų nuoseklumas.
4. **Įrodymai:** ginčytiną punktą patikrink oficialiame šaltinyje (VLKK taisyklėse, BLKŽ, Terminų banke). Jei šaltinis nepasiekiamas – aiškiai nurodyk, kas lieka nepatikrinta, ir **neišgalvok taisyklės numerio**.

### Klaidų klasifikacija
- **Klaida:** pažeidžia normą arba iškreipia prasmę (*laukia atsakymą* → *laukia atsakymo*).
- **Nuo reikšmės priklausantis pasirinkimas:** abu variantai galimi, bet reiškia skirtingus dalykus; nekeisk be konteksto ar klausimo autoriui.
- **Pasirenkamas variantas:** oficiali taisyklė leidžia abu (pvz., išplėstinės dalyvinės aplinkybės skyryba pagal intonacinę pauzę).
- **Auditorijos / stiliaus nuostata:** gramatiškai taisyklinga, bet netinka pasirinktam registrui.

### Audito išvesties formatas
Radinius suskirstyk pagal svarbą: pirmiausia **Kritinės klaidos**, po to **Stiliaus siūlymai**. Jei tekstas neturi kritinių klaidų – trumpai tai patvirtink, neieškodamas dirbtinių priekabių.

Kiekvienam svarbiam radiniui pateik lentelę arba struktūruotą sąrašą:
`Originali frazė | Siūlomas taisymas | Klasifikacija | Priežastis | Šaltinis / taisyklės punktas`

Jei prašoma tiesiog švaraus perrašymo – grąžink pataisytą tekstą išlaikydamas originalią struktūrą ir antraštes.
