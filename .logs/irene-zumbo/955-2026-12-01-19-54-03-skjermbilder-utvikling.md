# Skjermbilder av appens utvikling

## 2026-12-01 kl. 19:54 — Irene Zumbo

### Oppgave
Skript som tar skjermbilder av appen ved 8 milepæler på main (PR #88). Deretter Irenes kommentarer på #87 og #88, merge av begge, rydding av gamle worktrees og sprint-status for 3.9, 7.2 og 7.3.

### Plan
- `backend/scripts/skjermbilder_utvikling.py`: hver merge-commit i egen worktree i `.worktrees/`, `uv sync`, appen på egen port, mellomlageret fylt med lagrede API-svar via milepælens egen kode, Playwright med Chromium.
- Irene ba om at ingenting leses eller skrives utenfor arbeidsmappen: worktrees, uv-mellomlager, Python og Chromium ligger i `.worktrees/` (i `.gitignore`).

### Resultat
- PR #88 merget (`30ce197`): 19 bilder og `docs/skjermbilder/utvikling/index.md`. Alle 8 milepælene startet, og ingen hentet fra FHI. Influensa 2026/2027 (forsiden) ble hentet én gang fra FHI, og det står i index.md.
- Playwright er låst til 1.60 som utviklingsavhengighet. 1.65 har ikke Chromium for macOS 13.
- #87 merget (`f46ad50`) etter Irenes kommentar. #88 oppdatert fra main (1010 tester består), kommentert og merget.
- Fjernet `../fhi-helsedata-3-9` og `../fhi-helsedata-tester` med `git worktree remove` uten `--force`.
- Sprint-status: 3.9, 7.2 og 7.3 er done.

### Åpne punkter
- Alle stories i epic 3 er done, men `epic-3` står fortsatt som `in-progress`.
- Rester utenfor arbeidsmappen fra før Irenes regel: Chromium i `~/Library/Caches/ms-playwright/`.
