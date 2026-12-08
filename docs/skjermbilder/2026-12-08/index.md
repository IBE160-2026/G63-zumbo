# Skjermbilder av mal 1 og mal 2 08.12.2026

Tatt 08.12.2026 fra denne branchen (main etter #94–#97 og #95, med rettingene i grafene under) med en lokal kopi av `backend/scripts/skjermbilder.py` fra #91. Kopien er ikke med i PR-en. Alle bildene er i 375 px, først vanlig og så med 200 % tekst.

200 % tekst er laget ved å legge `html { font-size: 200% !important; }` til i stilarket når siden henter det. Da er tekststørrelsen 32 px fra første tegning, slik nettleserens egen tekststørrelse gjør, også i grafen. Skriptet målte 16 px på de vanlige bildene og 32 px på bildene med 200 % tekst.

Appen brukte lagrede API-svar og kunne ikke hente fra FHI:

- Influensa: `mal2-influensa-*`, FHI oppdatert 3.12.2026, siste uke 48.
- RSV og SARS-CoV-2: `testsett-*`, FHI oppdatert 26.11.2026, siste uke 46.

Ingen KI-nøkkel var satt. For hvert bilde sjekket skriptet om siden ruller vannrett, om tekst går utenfor skjermen, om knapper og lenker er under 24 × 24 px, og om de overlapper.

## Etter rettingene (Irenes beslutning 8.12.2026)

Bildene er tatt på nytt etter tre rettinger i grafene i `app.js`:

- Etikettene får mindre skrift når de ellers er bredere enn grafen (`passendeSkrift`, minst 9 px). «Høyeste forrige sesong: 28,8 %» får nå plass med 200 % tekst og kuttes ikke lenger.
- Trekanten for toppuka er mindre (radius + 1 i stedet for + 3). Punktene klippes ikke i kanten av grafen (`clip: false`), og grafen har 8 px luft til høyre. Trekanten synes nå hel i uke 48 (mal 1, influensa), i uke 46 (mal 1, SARS-CoV-2) og i uke 40 (mal 2, SARS-CoV-2).
- Etikettene i mal 2 velger plassen som treffer linjene minst og ligger nærmest punktet, også flyttet sidelengs. Grafen i mal 2 har mer luft over toppen (25 %), så «Høyeste …» får plass over trekanten.

## Det Claude Code så

Skriptet fant ingenting på noen av de 12 bildene. Ingen side ruller vannrett, og skriptet målte 16 px tekst på de vanlige bildene og 32 px på bildene med 200 % tekst. Skriptet ser ikke tekst inne i grafen (canvas), så grafene er sett gjennom bilde for bilde:

- 375 px: Etikettene står ved punktet sitt. For RSV og SARS-CoV-2 ligger ingen etikett oppå linjene. For influensa berører «Høyeste så langt: 14,8 %» og «2026/2027» den stiplede linjen litt.
- 200 % tekst: Grafen er bare rundt 200 px bred, og sesongnavnene er store. Det finnes ikke alltid en plass uten linjer. For influensa står «2026/2027» og «2025/2026» midt i grafen og berører den stiplede linjen. For SARS-CoV-2 berører «2025/2026» linjen. Ingen etiketter ligger oppå hverandre, og ingen kuttes.
- Kjent fra før, og godtatt av Irene i denne versjonen: med 200 % tekst står det «Alle aldersgruppe» i valget, og tabellen må rulles sidelengs for å se andelen.
- Fanene står under hverandre med 200 % tekst, og ord deles med bindestrek. Ingenting er kuttet.
- Nøkkeltallene med andelene i parentes får plass, også med 200 % tekst.
- KI-forklaringen viser «KI-forklaringen krever en KI-nøkkel …», fordi ingen nøkkel var satt.

## Mal 1, Influensa, 2026/2027, alle aldersgrupper, 375 px

![Mal 1, Influensa, 2026/2027, alle aldersgrupper, 375 px](mal1-influensa-375.png)

Skriptet fant ingenting.

## Mal 2, Influensa, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px

![Mal 2, Influensa, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px](mal2-influensa-375.png)

Skriptet fant ingenting.

## Mal 1, RSV, 2026/2027, alle aldersgrupper, 375 px

![Mal 1, RSV, 2026/2027, alle aldersgrupper, 375 px](mal1-rsv-375.png)

Skriptet fant ingenting.

## Mal 2, RSV, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px

![Mal 2, RSV, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px](mal2-rsv-375.png)

Skriptet fant ingenting.

## Mal 1, SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px

![Mal 1, SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px](mal1-sars-cov-2-375.png)

Skriptet fant ingenting.

## Mal 2, SARS-CoV-2, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px

![Mal 2, SARS-CoV-2, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px](mal2-sars-cov-2-375.png)

Skriptet fant ingenting.

## Mal 1, Influensa, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst

![Mal 1, Influensa, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-mal1-influensa-375.png)

Skriptet fant ingenting.

## Mal 2, Influensa, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px, 200 % tekst

![Mal 2, Influensa, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-mal2-influensa-375.png)

Skriptet fant ingenting.

## Mal 1, RSV, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst

![Mal 1, RSV, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-mal1-rsv-375.png)

Skriptet fant ingenting.

## Mal 2, RSV, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px, 200 % tekst

![Mal 2, RSV, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-mal2-rsv-375.png)

Skriptet fant ingenting.

## Mal 1, SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst

![Mal 1, SARS-CoV-2, 2026/2027, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-mal1-sars-cov-2-375.png)

Skriptet fant ingenting.

## Mal 2, SARS-CoV-2, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px, 200 % tekst

![Mal 2, SARS-CoV-2, 2026/2027 mot 2025/2026, alle aldersgrupper, 375 px, 200 % tekst](tekst-200-mal2-sars-cov-2-375.png)

Skriptet fant ingenting.
