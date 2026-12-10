# Lagrede KI-svar

Tekst som testene for `ki.py` bruker som svar fra en falsk klient (story 4.3, AD-10). Testene kaller aldri Claude.

- `forklaring-influensa-2025-2026-alle.txt`: en forklaring for influensa, sesongen 2025/2026, alle aldersgrupper, med tallene i `../fhi/724-influensa-2025-2026-alle-nonstl.json`. Teksten er skrevet for hånd etter reglene i prompten og er ikke et ekte svar fra Claude. Ekte forklaringer for testsettet lagres i story 7.4 (#35). Endret 1. desember 2026: to setninger skrevet om etter de nye reglene i prompten (tester er personer testet per uke).
- `testsett/`: prompt og svar for de 10 utvalgene i testsettet (story 7.4), én fil per utvalg med modell og dato. Promptene er laget med `scripts/lag_ki_prompter.py` og appens egen kode. Svarene er skrevet med Claude Code (Claude Opus 5.5) via abonnementet, ikke med API-et (Endret 1. desember 2026: Irenes beslutning). Alle samlet i `docs/ki-forklaringer.md`.
