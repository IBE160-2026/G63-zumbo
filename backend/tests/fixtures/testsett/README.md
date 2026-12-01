# Fasit for testsettet (story 7.1–7.3)

Irenes fasit for de 10 utvalgene, hentet manuelt fra statistikk.fhi.no
1.12.2026 (Statistikk per sykdomstilfelle, Non-Sentinel). FHI sist oppdatert
26.11.2026. Kilden er regnearkene og `skjema.md` i `fasit-inn/`.

`backend/scripts/lag_fasit.py` skriver filene fra FHIs tall over rad 30 i
regnearkene. Skriptet endrer ingen tall. Det legger sammen radene slik
`skjema.md` sier, og stopper hvis summene eller varslene ikke er de samme som i
Irenes utregning fra rad 30 og i `skjema.md`:

- Influensa = A + B. Testede er like i de to radene.
- RSV alle aldre = A + B + Ukjent. Testede er like i de tre radene.
- RSV 80+ er allerede én rad, «RS-virus (A+B)».
- SARS-CoV-2 er én rad.

Hver fil har påvisninger, testede og andel per uke, summene og forventet varsel
med regel (`forventet_varsel`, tom liste for ingen varsel). Andelen er
påvisninger delt på testede, ganget med 100, med fire desimaler. FHIs egen
andel i regnearket har to desimaler per rad, og skriptet sjekker at de stemmer.

| Nr | Fil | Uker | Påvisninger | Testede | Varsel |
| --- | --- | --- | --- | --- | --- |
| 1 | `01-influensa-2024-2025-alle.json` | 33 | 59 400 | 443 622 | R5 |
| 2 | `02-influensa-2025-2026-alle.json` | 33 | 28 164 | 245 075 | Ingen |
| 3 | `03-influensa-2025-2026-0-4.json` | 33 | 2 544 | 20 340 | Ingen |
| 4 | `04-rsv-2024-2025-alle.json` | 33 | 16 264 | 424 666 | R5 |
| 5 | `05-rsv-2025-2026-alle.json` | 33 | 14 060 | 227 768 | Ingen |
| 6 | `06-rsv-2026-2027-alle.json` | 7 | 70 | 40 246 | Ingen |
| 7 | `07-rsv-2026-2027-80pluss.json` | 7 | 6 | 5 229 | R1 |
| 8 | `08-sars-cov-2-2024-2025-alle.json` | 33 | 16 031 | 444 259 | R5 |
| 9 | `09-sars-cov-2-2025-2026-alle.json` | 33 | 8 444 | 243 896 | Ingen |
| 10 | `10-sars-cov-2-2026-2027-alle.json` | 7 | 1 643 | 41 569 | Ingen |

Utvalg 6, 7 og 10 er sesongen som pågår, til og med `2026-w46`. Kravet er at
fasiten og API-svaret i `../fhi/` er fra samme FHI-oppdatering, og testen
sjekker at API-svaret er hentet før neste oppdatering torsdag 3.12.2026 kl. 13
(Irenes beslutning 1. desember 2026).

Er appen og fasiten uenige, rettes verken fasiten eller testen. Avviket vises
Irene.
