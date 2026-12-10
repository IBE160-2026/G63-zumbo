# SM-4: ny runde med KI-forklaringene

*10. desember 2026. Laget av Claude Code via abonnementet (Claude Opus 5.5), uten API-nøkkel. Irene vurderer forklaringene på nytt.*

Promptene for mal 1, 2 og 3 har fått de fem endringene i [`sm4-vurdering.md`](sm4-vurdering.md), der de passer:

| Nr | Endring | Mal 1 | Mal 2 | Mal 3 |
|---|---|---|---|---|
| 1 | Ikke «vær forsiktig», men «Tallene er usikre fordi …» | ja | ja | ja |
| 2 | Nøyaktig antall positive når andelen er 0,0 %. «Ingen påvist» bare ved 0 positive | ja | ja | ja |
| 3 | Ikke «lav» eller «høy», men oppgang, nedgang eller stabil. Stabil er under 0,5 prosentpoeng fra uka før (CDC FluView, Purpose and Methods) | ja | ja, regelen om retning går foran | nei, mal 3 viser ikke utvikling uke for uke |
| 4 | Korte setninger med høyst to tall i hver | ja | ja | ja |
| 5 | Når sesongen ikke er ferdig: det kan ikke sies ennå om toppen kommer tidligere eller senere | – | ja | – |

Endring 1, 2 og 4 står i den felles lista «Regler», som er lik i alle tre promptene. Endring 3 står under «Slik skal forklaringen være» i mal 1 og mal 2, og endring 5 står blant reglene for sammenligningen i mal 2. Tallet for endringen fra uka før skal ikke skrives i teksten, så det kommer ingen nye tall (K1).

Alle forklaringene er laget på nytt: 10 for mal 1, 3 for mal 2 og 2 for mal 3. Promptene er laget med appens egen kode (`scripts/lag_ki_prompter*.py`), og testene sjekker at de er lik dem appen lager. Hvert tall i de nye svarene er sjekket mot dataene i prompten, både maskinelt og for hånd. Ordene oppgang, nedgang og stabil er sjekket mot endringen fra uke til uke.

Nummereringen 1–13 er den samme som i vurderingen. 14 og 15 er mal 3, som ikke var med i vurderingen.

## 1. Mal 1: Influensa 2024/2025, alle (R5)

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for influensa i sesongen 2024/2025 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lavest i uke 40, med 0,4 %. Den gikk opp nesten hver uke gjennom høsten og vinteren og var høyest i uke 8, med 34,6 %. Etter det gikk den ned igjen, til 2,6 % i uke 20.<br><br>Vær forsiktig når du sammenligner ukene. Fra 1. mars 2025 er alle norske laboratorier med i tallene, så tallene før og etter den datoen kan ikke sammenlignes direkte. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,4 % i uke 40. Fra uke 47 var det oppgang nesten hver uke. Andelen var høyest i uke 8, med 34,6 %. Etter uke 8 var det nedgang fram til uke 18. I uke 18 og 19 var andelen den samme. I uke 20 var den 2,6 %.<br><br>Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte. |

Endret: «Vær forsiktig» er byttet med «Tallene er usikre fordi …». Bevegelsen er beskrevet med oppgang, nedgang og stabil.

## 2. Mal 1: Influensa 2025/2026, alle

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for influensa i sesongen 2025/2026 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen gikk raskt opp gjennom høsten, fra 0,9 % i uke 40 til det høyeste i uke 51, med 28,8 %. Etter det gikk den ned. Fra uke 2 til uke 8 holdt den seg nokså jevn, mellom 15,1 % og 17,2 %. Så falt den videre utover våren. Den laveste andelen var i uke 20, med 0,8 %. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,9 % i uke 40. Deretter var det oppgang nesten hver uke fram til uke 50. Andelen var høyest i uke 51, med 28,8 %. Etter uke 51 var det nedgang fram til uke 2.<br><br>Fra uke 2 til uke 8 var andelen dels stabil, med noen små oppganger og nedganger. Fra uke 9 var det nedgang igjen. Fra uke 16 til uke 20 var andelen stabil. I uke 20 var den 0,8 %. |

Endret: Bevegelsen er beskrevet med oppgang, nedgang og stabil. Uke 41 til 42 (1,6 % til 2,0 %) er stabil, derfor «nesten hver uke».

## 3. Mal 1: Influensa 2025/2026, 0–4 år

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for influensa blant barn fra 0 til 4 år i sesongen 2025/2026. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lav i starten, 0,6 % i uke 40, og steg kraftig fra uke 44 til uke 51. Den var høyest i uke 51, med 37,9 %. Etter det gikk andelen nedover, med noen små hopp opp igjen underveis. Fra uke 13 og ut sesongen lå den mellom 0,5 % og 1,9 %. Den laveste andelen var i uke 18, med 0,5 %. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder barn fra 0 til 4 år. I uke 40 var andelen 0,6 %. Fra uke 46 var det oppgang hver uke. Andelen var høyest i uke 51, med 37,9 %.<br><br>Etter uke 51 var det mest nedgang, med noen små oppganger underveis. Fra uke 17 til uke 20 var andelen stabil. I uke 20 var den 0,9 %. |

Endret: Bevegelsen er beskrevet med oppgang, nedgang og stabil.

## 4. Mal 1: RSV 2024/2025, alle (R5)

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for RSV i sesongen 2024/2025 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lavest i uke 41, med 0,0 %. Den gikk sakte opp gjennom høsten og vinteren og var høyest i uke 11, med 10,2 %. Fra uke 11 til uke 14 lå den mellom 9,5 % og 10,2 %. Etter det gikk den ned, til 3,2 % i uke 20.<br><br>Vær forsiktig når du sammenligner ukene. Fra 1. mars 2025 er alle norske laboratorier med i tallene, så tallene før og etter den datoen kan ikke sammenlignes direkte. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Fra uke 40 til uke 49 var andelen stabil fra uke til uke. I uke 41 står andelen som 0,0 %. Likevel var 6 prøver positive. Fra uke 50 var det oppgang i de fleste ukene. Andelen var høyest i uke 11, med 10,2 %. Fra uke 14 til uke 18 var det nedgang. Uke 18 og 19 har like tall. I uke 20 var andelen 3,2 %.<br><br>Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte. |

Endret: Uke 41 står som 0,0 %, men har 6 positive, og antallet står nå. «Vær forsiktig» er byttet.

## 5. Mal 1: RSV 2025/2026, alle

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for RSV i sesongen 2025/2026 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lavest i starten av sesongen, med 0,2 % i uke 40, 41 og 42. Den gikk opp nesten hver uke gjennom høsten og vinteren og var høyest i uke 10, med 16,7 %. Etter det gikk den ned hver uke, til 2,3 % i uke 20. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. I uke 40 var andelen 0,2 %. Fram til uke 48 var den stabil fra uke til uke. Fra uke 49 var det mest oppgang. Oppgangen fortsatte etter nyttår, med en liten nedgang i uke 2. Andelen var høyest i uke 10, med 16,7 %.<br><br>Fra uke 11 til uke 18 var det nedgang hver uke. I uke 19 og 20 var andelen stabil. I uke 20 var den 2,3 %. |

Endret: Bruker «nedgang» og «stabil».

## 6. Mal 1: RSV 2026/2027, alle

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for RSV i sesongen 2026/2027 for alle aldersgrupper, fra uke 40 til uke 46. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lav hele perioden. Den var lavest i uke 40 til 43, med 0,1 %. Deretter gikk den litt opp, til 0,2 % i uke 44 og 0,3 % i uke 45 og 46, som er de høyeste ukene så langt. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder RSV fra uke 40 til uke 46 i sesongen som pågår. Andelen var stabil fra uke til uke i hele perioden. I uke 40 var andelen 0,1 %. I uke 46 var den 0,3 %. I uke 40 var 7 prøver positive. I uke 46 var 18 prøver positive. |

Endret: «Lav» er byttet med «stabil fra uke til uke».

## 7. Mal 1: RSV 2026/2027, 80+ år (R1)

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for RSV blant personer som er 80 år eller eldre, i sesongen 2026/2027, fra uke 40 til uke 46. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var svært lav hele perioden. Den var høyest i uke 41, med 0,3 %, og lavest i uke 43 og 44, med 0,0 %, da ingen prøver var positive. De andre ukene var den 0,1 %.<br><br>Tallene er usikre. Utvalget har bare 6 positive prøver, og det trengs minst 20 for et sikkert tall. Små endringer kan derfor se store ut. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder personer som er 80 år eller eldre. Andelen var stabil fra uke til uke, mellom 0,0 % og 0,3 %. I uke 43 og 44 var det ingen påvist. I de andre ukene var det 1 eller 2 positive prøver.<br><br>Tallene er usikre fordi det bare er 6 positive prøver i utvalget. Det trengs minst 20 for et sikkert tall. Med så få positive kan én prøve mer eller mindre endre andelen mye. |

Endret: «Tallene er usikre fordi …». «Ingen påvist» brukes bare om uke 43 og 44, som har 0 positive.

## 8. Mal 1: SARS-CoV-2 2024/2025, alle (R5)

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for SARS-CoV-2, viruset som gir covid-19, i sesongen 2024/2025 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var høyest i starten av sesongen, med 7,6 % i uke 41. Deretter gikk den sakte ned gjennom høsten og vinteren og var lavest i uke 10, med 0,9 %. Etter det gikk den litt opp igjen, til 2,2 % i uke 20.<br><br>Vær forsiktig når du sammenligner ukene. Fra 1. mars 2025 er alle norske laboratorier med i tallene, så tallene før og etter den datoen kan ikke sammenlignes direkte. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Andelen var høyest i uke 41, med 7,6 %. I uke 42 var det en nedgang. Fra uke 43 til uke 52 var andelen stabil fra uke til uke. Etter nyttår var det nedgang i flere uker. Fra uke 8 til uke 17 var andelen stabil igjen. I uke 18 var det en oppgang. Uke 18 og 19 har like tall. I uke 20 var andelen 2,2 %.<br><br>Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte. |

Endret: «Vær forsiktig» er byttet. Bevegelsen er beskrevet med oppgang, nedgang og stabil.

## 9. Mal 1: SARS-CoV-2 2025/2026, alle (besto ikke)

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for SARS-CoV-2, viruset som gir covid-19, i sesongen 2025/2026 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var høyest i uke 40, med 6,6 %. Den gikk ned gjennom høsten og lå mellom 3,3 % og 4,3 % fra uke 47 til uke 8, med en liten økning i uke 4 til 7. Etter det falt den videre utover våren og var lavest i uke 19 og 20, med 0,3 %. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Andelen var høyest i uke 40, med 6,6 %. Fram til uke 49 var det nedgang i noen uker og stabilt i andre. Fra uke 50 til uke 3 var andelen stabil.<br><br>I uke 4 var det en oppgang. Fram til uke 7 var andelen stabil igjen. Fra uke 8 til uke 11 var det nedgang. Etter det var andelen stort sett stabil. Den var lavest de to siste ukene. Da var den 0,3 %. |

Endret: Korte setninger med høyst to tall i hver. Setningen med «mellom 3,3 % og 4,3 % fra uke 47 til uke 8» er borte.

## 10. Mal 1: SARS-CoV-2 2026/2027, alle

| Gammelt svar | Nytt svar |
|---|---|
| Tallene viser andel positive for SARS-CoV-2, viruset som gir covid-19, i sesongen 2026/2027 for alle aldersgrupper, fra uke 40 til uke 46. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen har gått opp hver uke i perioden. Den var lavest i uke 40, med 2,3 %, og høyest i uke 46, med 6,7 %. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Tallene gjelder uke 40 til uke 46 i sesongen som pågår. I uke 40 var andelen 2,3 %. Fram til uke 42 var den stabil. Fra uke 43 var det mest oppgang. I uke 46 var andelen 6,7 %. Det er den høyeste andelen så langt. |

Endret: Bevegelsen er beskrevet med oppgang og stabil.

## 11. Mal 2: RSV 2026/2027 mot 2025/2026, alle

| Gammelt svar | Nytt svar |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. For RSV er andelen lav så langt i sesongen 2026/2027. Den var 0,1 % i uke 40 til 43, og gikk opp til 0,3 % i uke 45 og 46.<br><br>I de samme ukene i forrige sesong, 2025/2026, var andelen høyere: 0,6 % i uke 45 og 0,9 % i uke 46. Forrige sesong ligger altså høyest nå. Forrige sesong hadde sin høyeste andel i uke 10, med 16,7 %. Denne sesongen har bare tall til og med uke 46, så det kan ikke sies ennå om toppen kommer tidligere eller senere. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Denne sesongen er 2026/2027, og forrige sesong er 2025/2026. Teksten sammenligner samme uke i sesongen. I hver uke så langt ligger denne sesongen under forrige. I uke 46 er andelen 0,3 % denne sesongen. I samme uke forrige sesong var den 0,9 %.<br><br>Denne sesongen har andelen vært stabil fra uke til uke. Forrige sesong var andelen høyest i uke 10, med 16,7 %. Denne sesongen er ikke ferdig. Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere. |

Endret: Sier fortsatt at det ikke kan sies ennå om toppen kommer tidligere eller senere.

## 12. Mal 2: SARS-CoV-2 2026/2027 mot 2025/2026, alle

| Gammelt svar | Nytt svar |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. For SARS-CoV-2 har andelen gått opp i sesongen 2026/2027, fra 2,3 % i uke 40 til 6,7 % i uke 46.<br><br>I forrige sesong, 2025/2026, gikk andelen ned i de samme ukene, fra 6,6 % i uke 40 til 4,3 % i uke 46. Denne sesongen ligger altså høyest nå. Forrige sesong hadde sin høyeste andel allerede i uke 40, med 6,6 %. Denne sesongen er høyest så langt i uke 46, altså senere enn forrige sesong, men sesongen er ikke ferdig. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Denne sesongen er 2026/2027, og forrige sesong er 2025/2026. Teksten sammenligner samme uke i sesongen. Fra uke 40 til uke 45 lå denne sesongen under forrige. I uke 46 ligger denne sesongen høyest. Da er andelen 6,7 % denne sesongen, mot 4,3 % forrige sesong.<br><br>Denne sesongen har det vært mest oppgang siden uke 43. Forrige sesong var andelen høyest i uke 40, med 6,6 %. Denne sesongen er ikke ferdig. Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere. |

Endret: Sier ikke lenger at toppen kom «senere», men at det ikke kan sies ennå (endring 5).

## 13. Mal 2: Influensa 2026/2027 mot 2025/2026, alle

| Gammelt svar | Nytt svar |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. I sesongen 2026/2027 har andelen for influensa gått opp hver uke, fra 2,5 % i uke 40 til 14,8 % i uke 48. Fra uke 40 til uke 47 lå andelen høyere enn i samme uke i sesongen 2025/2026. I uke 48 er det motsatt: 14,8 % nå mot 16,3 % i forrige sesong, så forrige sesong ligger høyest i den uka.<br><br>Det høyeste så langt i sesongen 2026/2027 er 14,8 % i uke 48. I sesongen 2025/2026 kom toppen i uke 51, med 28,8 %. Sesongen 2026/2027 pågår, så det er for tidlig å si om toppen kommer tidligere eller senere. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Denne sesongen er 2026/2027, og forrige sesong er 2025/2026. Teksten sammenligner samme uke i sesongen. Fra uke 40 til uke 47 lå denne sesongen over forrige. I uke 48 ligger forrige sesong høyest. Da er andelen 14,8 % denne sesongen, mot 16,3 % forrige sesong.<br><br>Denne sesongen har det vært oppgang hver uke siden uke 43. Forrige sesong var andelen høyest i uke 51, med 28,8 %. Denne sesongen er ikke ferdig. Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere. |

Endret: Oppgang hver uke siden uke 43. Sier at det ikke kan sies ennå om toppen kommer tidligere eller senere (endring 5).

## 14. Mal 3: Influensa 2026/2027, aldersgruppene

| Gammelt svar | Nytt svar |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder influensa i uke 45–48, samlet for de fire ukene. Gruppen 5–14 år har høyest andel, med 16,7 %. Deretter kommer 30–64 år med 10,9 % og 65–79 år med 10,8 %. 0–4 år har 9,4 % og 80+ år har 8,4 %. Lavest andel har 15–29 år, med 7,5 %.<br><br>Gruppen 5–14 år har færrest tester, 1 136 i sum, og 30–64 år har flest, 11 978 i sum. Samme person kan være testet i flere av ukene, så tallene er ikke antall personer. Ingen kontrollregler slo inn for disse tallene. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder influensa i uke 45–48, samlet for hver aldersgruppe. Gruppen 5–14 år har høyest andel, med 16,7 %. Deretter kommer 30–64 år, med 10,9 %. Gruppen 65–79 år har 10,8 %. Gruppen 0–4 år har 9,4 %. Gruppen 80+ år har 8,4 %. Lavest andel har 15–29 år, med 7,5 %.<br><br>Testene er summen over fire uker, ikke antall personer. Samme person kan være testet i flere av ukene. Ingen kontrollregler slo inn for disse tallene. |

Endret: Én gruppe per setning. Mal 3 var ikke med i vurderingen.

## 15. Mal 3: RSV 2026/2027, aldersgruppene (R1 for fem grupper)

| Gammelt svar | Nytt svar |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. For RSV i uke 45–48 har gruppen 0–4 år høyest andel, med 2,2 %. De andre gruppene ligger lavere: 5–14 år har 0,3 %, 15–29 år har 0,2 %, og 30–64 år, 65–79 år og 80+ år har 0,1 %.<br><br>Tallene for 5–14 år, 15–29 år, 30–64 år, 65–79 år og 80+ år er usikre. Hver av disse gruppene har færre enn 20 positive prøver i perioden, fra 3 til 17. Med så få positive prøver kan andelen bli tilfeldig. Testene er summen over fire uker, ikke antall personer. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder RSV i uke 45–48, samlet for hver aldersgruppe. Gruppen 0–4 år har høyest andel, med 2,2 %. Gruppen 5–14 år har 0,3 %. Gruppen 15–29 år har 0,2 %. Gruppene 30–64 år, 65–79 år og 80+ år har 0,1 %.<br><br>Tallene er usikre for alle gruppene unntatt 0–4 år. Det er fordi hver av dem har færre enn 20 positive prøver. Med så få positive kan andelen bli tilfeldig. Testene er summen over fire uker, ikke antall personer. |

Endret: Kortere setninger. «Tallene er usikre … fordi …». Mal 3 var ikke med i vurderingen.
