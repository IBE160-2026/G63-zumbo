# Skjema for fasit: 10 utvalg

| Nr | Virus | Sesong | Aldersgruppe | Uker | Mine egne tall fra statistikk.fhi.no | Min utregning | Forventet varsel |
|---|---|---|---|---|---|---|---|
| 1 | Influensa | 2024/2025 | Alle aldersgrupper | 2024-w40 – 2025-w20 (33) | influensa-alle.xlsx, A + B. 59 400 påvisninger, 443 622 testede | R1: 59 400. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | R5 |
| 2 | Influensa | 2025/2026 | Alle aldersgrupper | 2025-w40 – 2026-w20 (33) | influensa-alle.xlsx, A + B. 28 164 påvisninger, 245 075 testede | R1: 28 164. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | Ingen |
| 3 | Influensa | 2025/2026 | 0–4 år | 2025-w40 – 2026-w20 (33) | influensa-0-4-aar.xlsx, A + B. 2 544 påvisninger, 20 340 testede | R1: 2 544. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | Ingen |
| 4 | RSV | 2024/2025 | Alle aldersgrupper | 2024-w40 – 2025-w20 (33) | rsv-alle.xlsx, A + B + Ukjent. 16 264 påvisninger, 424 666 testede | R1: 16 264. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | R5 |
| 5 | RSV | 2025/2026 | Alle aldersgrupper | 2025-w40 – 2026-w20 (33) | rsv-alle.xlsx, A + B + Ukjent. 14 060 påvisninger, 227 768 testede | R1: 14 060. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | Ingen |
| 6 | RSV | 2026/2027 | Alle aldersgrupper | 2026-w40 – 2026-w46 (7) | rsv-alle.xlsx, A + B + Ukjent. 70 påvisninger, 40 246 testede | R1: 70. R2: 0 av 7. R3: 0 av 7. R4: 7 uker. | Ingen |
| 7 | RSV | 2026/2027 | 80+ år | 2026-w40 – 2026-w46 (7) | rsv-80-aar.xlsx, RS-virus (A+B). 6 påvisninger, 5 229 testede | R1: 6. R2: 0 av 7. R3: 0 av 7. R4: 7 uker. | R1 |
| 8 | SARS-CoV-2 | 2024/2025 | Alle aldersgrupper | 2024-w40 – 2025-w20 (33) | sars-cov-2-alle.xlsx. 16 031 påvisninger, 444 259 testede | R1: 16 031. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | R5 |
| 9 | SARS-CoV-2 | 2025/2026 | Alle aldersgrupper | 2025-w40 – 2026-w20 (33) | sars-cov-2-alle.xlsx. 8 444 påvisninger, 243 896 testede | R1: 8 444. R2: 0 av 33. R3: 0 av 33. R4: 33 uker. | Ingen |
| 10 | SARS-CoV-2 | 2026/2027 | Alle aldersgrupper | 2026-w40 – 2026-w46 (7) | sars-cov-2-alle.xlsx. 1 643 påvisninger, 41 569 testede | R1: 1 643. R2: 0 av 7. R3: 0 av 7. R4: 7 uker. | Ingen |

Alle filer er lastet ned fra statistikk.fhi.no 1.12.2026 (Statistikk per sykdomstilfelle, Non-Sentinel). FHI sist oppdatert 26.11.2026. Utregningene står fra rad 30 i hver av de fem xlsx-filene i fasit-inn/. Radene over er FHIs tall, uendret.

## Mal 2, influensa

- Mal 2, influensa: influensa-alle-2026-12-03.xlsx, lastet ned 8.12.2026 fra https://statistikk.fhi.no/msis/FE9fQP5CQ39vgd2fX220tMYlFPdcsRvV (Statistikk per sykdomstilfelle, Non-Sentinel, sist oppdatert 3.12.2026). Utregningene står fra rad 70: hjelpetabellen i A–F og nøkkeltallene i H71–J81. Alle 11 nøkkeltall stemmer med appen. Første sikre uke over 10 % i 2026/2027 er uke 47.

Fila er fasiten for den lagrede KI-forklaringen for influensa i mal 2 (`backend/tests/fixtures/ki/mal2/03-influensa-…md`) og for API-svarene `backend/tests/fixtures/fhi/mal2-influensa-…json`, som er fra samme FHI-oppdatering. Claude sammenlignet alle 42 uker (2025-w40 – 2026-w20 og 2026-w40 – 2026-w48) med API-svarene 8.12.2026: positive A + B, testede, andel, avrundet andel og sikker uke var like i alle.

## Funn

- FHI teller testene på tre måter. «Statistikk per sykdomstilfelle» teller personer per uke, og det er det appen bruker. Statusrapportens tabell 2 teller PCR-analyser og har høyere tall (uke 5 2026: 9 126 mot 8 403). «Testaktivitet per agens» under «per laboratorietest» teller tester og utelater prøver med ukjent fylke.
- Begrepsforklaringen og PRD-en sa at tester er prøver eller analyser. Det rettes i PR #85.
- Influensa: nedlastingen har A og B hver for seg. Påvisninger for A+B er A + B, og testede er like i begge radene.
- RSV: «RS-virus (A+B)» inkluderer også Ukjent. Nedlastingen for alle aldre har A, B og Ukjent hver for seg, og bare summen av alle tre gir appens tall.
- FHI har kopifeil: RSV- og SARS-CoV-2-sidene sier «influensavirus» og «influensaprøver».
- Ingen skjulte verdier (.. . :) i noen av de 10 utvalgene.
- FHIs sesongsammenligning har ingen kolonne for uke 53, selv om 2026 har 53 uker.
- Claude sammenlignet FHI-filene for 2025/2026, alle aldre, med appens lagrede API-svar. Alle 33 uker var like for alle tre virus.
- Influensa 2024/2025: uke 18 og uke 19 i 2025 har nøyaktig like tall hos FHI (A 180, B 98, testede 7 090 i begge ukene). Sannsynligvis en kopifeil hos FHI. Funnet 8.12.2026 under SM-4.

## Bytter

- 9 av 10 utvalg er alle aldre, fordi alle tre sesonger da lå i én nedlasting. Aldersgruppene testes med konstruerte data og i brukertesten.
- Influensa 2026/2027 alle aldre er byttet med influensa 2025/2026 0–4 år, for å få én aldersgruppe til og færre utvalg fra sesongen som pågår.
- To ganger limte jeg formlene inn i feil fil. Det ble oppdaget fordi «Uker med data» ble 0.

## Mal 3, aldersgrupper

- Mal 3: aldersgrupper-2026-12-03.xlsx fra statistikk.fhi.no (Statistikk per sykdomstilfelle, Non-Sentinel, sist oppdatert 3.12.2026, uke 45–48 i 2026/2027). Utregningene står fra rad 55 i hvert ark. Jeg fikk hjelp fra Claude til formlene, og jeg regnet ut og dobbeltsjekket resultatene selv. Alle 18 aldersgrupper og nøkkeltallene stemmer med appen.
