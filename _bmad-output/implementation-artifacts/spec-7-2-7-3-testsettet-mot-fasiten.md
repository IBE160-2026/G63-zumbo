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
- `tests/test_testsett.py`: 13 testfunksjoner, 87 tester. Hele suiten: 1010 passed. Ruff grønn.

## Review Triage Log

Fire gjennomgangere (blind, kanttilfeller, testdekning, akseptanse mot spec).

- Andelen ble avrundet to ganger (fasitens fire desimaler, så én) — medium, rettet: testen regner andelen fra påvisninger og testede. Ingen av dagens uker ble berørt.
- Mocken svarte på alle POST-kall, så et galt utvalg (for eksempel feil aldersgruppe) kunne gitt riktige tall — medium, rettet: ny test sjekker aldersgruppe, filtre og uker i forespørselen.
- Docstringen sa «uten å lagre noe», men tidligere tabeller i samme kjøring blir liggende — low, rettet i docstringen og fixtures/fhi/README.md, som nå også sier at 729- og 731-listene ble hentet på nytt.
- Skriptene har ingen tester — defer: kjørt én gang for hånd, og de lagrede filene sjekkes av testene for «sist oppdatert», hentetidspunkt og forespørsel.
- Skriptet sjekker ikke `updated` før lagring, stopper også på eldre uke, håndhever ikke rekkefølgen 6, 7, 10 — low, avvist: skriptet er kjørt, rekkefølgen er fulgt (hentetidspunktene viser det), og testene sjekker `updated`.
- `lag_fasit.py`: `assert` under `-O`, skjør kolonneplassering, tomme celler, hardt mellomrom i skjema.md — low, avvist: skriptet stopper høylytt, og det er kjørt og sjekket mot Irenes utregning.
- `_neste_oppdatering` antar torsdag kl. 13 uten helligdager — low, avvist: det er Irenes krav, og 3.12.2026 er en vanlig torsdag.
- Sidetesten sjekker ukenummer uten år, løs negativ sjekk av kilde, KeyError for R2–R4, sårbar varsel-regex — low, avvist: tjenestetesten sjekker år, de fire varselutvalgene viser at regexen treffer, og fasiten har ikke R2–R4.
- Samme utvalgsliste i tre filer — low, avvist: testen finner API-fila på nummeret og ville feilet ved avvik.
- Fasiten har bare dato, ikke klokkeslett — low, avvist: Irene lastet ned 1.12, mellom oppdateringen 26.11 og torsdag 3.12.
- Status `done` i spec mot `review` i sprint-status — avvist: samme praksis som story 3.9; spec-en er ferdig, story-en venter på PR-gjennomgang.
- Diffen manglet de fleste JSON-filene — false: de var utelatt med vilje; akseptansegjennomgangen sjekket dem på branchen.
- Testoversikten var ikke oppdatert for story 3.9. Den er nå oppdatert for både 3.9 og 7.2–7.3.
