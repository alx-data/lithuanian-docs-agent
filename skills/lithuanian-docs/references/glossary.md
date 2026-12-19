# Terminologija, skoliniai ir žodynas

## Terminų parinkimo taisyklės

1. **Projekto kontekstas pirmiau:** jei projektas ar organizacija turi savo patvirtintą žodyną ar stiliaus gidą – laikykis jo. Techninių identifikatorių, CLI komandų, įrankių ir kodo objektų (`Python`, `SQL`, `schema.yml`) dirbtinai neversk.
2. **Sąvoka ir sritis:** rinkdamas lietuvišką terminą oficialiam ar verslo tekstui, tikrink ne tik žodį, bet ir sąvokos apibrėžtį bei sritį.
3. **VLKK Terminų banko statusai:** *aprobuotas* (oficialiai patvirtintas), *teiktinas* (rekomenduojamas), *neteiktinas* (vengtinas, ieškoti nurodyto pakaitalo).
4. **Tarptautiniai žodžiai ir „netikri draugai“:** įsitvirtinęs tarptautinis žodis (pvz., *biudžetas*) yra taisyklingas bendrinės kalbos žodis; tačiau saugokis reikšmės poslinkių tarp kalbų (pvz., vok. *Konkurs* teisėje reiškia *bankrotą*, o ne *konkursą*).

## Bendrieji IT, architektūros ir dokumentacijos terminai

| EN / Sąvoka | LT atitikmuo / politika | Statusas ir šaltinis | Pastaba |
|---|---|---|---|
| User | *naudotojas* (sistemose) / *vartotojas* (tik teisiniame ar prekių kontekste) | VLKK rekomendacija IT srityje | Techninėje dokumentacijoje nuosekliai vartoti *naudotojas* |
| Data controller | *duomenų valdytojas* | Oficialus ES/BDAR terminas (EDPB / IATE) | Sprendžia dėl asmens duomenų tvarkymo tikslų ir priemonių |
| Data processor | *duomenų tvarkytojas* | Oficialus ES/BDAR terminas (EDPB / IATE) | Tvarko duomenis valdytojo vardu; nepainioti su valdytoju |
| Data governance | *duomenų valdysena* | Techninė ir valdysenos praktika | Oficialioje ir architektūros dokumentacijoje |
| Data management | *duomenų valdymas* | Techninė praktika | Skirti nuo *duomenų valdysenos* (*governance*) |
| Data lineage | *duomenų kilmė* / *kilmės grandinė* | Techninė ir katalogo dokumentacija | Pirmą kartą galima patikslinti (*lineage*) |
| Data product | *duomenų produktas* | Katalogo ir verslo dokumentacija | Vartoti linksniuojamą lietuvišką terminą |
| Data steward | *duomenų prižiūrėtojas* / *stiuardas* | Organizacijos praktika | Laikytis projekto žodyno; nepainioti su BDAR *duomenų tvarkytoju* |
| Staging / Production environment | *parengiamoji* (arba *tarpinė*) *aplinka* / *gamybinė aplinka* | Techninė praktika (VLKK Terminų banke *aprobuoto* nėra) | *Staging* skirti nuo bendrosios *testavimo* aplinkos; ETL *staging area* → *tarpinė / parengimo sritis* |
| Authentication / Authorization | *tapatybės nustatymas* / *įgaliojimų tikrinimas* | IT saugumo terminologija | Vietoj *autentifikavimas* / *autorizavimas* rišliame tekste |
| Cache | *podėlis* | IT terminologija | Tinkamas tiek techninei, tiek bendrajai dokumentacijai |
| Latency | *delsa* | IT terminologija | Tinklo ar užklausų atsako delsai apibūdinti |
| Deprecated | *pasenęs* / *nebenaudojamas* | Techninė dokumentacija | Prie API ar konfigūracijos laukų |
| Stakeholder | *suinteresuotoji šalis* | Oficiali / verslo praktika | Vartoti vietoj anglicizmo *steikholderis* |
| Breaking change | *suderinamumą laužantis pakeitimas* | Techninė dokumentacija | Pirmą kartą galima patikslinti (*breaking change*) |
| Pull request / Commit / Branch | palikti *pull request*, *commit*, *branch* (arba *šaka*) | Techninė dokumentacija | Procesų terminus rašyti kursyvu, o tikslius CLI/failų identifikatorius – įterptinio kodo stiliumi |
| Runbook / Rollback | *pakeitimų / palaikymo instrukcija* (*runbook*), *grąžinimas į ankstesnę versiją / būseną* (arba *pakeitimų atšaukimas*, *rollback*) | Techninė dokumentacija | Pirmą kartą galima nurodyti abu, vėliau – nuosekliai |
| Logs | *veiklos žurnalas* / *žurnalo įrašai* | Techninė dokumentacija | Vengti anglicizmo *logai*; pirmą kartą galima patikslinti (*logs*) |
| Health check | *veikimo patikra* / *būsenos patikra* | Techninė dokumentacija | Vengti pažodinės kalkės *sveikatos patikra* |
| Release / Deployment | *leidimas* (*release*), *diegimas* (*deployment*) | Techninė dokumentacija | Pagal kontekstą: versijos išleidimas arba diegimas į aplinką |
