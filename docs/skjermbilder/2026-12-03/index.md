# Skjermbilder av appen 03.12.2026

Laget 03.12.2026 kl. 23:13 med `backend/scripts/skjermbilder.py` fra [#91](https://github.com/IBE160-2026/G63-zumbo/pull/91), kjørt på greina `story-5-2-del-1` (story 5.2 del 1). Sammenlign med bildene fra 2. desember i #91. Appen brukte lagrede API-svar fra `backend/tests/fixtures/fhi/testsett-*` og kunne ikke hente fra FHI. Ingen KI-nøkkel var satt. Under hvert bilde står det skriptet fant: vannrett rulling, tekst utenfor skjermen, knapper og lenker under 24 × 24 px og knapper og lenker som overlapper. Lenker inne i en setning og innhold i en boks som ruller for seg (tabellen) er unntatt.

- De lagrede svarene var over 23 timer gamle, så hentetidspunktet ble satt til da skriptet kjørte. Tallene er de samme.

## Forsiden, 375 px

![Forsiden, 375 px](forside-375.png)

Skriptet fant ingenting.

## Forsiden, 768 px

![Forsiden, 768 px](forside-768.png)

Skriptet fant ingenting.

## Forsiden, 1280 px

![Forsiden, 1280 px](forside-1280.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px](influensa-375.png)

Skriptet fant ingenting.

Sett i bildet:

- Varselet: begrunnelsen står rett under overskriften, og første setning («Perioden går over 1. mars 2025.») er fet. «Tallene bør derfor tolkes med forsiktighet.» og «Hva betyr dette?» står under.
- Under grafen står «Alle ukene har nok tester.» i stedet for symbolene.
- Hintet «Rull sidelengs i tabellen for å se alle kolonnene →» står over tabellen. «Andel positive» er andre kolonne og synes uten å rulle. «Positive prøver» og slutten av tabellteksten er fortsatt skjult til man ruller.
- Ukene under grafen er fortsatt skrevet på skrå, som i #91.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 768 px

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 768 px](influensa-768.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 1280 px

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 1280 px](influensa-1280.png)

Skriptet fant ingenting.

## RSV, 2026/2027, alle aldersgrupper, 375 px

![RSV, 2026/2027, alle aldersgrupper, 375 px](rsv-375.png)

Skriptet fant ingenting.

Sett i bildet:

- Ingen varsel. «Alle ukene har nok tester.» under grafen. Hintet over tabellen vises, og «Andel positive» synes uten å rulle.

## RSV, 2026/2027, alle aldersgrupper, 768 px

![RSV, 2026/2027, alle aldersgrupper, 768 px](rsv-768.png)

Skriptet fant ingenting.

## RSV, 2026/2027, alle aldersgrupper, 1280 px

![RSV, 2026/2027, alle aldersgrupper, 1280 px](rsv-1280.png)

Skriptet fant ingenting.

## SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px

![SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px](sars-cov-2-375.png)

Skriptet fant ingenting.

## SARS-CoV-2, 2026/2027, alle aldersgrupper, 768 px

![SARS-CoV-2, 2026/2027, alle aldersgrupper, 768 px](sars-cov-2-768.png)

Skriptet fant ingenting.

## SARS-CoV-2, 2026/2027, alle aldersgrupper, 1280 px

![SARS-CoV-2, 2026/2027, alle aldersgrupper, 1280 px](sars-cov-2-1280.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, tastaturfokus på sesongvalget

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, tastaturfokus på sesongvalget](fokus-sesong-375.png)

Skriptet fant ingenting.

## Forsiden, 375 px, 200 % tekst

![Forsiden, 375 px, 200 % tekst](tekst-200-forside-375.png)

Skriptet fant ingenting.

Sett i bildet:

- Siden ruller ikke lenger vannrett (i #91 var den 480 px bred). Kortene er like brede som teksten.
- Ord deles med bindestrek på riktig sted: «luftveisvi-rus», «Folkehelseinstitut-tet», «Koronavi-rus».

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, 200 % tekst

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, 200 % tekst](tekst-200-influensa-375.png)

Skriptet fant ingenting.

Sett i bildet:

- Ord deles med bindestrek på riktig sted, for eksempel «datagrunn-lag» i varselet og «Statusrappor-ter om luft-veisinfeksjoner» i «Les mer hos FHI».
- Nytt funn: i tabellen synes bare «Uke» og starten av overskriften «Andel po…». Tallene for andelen står høyrejustert i en bred kolonne og synes ikke uten å rulle. Funn 4b B hjelper altså ikke ved 200 % tekst.
- Valget «Alle aldersgrupper» ser fortsatt ut til å være kuttet, som i #91.
- Teksten i grafen (akser og uker) blir fortsatt ikke større (funn 4a C er ikke valgt).
