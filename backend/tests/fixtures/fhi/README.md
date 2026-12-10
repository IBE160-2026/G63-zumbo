# Lagrede svar fra FHI

Ekte svar fra FHIs åpne API, hentet én gang manuelt. Testene leser bare disse
filene og kaller aldri FHI.

Hver fil har samme format som cachen (AD-4):

```json
{"hentet": "<ISO 8601 i UTC>", "svar": <rått svar fra FHI>}
```

| Fil | Forespørsel | Hentet |
| --- | --- | --- |
| `724-dimensjoner.json` | `GET https://statistikk-data.fhi.no/api/open/v1/msis/Table/724/dimension` | 23.11.2026 |
| `724-influensa-2025-2026-alle-nonstl.json` | `POST https://statistikk-data.fhi.no/api/open/v1/msis/Table/724/data`, se kroppen under | 23.11.2026 |
| `729-dimensjoner.json` | `GET https://statistikk-data.fhi.no/api/open/v1/msis/Table/729/dimension` | 25.11.2026 |
| `729-rsv-2025-2026-alle-nonstl.json` | `POST https://statistikk-data.fhi.no/api/open/v1/msis/Table/729/data`, se kroppen under | 25.11.2026 |
| `731-dimensjoner.json` | `GET https://statistikk-data.fhi.no/api/open/v1/msis/Table/731/dimension` | 25.11.2026 |
| `731-sars-cov-2-2025-2026-alle-nonstl.json` | `POST https://statistikk-data.fhi.no/api/open/v1/msis/Table/731/data`, se kroppen under | 25.11.2026 |

## Testsettet (story 7.2)

`testsett-NN-<virus>-<sesong>-<alder>.json` er API-svarene for de 10 utvalgene i
testsettet, og `testsett-<tabell>-dimensjoner.json` er dimensjonslistene. Alle
er hentet 1.12.2026 med `scripts/hent_testsett.py`, som går gjennom `fhi.py`
(AD-3). Hentetidspunktet står i `hentet` i hver fil. Skriptet stopper uten å
lagre mer hvis siste uke i API-et ikke er `2026-w46`, siste uke i fasiten.
Utvalg 6, 7 og 10 ble hentet først (13:24:15–16Z). Dimensjonslistene for 729
og 731 ble hentet på nytt i den andre kjøringen (13:24:19Z), også med siste
uke `2026-w46`. Alle
svarene har `updated` 26.11.2026, samme FHI-oppdatering som fasiten i
`../testsett/`. Forespørselen er den samme som appen sender (se under), med
ukene i sesongen frem til `2026-w46`. Hent dem ikke på nytt: etter torsdag
3.12.2026 kl. 13 er de fra en annen oppdatering enn fasiten.

## Influensa for mal 2 (story 8.1)

`mal2-influensa-2025-2026-alle.json`, `mal2-influensa-2026-2027-alle.json` og
`mal2-724-dimensjoner.json` er hentet 8.12.2026 kl. 09:28 UTC med
`scripts/hent_influensa_mal2.py`, fordi testsettet ikke har influensa
2026/2027. Siste publiserte uke var `2026-w48`, og begge svarene har `updated`
2026-12-03T11:36:13Z (FHI-oppdateringen torsdag 3.12.2026). Det er en nyere
oppdatering enn testsettet, men tallene for 2025/2026 er de samme som i
`testsett-02-…`. Den lagrede KI-forklaringen for influensa i mal 2 bygger på
disse filene. Hent dem ikke på nytt: etter torsdag 10.12.2026 er de fra en
annen oppdatering enn fasiten Irene laster ned.

## Aldersgruppene for mal 3 (story 8.4)

`mal3-<virus>-2026-2027-<aldersgruppe>.json` er API-svarene for de seks
aldersgruppene (0–4, 5–14, 15–29, 30–64, 65–79 og 80+ år) for influensa, RSV og
SARS-CoV-2 i sesongen 2026/2027, 18 filer. `mal3-<tabell>-dimensjoner.json` er
dimensjonslistene for 724, 729 og 731. Alle er hentet 8.12.2026 kl. 22:23–22:24
UTC med `scripts/hent_mal3.py`. Siste publiserte uke var `2026-w48` i alle tre
tabellene. Svarene er fra FHIs oppdatering torsdag 3.12.2026, med `updated`
2026-12-03T11:36:13Z (724), 11:36:24Z (729) og 11:36:33Z (731). Skriptet
stopper uten å lagre noe hvis gruppene for samme tabell har ulik `updated`.
Hent dem ikke på nytt: etter torsdag 10.12.2026 kl. 13 er de fra en annen
oppdatering enn fasiten Irene laster ned.

Kroppen i `POST`-forespørselen, sendt med `Content-Type: application/json`.
Alle dimensjoner må være med. `…` står for resten av ukene: i den ekte
forespørselen er `values` alle de 33 ukene fra `2025-w40` til `2026-w20`, i
samme rekkefølge som i dimensjonslisten (`2025-w40`, `2025-w41`, …,
`2025-w52`, `2026-w01`, …, `2026-w20`). ISO-året 2025 har ingen uke 53.

```json
{
  "dimensions": [
    {"code": "dateusedforstatistics", "filter": "item", "values": ["2025-w40", "…", "2026-w20"]},
    {"code": "aldersgruppe", "filter": "item", "values": ["Alle"]},
    {"code": "influenzatypeandsubtype", "filter": "item", "values": ["A+B"]},
    {"code": "surveillancetype", "filter": "item", "values": ["NONSTL"]},
    {"code": "MEASURE_TYPE", "filter": "item", "values": ["Detections", "Tests", "pos_rate"]}
  ],
  "response": {"format": "json-stat2"}
}
```

For tabell 729 (RSV) er kroppen den samme, bortsett fra at
`influenzatypeandsubtype` er byttet ut med `rsvtype`:

```json
{"code": "rsvtype", "filter": "item", "values": ["A+B"]}
```

`A+B` er totalen, også prøver med ukjent type (se PRD-ens addendum). FHI kaller
den «RS-virus (A+B)». Den etiketten vises ikke i appen. I svaret fra 729 kommer
`surveillancetype` før `rsvtype` i `id`. Tolkingen bruker `id` og `size`, så
rekkefølgen spiller ingen rolle. `GET …/Table/729/flag` gir også bare flagg `0`
(sjekket 25.11.2026).

For tabell 731 (SARS-CoV-2) er kroppen den samme, men uten typedimensjon:
`influenzatypeandsubtype` er tatt ut, og ingen annen dimensjon er lagt til.
Tabellen har ingen inndeling i virustyper. I svaret fra 731 står
`aldersgruppe` først i `id`, foran ukene. `GET …/Table/731/flag` gir også bare
flagg `0` (sjekket 25.11.2026).

## Valg: JSON (`json-stat2`), ikke CSV

FHI kan svare med `json-stat2`, `csv2` (norske etiketter), `csv3` (koder) eller
`parquet`. Vi bruker `json-stat2`:

- Svaret lagres som et vanlig JSON-objekt i `svar`, ikke som en CSV-tekst inne i
  JSON.
- Tallene har riktig type (`64`, `0.9112915`), så vi slipper å tolke semikolon,
  anførselstegn og desimaltegn.
- Både kodene (`NONSTL`, `pos_rate`) og etikettene («Non-Sentinel»,
  «Andel (%)») står i `dimension`.
- `updated` sier når FHI sist endret tabellen.

Verdiene ligger i én flat liste, `value`. Rekkefølgen følger `id` og `size`:
uke først, måltall sist. Uke `2025-w40` er altså de tre første tallene:
påvisninger, testede og andel (`64`, `7023`, `0.9112915`).

Dette må tolkingen passe på:

- Ukedimensjonen må finnes med koden `dateusedforstatistics`. `role.time` er
  `null`, så den kan ikke finnes ut fra rollen.
- Ukekodene har formen `ÅÅÅÅ-wUU` med liten `w` (`2025-w40`).
- I dimensjonslisten ligger aldersgruppene som `children` under `Alle`, ikke
  ved siden av den.
- I dimensjonslisten har kategoriene for `MEASURE_TYPE` `"children": null`.
  De andre dimensjonene har `[]`.

## FLAGG

FLAGG forteller hvorfor en verdi mangler. Sjekket 23.11.2026:

- `GET …/Table/724/flag` gir bare ett flagg: `0`, «Verdi finnes i tabellen».
- I `csv3` er FLAGG-kolonnen `"0"` på hver rad. I `csv2` er den tom (`""`).
- I `json-stat2` ligger flaggene i `status` og `extension.flags`. I dette svaret
  er `status` en tom streng og `extension.flags` er tom.
- En bredere spørring (alle aldersgrupper, `NONSTL` og `STL`, `A+B`, `A` og
  `B`, hele sesongen) ga 4 752 verdier uten `null` og uten andre flagg.

Ekte data for tabell 724 har altså ingen skjulte verdier nå. Vi har derfor
ikke sett hvordan en skjult verdi ser ut i `json-stat2` fra FHI. Etter
JSON-stat-formatet blir den `null` i `value`, og da er `status` et objekt eller
en liste med et flaggsymbol for den plassen i stedet for en tom streng.
Flaggsymbolet forklares i `extension.flags`. Dette er en antakelse, ikke noe vi
har sett.

Skjulte og manglende verdier må derfor testes med konstruerte data i
`backend/tests/fixtures/konstruert/`, i samme `json-stat2`-form som her.
