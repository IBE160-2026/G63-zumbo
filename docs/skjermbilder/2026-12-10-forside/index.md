# Skjermbilder av forsiden 10.12.2026

Tatt 10.12.2026 fra branchen `story-8-mal3` (#102) etter rettingen i `style.css`, med en lokal kopi av `backend/scripts/skjermbilder.py` fra #91. Kopien er ikke med i PR-en. Bildene er i 1280 px (desktop), i 375 px og i 375 px med 200 % tekst, satt i stilarket før siden tegnes. Skriptet målte 16 og 32 px. Appen brukte lagrede API-svar og kunne ikke hente fra FHI.

## Hva som var feil, og hva som er rettet

Seksjonen «Hvorfor ikke bare spørre en chatbot?» sto allerede etter viruskortene i malen. Hvert kort hadde likevel `height: 100%` av listepunktet sitt, og lenkene «Sammenlign med forrige sesong» og «Se aldersgruppene» kom i tillegg. Da rant lenkene ut av listepunktet og la seg oppå seksjonen. På smal skjerm la de seg også oppå neste kort. Før rettingen målte skriptet dette:

| Bilde | Bunnen av lenkene | Toppen av seksjonen |
|---|---|---|
| 1280 px | 498 px | 455 px |
| 375 px | 1 044 px | 1 001 px |
| 375 px, 200 % tekst | 3 400 px | 3 211 px |

Nå er hvert listepunkt en kolonne der kortet fyller plassen og lenkene står under (`.viruskort > li` med `display: flex`, og `.kort` med `flex: 1 1 auto` i stedet for `height: 100%`). Seksjonen står under lenkene. Teksten er ikke endret (Irenes beslutning 10.12.2026).

## Det Claude Code så

- Forsiden, 1280 px: lenkene slutter ved 431 px, og seksjonen begynner ved 455 px. Ingen overlapp.
- Forsiden, 375 px: lenkene slutter ved 977 px, og seksjonen begynner ved 1 001 px. Ingen overlapp.
- Forsiden, 375 px, 200 % tekst: lenkene slutter ved 3 163 px, og seksjonen begynner ved 3 211 px. Ingen overlapp.
- Skriptet fant ingenting ellers: ingen vannrett rulling, ingen tekst utenfor skjermen, ingen knapper under 24 × 24 px og ingen knapper eller lenker oppå hverandre.

## Forsiden, 1280 px

![Forsiden, 1280 px](forside-1280.png)

Skriptet fant ingenting.

## Forsiden, 375 px

![Forsiden, 375 px](forside-375.png)

Skriptet fant ingenting.

## Forsiden, 375 px, 200 % tekst

![Forsiden, 375 px, 200 % tekst](tekst-200-forside-375.png)

Skriptet fant ingenting.
