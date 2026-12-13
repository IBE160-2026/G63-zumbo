# SM-4: ny runde med KI-forklaringene

*10. desember 2026: promptene endret og forklaringene laget på nytt av Claude Opus 5.5. 12. desember 2026: Opus-svarene merket «laget i samtale, ikke gyldig», og alle 15 laget på nytt med Claude Haiku 5.5 (Irenes beslutning etter SM-4). Irene vurderer Haiku-svarene.*

## Hvem skrev forklaringene

| Tekst | Mal | Første runde | Ny runde, 10. desember | Ny runde, 12. desember |
|---|---|---|---|---|
| 1–10 | 1 | Opus 5.5, 1. desember | Opus 5.5, laget i samtale, ikke gyldig | Haiku 5.5, egen agent |
| 11–12 | 2 | Opus 5.5, 7. desember | Opus 5.5, laget i samtale, ikke gyldig | Haiku 5.5, egen agent |
| 13 | 2 | Opus 5.5, 8. desember | Opus 5.5, laget i samtale, ikke gyldig | Haiku 5.5, egen agent |
| 14–15 | 3 | Opus 5.5, 8. desember | Opus 5.5, laget i samtale, ikke gyldig | Haiku 5.5, egen agent |

Opus 5.5 er `claude-opus-5-5` i Claude Code, via abonnementet. Alle Opus-svarene ble skrevet i den samme lange samtalen som resten av arbeidet. Svarene fra 10. desember ble skrevet etter at Irenes vurdering, merknadene til hver tekst og en egen gjennomgang av endringene uke for uke var en del av samtalen. De er derfor ikke en ren kjøring av prompten, og de er merket «laget i samtale, ikke gyldig» i filene. De er ikke slettet.

Det er Haiku-svarene som vurderes. Appen bruker Haiku (`claude-haiku-5-5`) via API-et når det finnes en nøkkel, og det er den sensor tester med.

## Slik ble Haiku-svarene laget

- Hver av de 15 promptene ble lagt i en egen fil, uten svar, vurdering eller merknader. Promptene er de samme som i `backend/tests/fixtures/ki/{testsett,mal2,mal3}/`, laget av appens egen kode.
- For hver prompt ble det startet en egen agent i Claude Code med `model: haiku`, uten noe fra samtalen. Agenten fikk bare denne beskjeden: «Fila …/NN.md inneholder en oppgave. Les bare den fila, og gjør det den ber om. Ikke les andre filer. Svaret ditt skal være bare teksten oppgaven ber om.» Hver agent brukte ett verktøykall: å lese fila.
- Svaret ble lagret slik agenten skrev det, uten retting, i `backend/tests/fixtures/ki/haiku/`.
- **Forbehold:** Agenten er ikke et API-kall. Den har sin egen systemprompt og egne innstillinger fra Claude Code, og prompten kom fra en fil i stedet for som melding. Svarene kan derfor være litt annerledes enn det appen får fra API-et med den samme prompten.
- `test_ki_haiku.py` sjekker at det er 15 svar, at de har høyst 120 ord, og at hvert tall i svarene står i prompten. Ingen av svarene har tall som ikke står i prompten.

## Tekst 2: satt tilbake slik modellen skrev den

Opus-svaret til tekst 2 ble rettet for hånd 10. desember: «oppgang hver uke fram til uke 50» ble endret til «oppgang nesten hver uke fram til uke 50». Rettingen er tatt bort, og teksten står nå slik modellen skrev den. Teksten er gjenopprettet fra et notat om rettingen fra samme økt, der det står at bare ordet «nesten» ble lagt til. Den er ikke sjekket mot originalen, fordi den opprinnelige samtaleloggen ligger utenfor arbeidsmappen.

**Funn:** Teksten bryter regelen om stabil. Fra uke 41 til uke 42 gikk andelen fra 1,6 % til 2,0 %. Det er 0,4 prosentpoeng, altså stabil etter regelen (under 0,5 prosentpoeng), men teksten kaller hele perioden fra uke 40 til uke 50 oppgang hver uke. Haiku-svaret til tekst 2 har det samme bruddet: «Andelen gikk opp fra uke 40 til uke 50.»

## Tekst 4 og 12: slik modellen skrev dem

Opus-svarene til tekst 4 og 12 står i tabellene under slik de ble skrevet 10. desember. De ble skrevet én gang og ikke endret etterpå.

- **Tekst 12:** Det nye ordvalget («Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere») følger regel 5 i den nye prompten. Men da svaret ble skrevet, var også Irenes merknad til tekst 12 en del av samtalen. Det går derfor ikke an å si om endringen kom fra prompten eller fra merknaden. Ingen hånd har rettet teksten. Haiku-svaret, som er laget uten merknaden, sier det samme: «Sesongen er ikke ferdig, så det kan ikke sies ennå om toppen kommer tidligere eller senere.» Det tyder på at regelen i prompten er nok.
- **Tekst 4:** Det samme forbeholdet gjelder: merknaden om 0,0 % og 6 positive var en del av samtalen. Haiku-svaret, uten merknaden, skriver også at uke 41 har 0,0 %, men 6 positive prøver.

## De fem endringene i promptene

Promptene for mal 1, 2 og 3 har fått de fem endringene i [`sm4-vurdering.md`](sm4-vurdering.md), der de passer:

| Nr | Endring | Mal 1 | Mal 2 | Mal 3 |
|---|---|---|---|---|
| 1 | Ikke «vær forsiktig», men «Tallene er usikre fordi …» | ja | ja | ja |
| 2 | Nøyaktig antall positive når andelen er 0,0 %. «Ingen påvist» bare ved 0 positive | ja | ja | ja |
| 3 | Ikke «lav» eller «høy», men oppgang, nedgang eller stabil. Stabil er under 0,5 prosentpoeng fra uka før (CDC FluView, Purpose and Methods) | ja | ja, regelen om retning går foran | nei, mal 3 viser ikke utvikling uke for uke |
| 4 | Korte setninger med høyst to tall i hver | ja | ja | ja |
| 5 | Når sesongen ikke er ferdig: det kan ikke sies ennå om toppen kommer tidligere eller senere | – | ja | – |

Endring 1, 2 og 4 står i den felles lista «Regler», som er lik i alle tre promptene. Endring 3 står under «Slik skal forklaringen være» i mal 1 og mal 2, og endring 5 står blant reglene for sammenligningen i mal 2. Tallet for endringen fra uka før skal ikke skrives i teksten, så det kommer ingen nye tall (K1).

## Hvorfor endring 3 ikke gjelder mal 3

Mal 3 viser én samlet andel per aldersgruppe for de 4 siste ukene med tall, ikke utvikling uke for uke. Det finnes derfor ingen «uka før» å regne oppgang, nedgang eller stabil fra. Regelen ville bare gitt tekst om bevegelse som ikke vises på siden. Irene godkjente 12. desember 2026 at endring 3 utelates for mal 3. Det står i FR-21 og FR-33 i PRD-en.

## Funn etter vurdering av Haiku-svarene

*Irenes beslutning 12. desember 2026 (natt): Funnene godtas som de er. Det blir ingen ny runde, og verken prompten eller Haiku-svarene endres.*

1. **Tekst 2 (mal 1, influensa 2025/2026):** «Andelen gikk opp fra uke 40 til uke 50» bryter regel 3. Uke 42 var stabil: 1,6 % til 2,0 %, altså 0,4 prosentpoeng. Opus-teksten har samme feil.
2. **Tekst 3 (mal 1, influensa 0–4 år):** «Fra uke 14 til uke 20 var andelen stabil». Uke 16 var oppgang: 1,2 % til 1,9 %, altså 0,7 prosentpoeng. Det bryter regel 3.
3. **Tekst 9 (mal 1, SARS-CoV-2 2025/2026):** «Fra uke 14 og ut perioden var andelen stabil». Uke 14 gikk ned: 1,5 % til 1,0 %, altså 0,5 prosentpoeng, og det er ikke under 0,5. Det bryter regel 3.
4. **Tekst 8:** «Andelen var stabil i de første ukene» skjuler nedgangen i uke 42, fra 7,6 % til 6,6 %. Det vurderes som uklart, ikke som brudd.
5. **Ordvalget:** Haiku bruker «gikk opp», «gikk ned» og «steg» i stedet for oppgang og nedgang i flere tekster, blant annet 2, 3, 5, 8, 9, 10 og 13. Dette registreres som et funn om regel 3.
6. **Tekst 10** nevner ikke SARS-CoV-2 som navn. Det registreres.

Prompten for mal 1 ble endret i denne runden. Funn 1–3 viser at regel 3 ikke var nok. Dette er grunnlaget for en eventuell ny runde, og den er ikke gjort.

## Forklaringene side om side

Nummereringen 1–13 er den samme som i vurderingen. 14 og 15 er mal 3, som ikke var med i vurderingen. Første runde står under hver tabell.

## 1. Mal 1: Influensa 2024/2025, alle (R5)

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,4 % i uke 40. Fra uke 47 var det oppgang nesten hver uke. Andelen var høyest i uke 8, med 34,6 %. Etter uke 8 var det nedgang fram til uke 18. I uke 18 og 19 var andelen den samme. I uke 20 var den 2,6 %.<br><br>Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte. | Andel positive viser hvor mange prosent av de testede som hadde en positiv prøve. Tester er personer som ble testet den uka. Tallene er usikre fordi ikke alle laboratorier var med før 1. mars 2025, og tall før og etter kan derfor ikke sammenlignes direkte.<br><br>Andelen gikk stort sett opp fra uke 40 til uke 8. Den var stabil i noen uker, for eksempel uke 43 til 44. Den høyeste andelen var i uke 8, med 34,6 prosent. Fra uke 9 gikk andelen stort sett ned. Den var stabil fra uke 18 til 19. Lavest var andelen i uke 40, med 0,4 prosent. |

Haiku: 103 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for influensa i sesongen 2024/2025 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lavest i uke 40, med 0,4 %. Den gikk opp nesten hver uke gjennom høsten og vinteren og var høyest i uke 8, med 34,6 %. Etter det gikk den ned igjen, til 2,6 % i uke 20.<br><br>Vær forsiktig når du sammenligner ukene. Fra 1. mars 2025 er alle norske laboratorier med i tallene, så tallene før og etter den datoen kan ikke sammenlignes direkte.

</details>

## 2. Mal 1: Influensa 2025/2026, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,9 % i uke 40. Deretter var det oppgang hver uke fram til uke 50. Andelen var høyest i uke 51, med 28,8 %. Etter uke 51 var det nedgang fram til uke 2.<br><br>Fra uke 2 til uke 8 var andelen dels stabil, med noen små oppganger og nedganger. Fra uke 9 var det nedgang igjen. Fra uke 16 til uke 20 var andelen stabil. I uke 20 var den 0,8 %. | Tallene viser andelen positive for influensa, uke for uke. Andelen positive er hvor mange prosent av de testede som fikk en positiv prøve, altså en prøve som viste influensa. De testede er personer som ble testet den uka.<br><br>Andelen gikk opp fra uke 40 til uke 50. Den var stabil fra uke 50 til uke 51. Den største andelen var i uke 51, med 28,8 %. Fra uke 52 gikk andelen ned. Den gikk ned i de fleste ukene fram til uke 16. Uke 3 og 4 var stabile. I uke 5 gikk andelen opp igjen. Fra uke 17 til uke 20 var andelen stabil. Den minste andelen var i uke 20, med 0,8 %. |

Haiku: 115 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for influensa i sesongen 2025/2026 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen gikk raskt opp gjennom høsten, fra 0,9 % i uke 40 til det høyeste i uke 51, med 28,8 %. Etter det gikk den ned. Fra uke 2 til uke 8 holdt den seg nokså jevn, mellom 15,1 % og 17,2 %. Så falt den videre utover våren. Den laveste andelen var i uke 20, med 0,8 %.

</details>

## 3. Mal 1: Influensa 2025/2026, 0–4 år

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder barn fra 0 til 4 år. I uke 40 var andelen 0,6 %. Fra uke 46 var det oppgang hver uke. Andelen var høyest i uke 51, med 37,9 %.<br><br>Etter uke 51 var det mest nedgang, med noen små oppganger underveis. Fra uke 17 til uke 20 var andelen stabil. I uke 20 var den 0,9 %. | Tallene viser hvor mange prosent av de testede personene i alderen 0–4 år som fikk en positiv prøve for influensa. Andelen steg i starten og var deretter stabil en kort stund. Så steg den kraftig fram til uke 51, med ett lite fall i uke 45. Størst andel var i uke 51, med 37,9 prosent.<br><br>Deretter gikk andelen ned, med flere små oppganger på veien. Fra uke 14 til uke 20 var andelen stabil, med små bevegelser opp og ned. Minst andel var i uke 18, med 0,5 prosent. |

Haiku: 89 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for influensa blant barn fra 0 til 4 år i sesongen 2025/2026. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lav i starten, 0,6 % i uke 40, og steg kraftig fra uke 44 til uke 51. Den var høyest i uke 51, med 37,9 %. Etter det gikk andelen nedover, med noen små hopp opp igjen underveis. Fra uke 13 og ut sesongen lå den mellom 0,5 % og 1,9 %. Den laveste andelen var i uke 18, med 0,5 %.

</details>

## 4. Mal 1: RSV 2024/2025, alle (R5)

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Fra uke 40 til uke 49 var andelen stabil fra uke til uke. I uke 41 står andelen som 0,0 %. Likevel var 6 prøver positive. Fra uke 50 var det oppgang i de fleste ukene. Andelen var høyest i uke 11, med 10,2 %. Fra uke 14 til uke 18 var det nedgang. Uke 18 og 19 har like tall. I uke 20 var andelen 3,2 %.<br><br>Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte. | Tallene er usikre fordi fra 1. mars 2025 er alle norske laboratorier med i tallene. Derfor kan tallene før og etter den datoen ikke sammenlignes direkte. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve den uka. Andelen var stabil fra uke 40 til uke 49. Fra uke 50 gikk den i hovedsak opp. Den var størst i uke 11, med 10,2 %. Fra uke 15 gikk andelen ned igjen. Den var 3,2 % i uke 20.<br><br>Den minste andelen var i uke 41, med 0,0 %. Men det var likevel 6 positive prøver den uka. |

Haiku: 101 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for RSV i sesongen 2024/2025 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lavest i uke 41, med 0,0 %. Den gikk sakte opp gjennom høsten og vinteren og var høyest i uke 11, med 10,2 %. Fra uke 11 til uke 14 lå den mellom 9,5 % og 10,2 %. Etter det gikk den ned, til 3,2 % i uke 20.<br><br>Vær forsiktig når du sammenligner ukene. Fra 1. mars 2025 er alle norske laboratorier med i tallene, så tallene før og etter den datoen kan ikke sammenlignes direkte.

</details>

## 5. Mal 1: RSV 2025/2026, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. I uke 40 var andelen 0,2 %. Fram til uke 48 var den stabil fra uke til uke. Fra uke 49 var det mest oppgang. Oppgangen fortsatte etter nyttår, med en liten nedgang i uke 2. Andelen var høyest i uke 10, med 16,7 %.<br><br>Fra uke 11 til uke 18 var det nedgang hver uke. I uke 19 og 20 var andelen stabil. I uke 20 var den 2,3 %. | Tallene viser RSV i sesongen 2025/2026 for alle aldersgrupper. Andelen er hvor mange prosent av de testede som hadde en positiv prøve.<br><br>Andelen var stabil fra uke 40 til 42. Den var 0,2 % i alle tre ukene. Senere gikk andelen mest opp, med en nedgang i uke 2, helt til uke 10. Den største andelen var i uke 10, med 16,7 %. Fra uke 11 til uke 18 gikk andelen ned hver uke. Uke 19 og 20 var stabile. I uke 20 var andelen 2,3 %. |

Haiku: 87 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for RSV i sesongen 2025/2026 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lavest i starten av sesongen, med 0,2 % i uke 40, 41 og 42. Den gikk opp nesten hver uke gjennom høsten og vinteren og var høyest i uke 10, med 16,7 %. Etter det gikk den ned hver uke, til 2,3 % i uke 20.

</details>

## 6. Mal 1: RSV 2026/2027, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder RSV fra uke 40 til uke 46 i sesongen som pågår. Andelen var stabil fra uke til uke i hele perioden. I uke 40 var andelen 0,1 %. I uke 46 var den 0,3 %. I uke 40 var 7 prøver positive. I uke 46 var 18 prøver positive. | Tallene viser hvor mange prosent av de testede som hadde en positiv prøve, uke for uke. Andelen har vært stabil hele perioden.<br><br>De fire første ukene var andelen 0,1 %. Den var 0,2 % i uke 44. Høyest var andelen i uke 45 og 46. Der var den 0,3 %. Lavest var den i de fire første ukene. |

Haiku: 58 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for RSV i sesongen 2026/2027 for alle aldersgrupper, fra uke 40 til uke 46. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var lav hele perioden. Den var lavest i uke 40 til 43, med 0,1 %. Deretter gikk den litt opp, til 0,2 % i uke 44 og 0,3 % i uke 45 og 46, som er de høyeste ukene så langt.

</details>

## 7. Mal 1: RSV 2026/2027, 80+ år (R1)

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder personer som er 80 år eller eldre. Andelen var stabil fra uke til uke, mellom 0,0 % og 0,3 %. I uke 43 og 44 var det ingen påvist. I de andre ukene var det 1 eller 2 positive prøver.<br><br>Tallene er usikre fordi det bare er 6 positive prøver i utvalget. Det trengs minst 20 for et sikkert tall. Med så få positive kan én prøve mer eller mindre endre andelen mye. | Tallene viser RSV blant personer over 80 år, og RSV er et virus. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Fra uke 40 til uke 46 var andelen stabil gjennom hele perioden. Stabil betyr at andelen nesten ikke endret seg fra uken før. Andelen var størst i uke 41, med 0,3 prosent. Den var minst i uke 43 og 44. Der var andelen 0,0 prosent, og det var ingen påvist positive prøver.<br><br>Tallene er usikre fordi det bare er 6 positive prøver. Det trengs minst 20 for at tallene skal være sikre. |

Haiku: 99 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for RSV blant personer som er 80 år eller eldre, i sesongen 2026/2027, fra uke 40 til uke 46. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var svært lav hele perioden. Den var høyest i uke 41, med 0,3 %, og lavest i uke 43 og 44, med 0,0 %, da ingen prøver var positive. De andre ukene var den 0,1 %.<br><br>Tallene er usikre. Utvalget har bare 6 positive prøver, og det trengs minst 20 for et sikkert tall. Små endringer kan derfor se store ut.

</details>

## 8. Mal 1: SARS-CoV-2 2024/2025, alle (R5)

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Andelen var høyest i uke 41, med 7,6 %. I uke 42 var det en nedgang. Fra uke 43 til uke 52 var andelen stabil fra uke til uke. Etter nyttår var det nedgang i flere uker. Fra uke 8 til uke 17 var andelen stabil igjen. I uke 18 var det en oppgang. Uke 18 og 19 har like tall. I uke 20 var andelen 2,2 %.<br><br>Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte. | Tallene viser andel positive, altså hvor mange prosent av de testede som hadde en positiv prøve. Andelen var stabil i de første ukene, og den var høyest i uke 41 med 7,6 prosent. Andelen gikk deretter ned, og lavest var den i uke 10, med 0,9 prosent. Den steg igjen i uke 18, og har vært stabil siden.<br><br>Tallet for tester viser hvor mange personer som ble testet den uka. Tallene er usikre fordi alle norske laboratorier bare er med fra 1. mars 2025. Tall før og etter den datoen kan ikke sammenlignes direkte. |

Haiku: 94 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for SARS-CoV-2, viruset som gir covid-19, i sesongen 2024/2025 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var høyest i starten av sesongen, med 7,6 % i uke 41. Deretter gikk den sakte ned gjennom høsten og vinteren og var lavest i uke 10, med 0,9 %. Etter det gikk den litt opp igjen, til 2,2 % i uke 20.<br><br>Vær forsiktig når du sammenligner ukene. Fra 1. mars 2025 er alle norske laboratorier med i tallene, så tallene før og etter den datoen kan ikke sammenlignes direkte.

</details>

## 9. Mal 1: SARS-CoV-2 2025/2026, alle (besto ikke)

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Andelen var høyest i uke 40, med 6,6 %. Fram til uke 49 var det nedgang i noen uker og stabilt i andre. Fra uke 50 til uke 3 var andelen stabil.<br><br>I uke 4 var det en oppgang. Fram til uke 7 var andelen stabil igjen. Fra uke 8 til uke 11 var det nedgang. Etter det var andelen stort sett stabil. Den var lavest de to siste ukene. Da var den 0,3 %. | Tallene viser andel positive for koronaviruset SARS-CoV-2. Det betyr hvor mange prosent av de testede som hadde en positiv prøve. De testede er personer som ble testet den uken. Andelen var høyest i uke 40, med 6,6 prosent. Over perioden gikk andelen ned.<br><br>Andelen var stabil i de fleste ukene. Den gikk ned i uke 46. Den gikk også ned i uke 49. Fra uke 8 til uke 11 gikk den ned igjen. Det var oppgang i uke 4. Fra uke 14 og ut perioden var andelen stabil. Lavest var den i uke 19 og uke 20. Der var andelen 0,3 prosent. |

Haiku: 102 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for SARS-CoV-2, viruset som gir covid-19, i sesongen 2025/2026 for alle aldersgrupper. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen var høyest i uke 40, med 6,6 %. Den gikk ned gjennom høsten og lå mellom 3,3 % og 4,3 % fra uke 47 til uke 8, med en liten økning i uke 4 til 7. Etter det falt den videre utover våren og var lavest i uke 19 og 20, med 0,3 %.

</details>

## 10. Mal 1: SARS-CoV-2 2026/2027, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Tallene gjelder uke 40 til uke 46 i sesongen som pågår. I uke 40 var andelen 2,3 %. Fram til uke 42 var den stabil. Fra uke 43 var det mest oppgang. I uke 46 var andelen 6,7 %. Det er den høyeste andelen så langt. | Tallene viser andel positive for koronaviruset i hver uke. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. De testede er personer som ble testet den uka.<br><br>Fra uke 40 til uke 42 var andelen stabil. I uke 43 gikk andelen opp. I uke 44 var andelen stabil. I uke 45 og uke 46 gikk den opp igjen. Totalt sett gikk andelen opp fra uke 40 til uke 46. Høyest andel hadde uke 46, og lavest andel hadde uke 40. |

Haiku: 85 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Tallene viser andel positive for SARS-CoV-2, viruset som gir covid-19, i sesongen 2026/2027 for alle aldersgrupper, fra uke 40 til uke 46. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen har gått opp hver uke i perioden. Den var lavest i uke 40, med 2,3 %, og høyest i uke 46, med 6,7 %.

</details>

## 11. Mal 2: RSV 2026/2027 mot 2025/2026, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Denne sesongen er 2026/2027, og forrige sesong er 2025/2026. Teksten sammenligner samme uke i sesongen. I hver uke så langt ligger denne sesongen under forrige. I uke 46 er andelen 0,3 % denne sesongen. I samme uke forrige sesong var den 0,9 %.<br><br>Denne sesongen har andelen vært stabil fra uke til uke. Forrige sesong var andelen høyest i uke 10, med 16,7 %. Denne sesongen er ikke ferdig. Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere. | Tallene gjelder RSV i sesongen 2026/2027. Den sammenlignes med forrige sesong, 2025/2026. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Fra uke 40 til uke 46 har andelen vært mindre enn i forrige sesong. I uke 46 var andelen 0,3 %. Samme uke i forrige sesong var den 0,9 %. Fra uke 45 til uke 46 er andelen stabil.<br><br>Høyest andel i denne sesongen var 0,3 %. Den var like høy i uke 45 og 46. I forrige sesong var høyest andel 16,7 % i uke 10. Forrige sesong ligger høyest i ukene vi kan sammenligne. Denne sesongen er ikke ferdig, så det kan ikke sies ennå om toppen kommer tidligere eller senere. |

Haiku: 119 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. For RSV er andelen lav så langt i sesongen 2026/2027. Den var 0,1 % i uke 40 til 43, og gikk opp til 0,3 % i uke 45 og 46.<br><br>I de samme ukene i forrige sesong, 2025/2026, var andelen høyere: 0,6 % i uke 45 og 0,9 % i uke 46. Forrige sesong ligger altså høyest nå. Forrige sesong hadde sin høyeste andel i uke 10, med 16,7 %. Denne sesongen har bare tall til og med uke 46, så det kan ikke sies ennå om toppen kommer tidligere eller senere.

</details>

## 12. Mal 2: SARS-CoV-2 2026/2027 mot 2025/2026, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Denne sesongen er 2026/2027, og forrige sesong er 2025/2026. Teksten sammenligner samme uke i sesongen. Fra uke 40 til uke 45 lå denne sesongen under forrige. I uke 46 ligger denne sesongen høyest. Da er andelen 6,7 % denne sesongen, mot 4,3 % forrige sesong.<br><br>Denne sesongen har det vært mest oppgang siden uke 43. Forrige sesong var andelen høyest i uke 40, med 6,6 %. Denne sesongen er ikke ferdig. Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere. | Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Andelen i denne sesongen har hatt oppgang i uke 43 og de to siste ukene. I uke 46 var andelen 6,7 %. Forrige sesong var den 4,3 % i samme uke. Til og med uke 45 lå forrige sesong over denne.<br><br>Forrige sesong hadde størst andel i uke 40, med 6,6 %. Denne sesongen har størst andel så langt i uke 46, med 6,7 %. Akkurat nå ligger denne sesongen over forrige. Sesongen er ikke ferdig, så det kan ikke sies ennå om toppen kommer tidligere eller senere. |

Haiku: 102 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. For SARS-CoV-2 har andelen gått opp i sesongen 2026/2027, fra 2,3 % i uke 40 til 6,7 % i uke 46.<br><br>I forrige sesong, 2025/2026, gikk andelen ned i de samme ukene, fra 6,6 % i uke 40 til 4,3 % i uke 46. Denne sesongen ligger altså høyest nå. Forrige sesong hadde sin høyeste andel allerede i uke 40, med 6,6 %. Denne sesongen er høyest så langt i uke 46, altså senere enn forrige sesong, men sesongen er ikke ferdig.

</details>

## 13. Mal 2: Influensa 2026/2027 mot 2025/2026, alle

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Denne sesongen er 2026/2027, og forrige sesong er 2025/2026. Teksten sammenligner samme uke i sesongen. Fra uke 40 til uke 47 lå denne sesongen over forrige. I uke 48 ligger forrige sesong høyest. Da er andelen 14,8 % denne sesongen, mot 16,3 % forrige sesong.<br><br>Denne sesongen har det vært oppgang hver uke siden uke 43. Forrige sesong var andelen høyest i uke 51, med 28,8 %. Denne sesongen er ikke ferdig. Det kan derfor ikke sies ennå om toppen kommer tidligere eller senere. | Andelen positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tester er personer som ble testet den uka. Fram til uke 47 var andelen større denne sesongen enn forrige sesong. I uke 48 var andelen større i forrige sesong.<br><br>Denne sesongen har andelen gått opp hver uke fra uke 43. Den var størst i uke 48, med 14,8 %. Forrige sesong var størst i uke 51, med 28,8 %. Denne sesongen er ikke ferdig, så det kan ikke sies ennå om toppen kommer tidligere eller senere. |

Haiku: 90 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. I sesongen 2026/2027 har andelen for influensa gått opp hver uke, fra 2,5 % i uke 40 til 14,8 % i uke 48. Fra uke 40 til uke 47 lå andelen høyere enn i samme uke i sesongen 2025/2026. I uke 48 er det motsatt: 14,8 % nå mot 16,3 % i forrige sesong, så forrige sesong ligger høyest i den uka.<br><br>Det høyeste så langt i sesongen 2026/2027 er 14,8 % i uke 48. I sesongen 2025/2026 kom toppen i uke 51, med 28,8 %. Sesongen 2026/2027 pågår, så det er for tidlig å si om toppen kommer tidligere eller senere.

</details>

## 14. Mal 3: Influensa 2026/2027, aldersgruppene

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder influensa i uke 45–48, samlet for hver aldersgruppe. Gruppen 5–14 år har høyest andel, med 16,7 %. Deretter kommer 30–64 år, med 10,9 %. Gruppen 65–79 år har 10,8 %. Gruppen 0–4 år har 9,4 %. Gruppen 80+ år har 8,4 %. Lavest andel har 15–29 år, med 7,5 %.<br><br>Testene er summen over fire uker, ikke antall personer. Samme person kan være testet i flere av ukene. Ingen kontrollregler slo inn for disse tallene. | Tallene viser influensa, samlet for ukene 45 til 48. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve.<br><br>Aldersgruppen med høyest andel er 5–14 år. Her var andelen 16,7 %. Lavest andel hadde 15–29 år. Her var andelen 7,5 %. Forskjellen mellom disse to gruppene er stor. Alle de andre gruppene ligger mellom dem. |

Haiku: 59 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder influensa i uke 45–48, samlet for de fire ukene. Gruppen 5–14 år har høyest andel, med 16,7 %. Deretter kommer 30–64 år med 10,9 % og 65–79 år med 10,8 %. 0–4 år har 9,4 % og 80+ år har 8,4 %. Lavest andel har 15–29 år, med 7,5 %.<br><br>Gruppen 5–14 år har færrest tester, 1 136 i sum, og 30–64 år har flest, 11 978 i sum. Samme person kan være testet i flere av ukene, så tallene er ikke antall personer. Ingen kontrollregler slo inn for disse tallene.

</details>

## 15. Mal 3: RSV 2026/2027, aldersgruppene (R1 for fem grupper)

| Opus 5.5, 10. desember (laget i samtale, ikke gyldig) | Haiku 5.5, 12. desember (egen agent, uten retting) |
|---|---|
| Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder RSV i uke 45–48, samlet for hver aldersgruppe. Gruppen 0–4 år har høyest andel, med 2,2 %. Gruppen 5–14 år har 0,3 %. Gruppen 15–29 år har 0,2 %. Gruppene 30–64 år, 65–79 år og 80+ år har 0,1 %.<br><br>Tallene er usikre for alle gruppene unntatt 0–4 år. Det er fordi hver av dem har færre enn 20 positive prøver. Med så få positive kan andelen bli tilfeldig. Testene er summen over fire uker, ikke antall personer. | Tallene viser andelen positive for hver aldersgruppe, samlet for uke 45–48. Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Gruppen 0–4 år har høyest andel. Det er 2,2 %. Lavest andel har gruppene fra 30 år og oppover. For dem er andelen 0,1 %.<br><br>Tallene er usikre for alle grupper fra 5 år og oppover, fordi det er for få positive prøver i dem. Det trengs minst 20 positive prøver for et sikkert tall. Den yngste gruppen har nok positive prøver til et sikkert tall. |

Haiku: 91 ord. Alle tallene står i prompten (sjekket av `test_ki_haiku.py`).

<details><summary>Første runde (Opus, før de fem endringene)</summary>

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. For RSV i uke 45–48 har gruppen 0–4 år høyest andel, med 2,2 %. De andre gruppene ligger lavere: 5–14 år har 0,3 %, 15–29 år har 0,2 %, og 30–64 år, 65–79 år og 80+ år har 0,1 %.<br><br>Tallene for 5–14 år, 15–29 år, 30–64 år, 65–79 år og 80+ år er usikre. Hver av disse gruppene har færre enn 20 positive prøver i perioden, fra 3 til 17. Med så få positive prøver kan andelen bli tilfeldig. Testene er summen over fire uker, ikke antall personer.

</details>

Irenes vurdering etter å ha gjrennomgått: 
SM-4 viser at de nye promptene gir gode forklaringer i flere av tekstene som er vurdert. Det er likevel ikke mulig å fastslå at endringene har gitt bedre resultater enn før. Opus-svarene fra 10. desember kan ikke brukes til en slik sammenligning, fordi de ble laget i en samtale der tidligere vurderinger og merknader var kjent. Haiku-svarene er laget i én runde, uten en kontrollgruppe.
I den første vurderingsrunden besto 12 av 13 tekster. I Haiku-runden var det tre av 15 tekster som brøt regel 3 om oppgang, nedgang og stabilitet. I tekst 2 ble en periode omtalt som oppgang, selv om én uke var stabil. I tekst 3 ble en periode omtalt som stabil, selv om andelen økte med 0,7 prosentpoeng i uke 16. I tekst 9 ble en nedgang på 0,5 prosentpoeng omtalt som stabil, selv om regelen sier at endringen må være mindre enn 0,5 prosentpoeng.
I sju av tekstene brukte Haiku formuleringer som «gikk opp», «gikk ned» og «steg», i stedet for ordvalget i regel 3. I tekst 10 manglet også navnet SARS-CoV-2.
Haiku-svarene ble laget av separate agenter uten tilgang til tidligere vurderinger og merknader. De ble imidlertid ikke laget gjennom appens API. Agentene har egne instruksjoner og innstillinger. Resultatene kan derfor være annerledes enn svarene appen ville gitt med de samme promptene.
Funnene fra SM-4 godtas som de er. Det blir ingen ny runde, og verken promptene eller svarene endres.
En erfaring fra denne runden er at modellen ikke alltid tolker endringene mellom ukene riktig. I tekst 3 og 9 ser vi konkrete eksempler på dette. I videre arbeid bør det vurderes om appen selv skal beregne og bestemme hva som er oppgang, nedgang og stabilitet, i stedet for å overlate denne vurderingen til modellen. Dette er et forslag til videre arbeid, ikke en konklusjon som SM-4 alene kan bevise.
