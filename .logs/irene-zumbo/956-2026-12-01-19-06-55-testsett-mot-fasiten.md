# Testsett mot fasiten

## 2026-12-01 kl. 19:06 — Irene Zumbo

### Oppgave
Del A: legge regelen mot å summere testede over uker inn i prompten i PR #85, og merge #85 og #84 når CI er grønn. Del B: story 7.2 og 7.3 fra oppdatert main. Fasitfiler fra Irenes regneark, API-svar hentet med skript (6, 7 og 10 først, stopp ved nyere uke enn 2026-w46), avviket «samme FHI-oppdatering, ikke samme dag» i PRD og epics, og tester for tall, kilde og varsel. Én PR, full kodegjennomgang, ikke merge. Tidligere i økten: fasit-PR #86 merget, og Irenes etterkontroll-kommentarer postet på #44, #46, #47, #62–#65 og #82.

### Plan
- #85: regel i prompten, test, testoversikt og PR-beskrivelse, så merge. #84: main flettet inn uten konflikt, så merge.
- Sjekket siste uke i API-et (2026-w46) før lagring. `hent_testsett.py` for 6, 7 og 10, deretter de sju andre.
- `lag_fasit.py` (PEP 723, openpyxl) skriver fasiten og stopper ved avvik mot utregningen fra rad 30 og skjema.md.
- Sammenlignet appen med fasiten uke for uke før testene ble skrevet: ingen avvik.
- Spec: `_bmad-output/implementation-artifacts/spec-7-2-7-3-testsettet-mot-fasiten.md`.

### Resultat
- #85 merget (`01a9dd9`), med prompt-commit `f4e3a6b`. #84 merget (`298c90f`).
- PR #87 «Story 7.2 og 7.3: testsettet mot fasiten» (commits `c14cadd`, `20b6b63`), ikke merget.
- 10 av 10 utvalg like fasiten. Varsel: R5 for 1, 4 og 8, R1 for 7, ingen for de andre.
- API-svar hentet 1.12.2026 kl. 14:24 norsk tid, alle med FHIs `updated` 26.11.2026.
- PRD SM-1 og epics (plan, 7.1, 7.2) endret og merket. Sprint-status: 7.1 done, 7.2 og 7.3 review, epic 7 in-progress.
- Testoversikten oppdatert for 3.9 og 7.2–7.3 (553 testfunksjoner). 1010 tester består, ruff grønn.
- Kodegjennomgang med fire lag: andel avrundet to ganger og ukontrollert forespørsel til FHI ble rettet. Skripttester er utsatt.
- Lukket: «se gjennom #84», «se gjennom #85» og spørsmålet om promptregelen.

### Åpne punkter
- Irene: se gjennom PR #87 (ikke merget).
- API-svarene i testsettet må ikke hentes på nytt etter torsdag 3.12.2026 kl. 13. Da er de fra en annen FHI-oppdatering enn fasiten.
- `hent_testsett.py` og `lag_fasit.py` har ingen egne tester (utsatt i kodegjennomgangen).
- Story 3.9 står fortsatt som `review` i sprint-status, selv om #84 er merget.
