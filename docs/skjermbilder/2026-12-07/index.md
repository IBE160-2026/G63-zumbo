# Skjermbilder av appen 07.12.2026

Laget 07.12.2026 med en lokal kopi av `backend/scripts/skjermbilder.py` fra #91, som ikke er med i PR-en. Kopien er endret: bare 375 px, to nye bilder (endret valg og «Vis alle ukene»), og 200 % tekst settes før siden lastes, slik nettleserens egen tekststørrelse gjør. Før ble 200 % satt etter at grafen var tegnet, så teksten i grafen ble ikke større. Appen brukte lagrede API-svar fra `backend/tests/fixtures/fhi/testsett-*` og kunne ikke hente fra FHI. Ingen KI-nøkkel var satt. Under hvert bilde står det skriptet fant: vannrett rulling, tekst utenfor skjermen, knapper og lenker under 24 × 24 px og knapper og lenker som overlapper. Lenker inne i en setning og innhold i en boks som ruller for seg (tabellen) er unntatt.

- De lagrede svarene var over 23 timer gamle, så hentetidspunktet ble satt til da skriptet kjørte. Tallene er de samme.

## Det Claude Code så

Gjelder story 5.3 (telefon). Bildene er sett gjennom 7. desember 2026.

- Fanen «Uke for uke», spørsmålet, «Du ser nå» og nøkkeltallene får plass i 375 px, også med 200 % tekst.
- Toppuka er en rød trekant med etiketten «Høyeste: 34,6 %» over punktet. Y-aksen har litt luft over toppen, så etiketten ikke ligger oppå linjen.
- På smal skjerm står bare ukenummeret under grafen («40», «46», «52»), fordi aksen heter «Uke». Med 200 % tekst overlappet «uke 40uke 51» før dette ble endret.
- Tabellen viser de siste 8 av 33 ukene og knappen «Vis alle ukene». På bildet etter «Vis alle ukene» er uke 49 markert fordi musepekeren sto over raden etter klikket.
- Teksten ved knappen vises når aldersgruppen er endret til 80+ år uten «Vis tallene», og «Du ser nå» viser fortsatt «alle aldersgrupper».
- Adressen under «Åpne siden på telefonen» brytes etter `/` og `=`, så siden ikke ruller vannrett med 200 % tekst. Før dette fant skriptet vannrett rulling (407 px).
- RSV 2026/2027: uke 45 og 46 vises begge som 0,3 %, men toppuka er uke 46, fordi den uavrundede andelen er høyest.
- Fortsatt som før: «Alle aldersgrupper» er kuttet i valget med 200 % tekst, og rullehintet står over tabellen i 375 px.

## Forsiden, 375 px

![Forsiden, 375 px](forside-375.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px](influensa-375.png)

Skriptet fant ingenting.

## RSV, 2026/2027, alle aldersgrupper, 375 px

![RSV, 2026/2027, alle aldersgrupper, 375 px](rsv-375.png)

Skriptet fant ingenting.

## SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px

![SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px](sars-cov-2-375.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, tastaturfokus på sesongvalget

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, tastaturfokus på sesongvalget](fokus-sesong-375.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, aldersgruppen endret uten «Vis tallene»

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, aldersgruppen endret uten «Vis tallene»](valg-endret-375.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, etter «Vis alle ukene»

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, etter «Vis alle ukene»](alle-uker-375.png)

Skriptet fant ingenting.

## Forsiden, 375 px, 200 % tekst

![Forsiden, 375 px, 200 % tekst](tekst-200-forside-375.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, 200 % tekst

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, 200 % tekst](tekst-200-influensa-375.png)

Skriptet fant ingenting.

## RSV, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst

![RSV, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-rsv-375.png)

Skriptet fant ingenting.

## SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst

![SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-sars-cov-2-375.png)

Skriptet fant ingenting.
