# Skjermbilder av mal 1 og mal 2 08.12.2026

Tatt 08.12.2026 fra main (`8596aa2`, etter #94, #96 og #97) med en lokal kopi av `backend/scripts/skjermbilder.py` fra #91. Kopien er ikke med i PR-en. Alle bildene er i 375 px, først vanlig og så med 200 % tekst.

200 % tekst er laget ved å legge `html { font-size: 200% !important; }` til i stilarket når siden henter det. Da er tekststørrelsen 32 px fra første tegning, slik nettleserens egen tekststørrelse gjør, også i grafen. Skriptet målte 16 px på de vanlige bildene og 32 px på bildene med 200 % tekst.

Appen brukte lagrede API-svar og kunne ikke hente fra FHI:

- Influensa: `mal2-influensa-*`, FHI oppdatert 3.12.2026, siste uke 48.
- RSV og SARS-CoV-2: `testsett-*`, FHI oppdatert 26.11.2026, siste uke 46.

Ingen KI-nøkkel var satt. For hvert bilde sjekket skriptet om siden ruller vannrett, om tekst går utenfor skjermen, om knapper og lenker er under 24 × 24 px, og om de overlapper.

## Det Claude Code så

Skriptet fant ingenting på noen av de 12 bildene. Ingen side ruller vannrett. Men skriptet ser ikke tekst inne i grafen (canvas), og det regner tabellen og valglistene som bokser som kan kuttes. Dette er funnet ved å se på bildene:

**Kuttes**

- 200 % tekst, mal 2, influensa: Etiketten «Høyeste forrige sesong: 28,8 %» er kuttet i venstre kant av grafen, så det står «ste forrige sesong: 28,8 %». Den ligger også oppå tallet «30 %» på y-aksen.
- 200 % tekst, alle sidene: I valget står «Alle aldersgruppe», ikke «Alle aldersgrupper». Det var et funn også før.
- 200 % tekst, mal 1 og mal 2: I tabellen synes bare kolonnen «Uke» uten å rulle sidelengs. Andelen synes ikke. Overskriften over tabellen er også kuttet i boksen. Tabellen ruller i sin egen boks, og hintet «Rull sidelengs i tabellen …» står over den. Det var et funn også før.
- Den røde trekanten for toppuka er halvveis kuttet når toppuka er første eller siste uke i grafen. Det gjelder uke 48 i mal 1 for influensa, uke 46 i mal 1 for SARS-CoV-2 og uke 40 i mal 2 for SARS-CoV-2. I mal 1 for RSV er toppuka også siste uke (uke 46), men det bildet er ikke sett like nøye. Det skjer både vanlig og med 200 % tekst.

**Overlapper eller er vanskelig å lese**

- Mal 2: Etikettene i grafen ligger oppå linjene.
  - RSV, 375 px: «Høyeste forrige sesong: 16,7 %» krysser den stiplede linjen.
  - RSV, 375 px: «Høyeste så langt: 0,3 %» ligger tett inntil «2026/2027» og linjen nederst.
  - SARS-CoV-2: «2026/2027», «Høyeste så langt: 6,7 %» og «Høyeste forrige sesong: 6,6 %» ligger tett sammen over uke 40–46.
  - 200 % tekst, influensa: «Høyeste så langt: 14,8 %» ligger oppå aksetittelen «Andel positive (%)» og tallet «15 %», og «2026/2027» krysser linjen.
- 200 % tekst, mal 2: Ukene under grafen («40 46 52 6 12 18») står tett, men overlapper ikke.

**Ellers**

- 200 % tekst: Fanene «Uke for uke» og «Mot i fjor» står under hverandre. De er ikke kuttet.
- 200 % tekst: Ord deles med bindestrek, for eksempel «Influ-ensa» i «Du ser nå» og «SARS-CoV-» og «2» i overskriften.
- Nøkkeltallene med andelene i parentes får plass, også med 200 % tekst, for eksempel «opp 1,9 prosentpoeng (6,7 % mot 4,8 %)».
- «Prosentpoeng» står i «Hva betyr ordene?».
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
