# Tester, PR-oppdatering, brukertestforslag og innleveringssjekk

## 2026-12-02 kl. 22:10 — Irene Zumbo

### Oppgave
Kvelden før brukertesten (Zoom 3.12 kl. 10): hovedmappen skal stå på main uendret, alt arbeid i `.worktrees/`. (1) Rette de to testene som ikke kunne feile, så de tester appens egen kode. (2) Oppdatere #77 og #80 etter `docs/pr-oversikt.md`. (3) `docs/brukertest-forslag.md` med 2–3 løsninger per funn, uten anbefaling. (4) `docs/innleveringssjekk.md`. Ikke merge.

### Plan
- Én worktree per PR, fra `ibe/main` eller PR-grenen. Main flettet inn i #77 og #80 (ingen konflikter).
- Testene bruker appens egne begrepstekster og CSS-farger, og fire forsøk med feil viser at de feiler.
- Denne loggen ligger i PR-grenen `brukertest-forslag`, ikke på main i hovedmappen.

### Resultat
- #92: `test_setningstellingen` (7 begreper) og `test_kontrastberegningen` (7 fargepar). Forsøk: sammenslått setning, #444444 i stedet for #222222, `setninger` som deler ved «1. mars», feil vekt i `luminans`: alle fanget. Den gamle grensetesten fanget ikke fargeendringen. 1022 tester består. En utdatert `.pyc` ga en falsk feil underveis; kjørt på nytt uten bytekode.
- #77: README sier at tester er personer per uke, og nevner Les mer hos FHI, testsettet, skriptene og `--host 0.0.0.0`. 1010 tester består.
- #80: statusrapporten oppdatert til 2.12.
- Ny PR: `docs/brukertest-forslag.md` og `docs/innleveringssjekk.md`. Årsaken til vannrett rulling ved 200 % tekst er funnet: `minmax(14rem, 1fr)` i `style.css`.
- Hovedmappen er ikke endret i denne økten. `avlesning-cache/` fra avlesningen 2.12 kl. 12:48 ligger der fortsatt.

### Åpne punkter
- Velge løsninger i `docs/brukertest-forslag.md` etter alle brukertestene.
- `avlesning-cache/` i hovedmappen er rester fra avlesningen 2.12 og kan slettes etter brukertesten.
- README fulgt fra en ny klone etter endringene i #77 (story 7.6), før 6.12.
