# Slik har appen utviklet seg

Laget 01.12.2026 med `backend/scripts/skjermbilder_utvikling.py`. Hver milepæl er merge-commiten på main, startet i en egen git worktree med lagrede API-svar i mellomlageret. Sidene er forsiden (når den finnes) og influensa, sesongen 2024/2025, alle aldersgrupper, som har varsel (R5). Bredde 1280 px, og 375 px (mobil) for influensasiden. Ingen KI-nøkkel var satt.

- Influensa 2026/2027 alle aldre (kortet på forsiden) finnes ikke blant de lagrede svarene. Det ble hentet én gang fra FHI 01.12.2026 kl. 18:41 UTC og brukt for alle milepælene.

| Nr | Dato | PR | Milepæl |
| --- | --- | --- | --- |
| 1 | 2026-11-24 | #55 | Første side (story 3.1) |
| 2 | 2026-11-24 | #61 | Design med FHIs farger (story 3.7) |
| 3 | 2026-11-24 | #62 | Rosa varsel og graf koblet til tabellen |
| 4 | 2026-11-24 | #63 | Lenke i Blå 1 |
| 5 | 2026-11-24 | #68 | KI-forklaringen på siden (story 4.5) |
| 6 | 2026-11-25 | #73 | Forsiden med viruskort (story 3.8, FR-27) |
| 7 | 2026-12-01 | #85 | Tester er personer per uke |
| 8 | 2026-12-01 | #84 | Les mer hos FHI (story 3.9) |

## 1. Første side (story 3.1)

2026-11-24, PR #55, commit `e614ff8`. Appen får sin første side: et skjema for mal 1 med influensa som eneste virus, sesong og aldersgruppe. Tallene vises ikke ennå. Tabellen kom i #56.

- Forsiden fra FR-27 fantes ikke ennå.
- Ingen henting fra FHI: mellomlageret var uendret.

**Influensa, 1280 px**

![influensa, 1280 px](01-2026-11-24-pr55-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](01-2026-11-24-pr55-influensa-375.png)

## 2. Design med FHIs farger (story 3.7)

2026-11-24, PR #61, commit `cb52d7c`. Ferdig stil med FHIs farger, skriftene Fraunces og Poppins, synlig fokus og mobiloppsett der tabellen ruller i egen boks.

- Forsiden fra FR-27 fantes ikke ennå.
- Ingen henting fra FHI: mellomlageret var uendret.

**Influensa, 1280 px**

![influensa, 1280 px](02-2026-11-24-pr61-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](02-2026-11-24-pr61-influensa-375.png)

## 3. Rosa varsel og graf koblet til tabellen

2026-11-24, PR #62, commit `cddb87b`. Varselet blir rosa med FHIs Rød 3, og grafen og tabellen markerer samme uke.

- Forsiden fra FR-27 fantes ikke ennå.
- Ingen henting fra FHI: mellomlageret var uendret.

**Influensa, 1280 px**

![influensa, 1280 px](03-2026-11-24-pr62-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](03-2026-11-24-pr62-influensa-375.png)

## 4. Lenke i Blå 1

2026-11-24, PR #63, commit `c3e4a13`. Lenken i varselet får FHIs Blå 1 og understreking.

- Forsiden fra FR-27 fantes ikke ennå.
- Ingen henting fra FHI: mellomlageret var uendret.

**Influensa, 1280 px**

![influensa, 1280 px](04-2026-11-24-pr63-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](04-2026-11-24-pr63-influensa-375.png)

## 5. KI-forklaringen på siden (story 4.5)

2026-11-24, PR #68, commit `3c84073`. Siden får et forklaringsområde nederst som henter KI-forklaringen etter at siden er vist. Uten nøkkel sier den at det krever en KI-nøkkel.

- Forsiden fra FR-27 fantes ikke ennå.
- Ingen henting fra FHI: mellomlageret var uendret.

**Influensa, 1280 px**

![influensa, 1280 px](05-2026-11-24-pr68-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](05-2026-11-24-pr68-influensa-375.png)

## 6. Forsiden med viruskort (story 3.8, FR-27)

2026-11-25, PR #73, commit `b9cf000`. Ny forside med ett kort per virus. Resultatet får sin egen side.

- Ingen henting fra FHI: mellomlageret var uendret.

**Forside, 1280 px**

![forside, 1280 px](06-2026-11-25-pr73-forside-1280.png)

**Influensa, 1280 px**

![influensa, 1280 px](06-2026-11-25-pr73-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](06-2026-11-25-pr73-influensa-375.png)

## 7. Tester er personer per uke

2026-12-01, PR #85, commit `01a9dd9`. Begrepsforklaringen sier at tester er personer testet per uke, ikke prøver.

- Ingen henting fra FHI: mellomlageret var uendret.

**Forside, 1280 px**

![forside, 1280 px](07-2026-12-01-pr85-forside-1280.png)

**Influensa, 1280 px**

![influensa, 1280 px](07-2026-12-01-pr85-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](07-2026-12-01-pr85-influensa-375.png)

## 8. Les mer hos FHI (story 3.9)

2026-12-01, PR #84, commit `298c90f`. Virussiden får boksen «Les mer hos FHI» med faste lenker.

- Ingen henting fra FHI: mellomlageret var uendret.

**Forside, 1280 px**

![forside, 1280 px](08-2026-12-01-pr84-forside-1280.png)

**Influensa, 1280 px**

![influensa, 1280 px](08-2026-12-01-pr84-influensa-1280.png)

**Influensa, 375 px**

![influensa, 375 px](08-2026-12-01-pr84-influensa-375.png)
