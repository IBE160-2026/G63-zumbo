# SM-4: vurdering av KI-forklaringene

Vurdert av Irene 8. desember 2026.

 Mal 1: 1. desember 2026 (#89). Mal 2: 7.–8. desember 2026 (#97). Jeg leste hver forklaring sammen med tallene KI-en fikk i prompten.

## Kriterier

| Nr | Kriterium | Fra |
|---|---|---|
| K1 | Tallene i teksten finnes i dataene, og ingen nye tall er regnet ut | FR-21 |
| K2 | Ingen årsaker (vær, vaksiner, ferier, tiltak), ingen spådom og ingen helseråd | FR-21 |
| K3 | En person uten medisinsk bakgrunn forstår ordene, og fagord er forklart | FR-21 |
| K4 | Med varsel: teksten sier at tallene er usikre, og hvorfor. Uten varsel: teksten påstår ikke usikkerhet | FR-21, SM-3 |
| K5 | Bare mal 2: sammenligner samme uke i sesongen, sier hvilken sesong som er høyest nå, og følger regelen om retning | FR-23 |

## Resultat

| Nr | Mal | Utvalg | Varsel | K1 | K2 | K3 | K4 | K5 | Består | Merknad |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Influensa 2024/2025, alle | R5 | ja | ja | ja | ja | – | ja | «Vær forsiktig» er for uformelt. Bruk heller ord som oppgang og nedgang |
| 2 | 1 | Influensa 2025/2026, alle | Ingen | ja | ja | ja | ja | – | ja | |
| 3 | 1 | Influensa 2025/2026, 0–4 år | Ingen | ja | ja | ja | ja | – | ja | |
| 4 | 1 | RSV 2024/2025, alle | R5 | ja | ja | ja | ja | – | ja | «0,0 %» i uke 41 selv om det var 6 positive: skriv nøyaktig antall, og «ingen påvist» bare når det er 0. RSV er ikke forklart, men godtatt fordi det er navnet på sykdommen. «Vær forsiktig» er for uformelt |
| 5 | 1 | RSV 2025/2026, alle | Ingen | ja | ja | ja | ja | – | ja | Kan bruke ordet «nedgang» |
| 6 | 1 | RSV 2026/2027, alle | Ingen | ja | ja | ja | ja | – | ja | I stedet for «lav»: beskriv om andelen går opp, ned eller holder seg stabil |
| 7 | 1 | RSV 2026/2027, 80+ år | R1 | ja | ja | ja | ja | – | ja | «Tallene er usikre … fordi …» passer her |
| 8 | 1 | SARS-CoV-2 2024/2025, alle | R5 | ja | ja | ja | ja | – | ja | SARS-CoV-2 forklares som «viruset som gir covid-19», greit. «Vær forsiktig» er for uformelt |
| 9 | 1 | SARS-CoV-2 2025/2026, alle | Ingen | ja | ja | nei | ja | – | nei | Setningen «lå mellom 3,3 % og 4,3 % fra uke 47 til uke 8, med en liten økning i uke 4 til 7» har for mange tall og uker i én setning |
| 10 | 1 | SARS-CoV-2 2026/2027, alle | Ingen | ja | ja | ja | ja | – | ja | |
| 11 | 2 | RSV 2026/2027 mot 2025/2026, alle | Ingen | ja | ja | ja | ja | ja | ja | Sier riktig at det ikke kan sies ennå om toppen kommer tidligere eller senere |
| 12 | 2 | SARS-CoV-2 2026/2027 mot 2025/2026, alle | Ingen | ja | ja | ja | ja | ja | ja | Sier at toppen kom «senere» selv om sesongen ikke er ferdig. Bør heller si at det ikke kan sies ennå, som i tekst 11 |
| 13 | 2 | Influensa 2026/2027 mot 2025/2026, alle | Ingen | ja | ja | ja | ja | ja | ja | Sjekket mot egen nedlasting fra FHI (sist oppdatert 3.12.2026). Retning beskrives først etter uke 47 |

## Oppsummering

12 av 13 forklaringer består. Tekst 9 består ikke fordi én setning er for vanskelig å følge. Ingen forklaring har feil tall, gjetter på årsaker, spår eller gir råd, og alle sier riktig om tallene er usikre. Merknadene handler om ordvalg og tydelighet.

## Hva jeg vil endre i promptene

1. «Vær forsiktig» byttes med en tydeligere formulering: tallene er usikre, og hvorfor (tekst 1, 4 og 8).
2. Når andelen avrundes til 0,0 %, men det finnes positive, skal teksten si det nøyaktige antallet. «Ingen påvist» brukes bare når det er 0 positive (tekst 4).
3. I stedet for å kalle andelen «lav» eller «svært lav» skal teksten beskrive bevegelsen: oppgang, nedgang eller stabil (tekst 1, 5, 6 og 7). Stabil betyr under 0,5 prosentpoeng endring fra uka før. Grensen er hentet fra CDC (FluView, «U.S. Influenza Surveillance: Purpose and Methods»), der den er satt ut fra svingningene i perioder med lite influensa.
4. Korte setninger med få tall i hver, så teksten er lett å følge (tekst 9).
5. Mal 2: når sesongen ikke er ferdig, skal teksten si at det ikke kan sies ennå om toppen kommer tidligere eller senere (tekst 12).

Forklaringene skal ikke rettes for hånd. Reglene endres i prompten, forklaringene lages på nytt, og jeg vurderer dem igjen.

## Funn i FHIs data under vurderingen

Uke 18 og uke 19 i 2025 har nøyaktig like tall hos FHI for alle tre virusene i sesongen 2024/2025 (influensa 7 090 testede og 278 positive, RSV 6 727 og 258, SARS-CoV-2 7 061 og 142). Det ser ut som en kopifeil hos FHI. Det påvirker ikke vurderingen av KI-forklaringene. Ført inn i `fasit-inn/skjema.md` (#99).
