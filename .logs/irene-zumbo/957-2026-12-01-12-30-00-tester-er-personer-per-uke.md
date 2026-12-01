# Tester er personer per uke

## 2026-12-01 kl. 12:24 — Irene Zumbo

### Oppgave
Faglig rettelse etter Irenes kontroll mot FHIs statistikkbank: «Testede» er personer testet per uke, ikke PCR-analyser. Endre begrepet «Test» i PRD-en, to begrepstekster og prompten ordrett, søke i repoet etter andre steder og kjøre full kodegjennomgang. I samme bestilling: del 2 (story 3.9), nå med alle lenker i én konstant. To separate PR-er, ikke merge.

### Plan
- Del 1 i egen worktree (`../fhi-helsedata-tester`, branch `tester-er-personer-per-uke` fra oppdatert `ibe/main`). Irenes ukommitterte fasitrader på `fasit-7-1` er ikke rørt, så jeg byttet ikke den mappen til main. `git fetch` viste at main var uendret (`c97eee1`).
- Full kodegjennomgang med `bmad-code-review`: fire lag (blind, kanttilfeller, testdekning, akseptanse).
- Del 2 som oppdatering av PR #84, ikke en ny PR.

### Resultat
- PR #85 (del 1): https://github.com/IBE160-2026/G63-zumbo/pull/85. Commits `105f18b` og `b29350c`. PRD «Test», `begreper.py`, `prompts/forklaring.md` (to linjer), `test_begreper.py`, KI-fixturen, `docs/testoversikt.md` og `epic-3-context.md`. 906 passed, ruff grønn. Prompten har ikke noe versjonsnummer; nøkkelen hasher hele promptteksten.
- PR #84 (del 2): commit `6791df4` samler alle lenkene i `domene.FHI_LENKER`. 920 passed, ruff grønn. PR-beskrivelsen er oppdatert.
- Historiske dokumenter ikke endret: `spec-4-1`, `spec-3-6`, `docs/kommentar-sjekk.md`.

### Åpne punkter
- Irene: se gjennom PR #85 (ikke merget).
- Irene: skal prompten forby at KI-en legger sammen testede over flere uker og kaller det et antall personer?
