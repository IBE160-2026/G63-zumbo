# Skjermbilder av mal 3 08.12.2026

Tatt 08.12.2026 fra branchen `story-8-mal3` med en lokal kopi av `backend/scripts/skjermbilder.py` fra #91. Kopien er ikke med i PR-en. Bildene er i 375 px, vanlig og med 200 % tekst. 200 % er lagt til i stilarket før siden tegnes, så tekststørrelsen er 32 px fra starten, også i grafen. Skriptet målte 16 og 32 px.

Appen brukte de lagrede API-svarene `backend/tests/fixtures/fhi/mal3-*` (FHIs oppdatering 3.12.2026, siste uke 48) og kunne ikke hente fra FHI. Ingen KI-nøkkel var satt.

## Det Claude Code så

- Skriptet fant ingenting på noen av de 6 bildene: ingen vannrett rulling, ingen tekst utenfor skjermen, ingen knapper under 24 × 24 px og ingen overlapp.
- Søylene står i rekkefølge fra 0–4 år til 80+ år, og andelen står over hver søyle uten mus.
- Andelene over søylene har samme størrelse. I 375 px står de med «%». Med 200 % tekst står de uten «%», fordi de ellers ville blitt mindre enn 12 px. Aksen viser «%».
- Aldersgruppene under søylene står på to linjer, delt ved tankestreken («15–» over «29»), når de ellers ikke får plass. Aksetittelen er da «Aldersgruppe (år)».
- RSV har varsel om få positive prøver (R1) for fem grupper, og hver begrunnelse begynner med gruppa.
- Ingen gruppe er usikker i disse tallene. Den åpne søylen og teksten «usikker» er derfor ikke sett i bildene, bare testet i koden.
- Tabellen har fire kolonner og alle seks gruppene, og fotnoten sier at summen av tester ikke er antall personer.
- KI-forklaringen viser «KI-forklaringen krever en KI-nøkkel …», fordi ingen nøkkel var satt.

## Mal 3, Influensa, 2026/2027, aldersgruppene, 375 px

![Mal 3, Influensa, 2026/2027, aldersgruppene, 375 px](mal3-influensa-375.png)

Skriptet fant ingenting.

## Mal 3, RSV, 2026/2027, aldersgruppene, 375 px

![Mal 3, RSV, 2026/2027, aldersgruppene, 375 px](mal3-rsv-375.png)

Skriptet fant ingenting.

## Mal 3, SARS-CoV-2, 2026/2027, aldersgruppene, 375 px

![Mal 3, SARS-CoV-2, 2026/2027, aldersgruppene, 375 px](mal3-sars-cov-2-375.png)

Skriptet fant ingenting.

## Mal 3, Influensa, 2026/2027, aldersgruppene, 375 px, 200 % tekst

![Mal 3, Influensa, 2026/2027, aldersgruppene, 375 px, 200 % tekst](tekst-200-mal3-influensa-375.png)

Skriptet fant ingenting.

## Mal 3, RSV, 2026/2027, aldersgruppene, 375 px, 200 % tekst

![Mal 3, RSV, 2026/2027, aldersgruppene, 375 px, 200 % tekst](tekst-200-mal3-rsv-375.png)

Skriptet fant ingenting.

## Mal 3, SARS-CoV-2, 2026/2027, aldersgruppene, 375 px, 200 % tekst

![Mal 3, SARS-CoV-2, 2026/2027, aldersgruppene, 375 px, 200 % tekst](tekst-200-mal3-sars-cov-2-375.png)

Skriptet fant ingenting.
