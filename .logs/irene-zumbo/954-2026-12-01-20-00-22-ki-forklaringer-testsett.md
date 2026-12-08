# KI-forklaringer for testsettet

## 2026-12-01 kl. 20:00 — Irene Zumbo

### Oppgave
Sette epic 3 til done og fjerne worktreen `.worktrees/skjermbilder`. Story 7.4: lage KI-forklaringer for de 10 utvalgene i testsettet via abonnementet (Claude Code), uten API-nøkkel og uten kall til Anthropics API, med prompter bygget av appens egen kode. Føre avviket inn i PRD og epics. Ikke vurdere forklaringene (det er 7.5). Én PR, ikke merge.

### Plan
- `git worktree remove .worktrees/skjermbilder` (uten `--force`), epic 3 → done i sprint-status.
- Nytt skript `backend/scripts/lag_ki_prompter.py`: `Tjeneste.svar` med de lagrede API-svarene (FHI mocket med `respx`) og `ki.lag_prompt` med `prompts/forklaring.md`. Fasiten leses ikke.
- Svare på hver prompt i Claude Code, lagre prompt og svar i én fil per utvalg, samle i `docs/ki-forklaringer.md`.
- Test for form (ikke innhold), avviket i PRD (SM-4) og epics (story 7.4).

### Resultat
- Worktree fjernet. `epic-3: done`, `7-4: review` i sprint-status.
- `backend/tests/fixtures/ki/testsett/01-…10-….md`: modell (Claude Opus 5.5, `claude-opus-5-5`), dato, prompt og svar (61–105 ord). Samlet i `docs/ki-forklaringer.md`. Skriptet beholder svarene når det kjøres på nytt.
- `backend/tests/test_ki_testsett.py` (41 tester): 10 filer, modell og dato, høyst 120 ord, prompten er den appen lager i dag, svaret står i samledokumentet. Hele suiten: 1051 passerte, ruff ren.
- PRD SM-4 og epics story 7.4 merket «Endret 1. desember 2026: Irenes beslutning». `tests/fixtures/ki/README.md` oppdatert.
- Commit 00f7061 på grenen `ki-forklaringer-testsett`. Lukket punktet om `epic-3` i `issues.md`.

### Åpne punkter
- Gjennomgangen mot FR-21 (story 7.5) står allerede i `issues.md`.
