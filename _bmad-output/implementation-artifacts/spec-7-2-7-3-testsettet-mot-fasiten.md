---
title: 'Story 7.2 og 7.3: testsettet mot fasiten'
type: 'feature'
created: '2026-12-01'
status: 'done'
route: 'oneshot'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Irene har hentet fasit for 10 utvalg manuelt fra statistikk.fhi.no (story 7.1, PR #86). Appen må vise at den gir de samme tallene, riktig kilde og riktig varsel for alle 10 (SM-1–SM-3).

**Approach:** Fasitfiler i `backend/tests/fixtures/testsett/` fra FHIs tall over rad 30 i regnearkene (influensa = A + B, RSV alle aldre = A + B + Ukjent, RSV 80+ og SARS-CoV-2 én rad), med påvisninger, testede og andel per uke og forventet varsel med regel. API-svarene hentes med et skript, ikke i testene, og lagres i `backend/tests/fixtures/fhi/` med hentetidspunkt. Utvalg 6, 7 og 10 (sesongen som pågår) hentes først, og skriptet stopper hvis API-et har en nyere uke enn 2026-w46. Tester uten nett, parametrisert over de 10: tall per uke, andel avrundet til én desimal, kildehenvisning, R1–R5 og varsel på siden (R5 for 1, 4 og 8, R1 for 7). Avvik mellom appen og fasiten vises Irene og rettes ikke. Avviket fra planen i PRD og epics, merket «Endret 1. desember 2026: Irenes beslutning»: fasit og API-svar for sesongen som pågår er fra samme FHI-oppdatering, ikke samme dag, og testen sjekker at API-svaret er hentet før torsdag kl. 13. Appen endres ikke. 7.1, 7.2 og 7.3 i sprint-status. Én PR, ikke merge.

</frozen-after-approval>

## Implementation Notes

- `scripts/hent_testsett.py` hentet de 10 svarene og tre dimensjonslister 1.12.2026 kl. 14:24 norsk tid. Siste uke var 2026-w46 i alle tre tabeller, og alle svarene har `updated` 26.11.2026.
- `scripts/lag_fasit.py` (PEP 723, `openpyxl` bare for skriptet) skriver fasiten og stopper hvis summene eller varslene avviker fra Irenes utregning fra rad 30 eller `skjema.md`. Ingen avvik.
- Ingen avvik mellom appen og fasiten: alle uker i alle 10 utvalg har like tall.
- `tests/test_testsett.py`: 12 testfunksjoner, 77 tester. Hele suiten: 999 passed. Ruff grønn.
- Testoversikten var ikke oppdatert for story 3.9. Den er nå oppdatert for både 3.9 og 7.2–7.3.
