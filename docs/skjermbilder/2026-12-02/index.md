# Skjermbilder av appen 02.12.2026

Laget 02.12.2026 kl. 00:40 med `backend/scripts/skjermbilder.py` fra main. Appen brukte lagrede API-svar fra `backend/tests/fixtures/fhi/testsett-*` og kunne ikke hente fra FHI. Ingen KI-nøkkel var satt. Under hvert bilde står det skriptet fant: vannrett rulling, tekst utenfor skjermen, knapper og lenker under 24 × 24 px og knapper og lenker som overlapper. Lenker inne i en setning og innhold i en boks som ruller for seg (tabellen) er unntatt.


## Forsiden, 375 px

![Forsiden, 375 px](forside-375.png)

Skriptet fant ingenting.

Sett i bildet:

- Influensa-kortet sier «Tallene kan ikke vises akkurat nå». Det er ikke en feil i oppsettet på mobil: influensa 2026/2027 finnes ikke blant de lagrede svarene, og appen fikk ikke hente fra FHI.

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

- Tabellen er bredere enn skjermen, og kolonnen «Andel positive» og slutten av teksten over tabellen er skjult til man ruller sidelengs i tabellen. Tabellen ruller i sin egen boks, slik den er laget, men ingenting viser at det finnes mer til høyre.
- Ukene under grafen er skrevet på skrå, og bare hver tredje uke har etikett.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 768 px

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 768 px](influensa-768.png)

Skriptet fant ingenting.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 1280 px

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 1280 px](influensa-1280.png)

Skriptet fant ingenting.

## RSV, 2026/2027, alle aldersgrupper, 375 px

![RSV, 2026/2027, alle aldersgrupper, 375 px](rsv-375.png)

Skriptet fant ingenting.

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

Sett i bildet:

- Fokusrammen rundt sesongvalget er tydelig.
- Aksetittelen til venstre i grafen er kuttet: det står «ndel positive (%)» i stedet for «Andel positive (%)». På bildet av hele siden (influensa, 375 px) er den hel, så det kan skyldes at grafen ikke var ferdig tegnet.

## Forsiden, 375 px, 200 % tekst

![Forsiden, 375 px, 200 % tekst](tekst-200-forside-375.png)

Skriptet fant:

- Siden ruller vannrett: den er 480 px bred i et vindu på 375 px.
- Tekst går utenfor skjermen: h2 «Influensa».
- Tekst går utenfor skjermen: p «Tallene kan ikke vises akkurat nå. Prøv igjen sene».
- Tekst går utenfor skjermen: p «Se tallene uke for uke →».
- Tekst går utenfor skjermen: h2 «RSV».
- Tekst går utenfor skjermen: p «0,3 %».
- Tekst går utenfor skjermen: p «Andel positive tester i uke 46».
- Tekst går utenfor skjermen: h2 «Koronavirus (SARS-CoV-2)».
- Tekst går utenfor skjermen: p «6,7 %».

Sett i bildet:

- Ord deles midt i: «luftveisvir-us» i overskriften og «Folkehelseinstitutte-t» i teksten.
- Tekstspalten er smalere enn kortene, så teksten over og under kortene bruker bare en del av bredden.

## Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, 200 % tekst

![Influensa, 2024/2025, alle aldersgrupper (med varsel), 375 px, 200 % tekst](tekst-200-influensa-375.png)

Skriptet fant ingenting.

Sett i bildet:

- Ord deles midt i, blant annet «datagrunnl-ag» i varselet, «sammenlig-nes» og «luftveisinfeksjo-ner» i «Les mer hos FHI».
- Valget «Alle aldersgrupper» er kuttet til «Alle aldersgrupp».
- Teksten i grafen (akser og uker) blir ikke større, og er svært liten ved siden av resten av teksten.
- Bare kolonnene «Uke» og «Tester» synes i tabellen uten å rulle.
