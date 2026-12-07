# Merking av gamle kommentarer på GitHub

## 2026-12-07 kl. 19:48 — Irene Zumbo

### Oppgave
Merke Irenes gamle kommentarer på GitHub etter regelen i CLAUDE.md (fra 28.11), også kommentarene fra før regelen. Første linje skal være `[Irene, via Claude Code]` (Irenes tekst, lagt inn av Claude Code) eller `Kommentar fra Claude Code` (skrevet av Claude Code). Resten av teksten skal være uendret. Ingen kommentarer skal slettes, og ingen PR-beskrivelser skal endres. Til slutt skulle commit `565ae37` pushes til PR #96.

### Plan
- Hente alle kommentarer fra `irzum8624` med REST-API-et: `issues/comments`, `pulls/comments` og reviews per PR.
- Sortere i gruppe a–d ut fra de 52 sesjonsloggene fra alle brancher og hvilke kommentarer som kom i samme minutt. Vise tabellen og vente på godkjenning.
- Endre med `PATCH` og sjekke svaret fra GitHub.

### Resultat
- 47 vanlige kommentarer. Ingen kommentarer på kodelinjer og ingen reviews med tekst.
- Irene godkjente gruppene. 24 kommentarer er merket som gruppe b og 2 som gruppe c. GitHub returnerte nøyaktig den nye teksten for alle 26.
- Uendret:
  - Gruppe a: 13 kommentarer.
  - Gruppe d: #41, #48 og #82 kl. 10:07.
  - Ikke avgjort: #45 ×2, #49, #53 og #54. Svaret sto fortsatt som maltekst.
- Oversikten er lagt til nederst i `docs/kommentar-sjekk.md`, i commit `7033d0c` på branchen `kommentar-merking` (fra main, ikke pushet).
- Feil underveis: Python-teksten sto i et heredoc uten anførselstegn, så shellen prøvde å kjøre teksten mellom backticks. `gh pr comment` uten argumenter stoppet uten å legge inn noe. Det er sjekket at ingen nye kommentarer ble laget etter kl. 16. Teksten i fila er rettet.
- I forrige oversikt sto «16» for gruppe b. Tabellen hadde 17 rader, og alle 17 er merket.
- `565ae37` (skjermbildene på nytt) er pushet til PR #96, sammen med `481ae8e` (sesjonsloggen for telefon-storyen). PR #96 er ikke merget.

### Åpne punkter
- Irene: avgjøre gruppe for #45 (kl. 21:29 og 21:31), #49, #53 og #54.
- Branchen `kommentar-merking` med `docs/kommentar-sjekk.md` er bare lokal. Irene avgjør om den skal pushes og bli en PR.
