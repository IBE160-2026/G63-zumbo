# KI-forklaringer for testsettet (story 7.4)

Forklaringene for de 10 utvalgene i testsettet, med prompten slik appen bygger den og svaret. Laget med `backend/scripts/lag_ki_prompter.py`; hvert utvalg ligger også i `backend/tests/fixtures/ki/testsett/`.

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Dato: 10. desember 2026

*Endret 1. desember 2026: Irenes beslutning.* Forklaringene er laget med Claude Code via abonnementet i stedet for Haiku via API-et, fordi Irene ikke vil betale utover abonnementet. Svarene er skrevet uten å se fasiten eller forventet varsel utover det prompten selv inneholder. Vurderingen mot FR-21 gjøres i story 7.5.

*Endret 10. desember 2026: Irenes beslutning.* Ny runde etter Irenes vurdering i `docs/sm4-vurdering.md`. Promptene har fått de fem endringene derfra, og forklaringene er laget på nytt. Gamle og nye svar står ved siden av hverandre i `docs/sm4-ny-runde.md`.

*Endret 12. desember 2026: Irenes beslutning etter SM-4.* Svarene fra 10. desember er laget i samtale og er ikke gyldige: de ble skrevet av Claude Opus 5.5 i samme samtale som Irenes vurdering. Forklaringene er laget på nytt med Claude Haiku 5.5 som egen agent, med bare prompten, i `backend/tests/fixtures/ki/haiku/`. Opus- og Haiku-svarene står side om side i `docs/sm4-ny-runde.md`.

## Utvalg 1: influensa, 2024/2025, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
Influensa, sesongen 2024/2025, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 12 031 tester, 48 positive, 0,4 %
uke 41: 12 633 tester, 70 positive, 0,6 %
uke 42: 13 580 tester, 112 positive, 0,8 %
uke 43: 14 060 tester, 137 positive, 1,0 %
uke 44: 14 561 tester, 140 positive, 1,0 %
uke 45: 16 350 tester, 206 positive, 1,3 %
uke 46: 16 093 tester, 173 positive, 1,1 %
uke 47: 16 013 tester, 256 positive, 1,6 %
uke 48: 16 009 tester, 419 positive, 2,6 %
uke 49: 15 630 tester, 538 positive, 3,4 %
uke 50: 15 949 tester, 818 positive, 5,1 %
uke 51: 16 558 tester, 1 477 positive, 8,9 %
uke 52: 7 571 tester, 947 positive, 12,5 %
uke 1: 12 277 tester, 1 333 positive, 10,9 %
uke 2: 17 161 tester, 2 124 positive, 12,4 %
uke 3: 15 509 tester, 2 932 positive, 18,9 %
uke 4: 16 007 tester, 3 848 positive, 24,0 %
uke 5: 16 777 tester, 4 750 positive, 28,3 %
uke 6: 17 682 tester, 5 599 positive, 31,7 %
uke 7: 18 222 tester, 5 827 positive, 32,0 %
uke 8: 18 101 tester, 6 266 positive, 34,6 %
uke 9: 17 203 tester, 5 410 positive, 31,4 %
uke 10: 15 346 tester, 4 050 positive, 26,4 %
uke 11: 13 365 tester, 3 002 positive, 22,5 %
uke 12: 12 299 tester, 2 456 positive, 20,0 %
uke 13: 12 183 tester, 2 146 positive, 17,6 %
uke 14: 10 520 tester, 1 514 positive, 14,4 %
uke 15: 9 935 tester, 1 117 positive, 11,2 %
uke 16: 5 217 tester, 497 positive, 9,5 %
uke 17: 7 747 tester, 451 positive, 5,8 %
uke 18: 7 090 tester, 278 positive, 3,9 %
uke 19: 7 090 tester, 278 positive, 3,9 %
uke 20: 6 853 tester, 181 positive, 2,6 %

Kontrollregler som slo inn (tom hvis ingen slo inn):
- Perioden går over 1. mars 2025. Fra den datoen er alle norske laboratorier med i tallene, så tall før og etter kan ikke sammenlignes direkte.

Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,4 % i uke 40. Fra uke 47 var det oppgang nesten hver uke. Andelen var høyest i uke 8, med 34,6 %. Etter uke 8 var det nedgang fram til uke 18. I uke 18 og 19 var andelen den samme. I uke 20 var den 2,6 %.

Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte.

## Utvalg 2: influensa, 2025/2026, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
Influensa, sesongen 2025/2026, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 7 023 tester, 64 positive, 0,9 %
uke 41: 7 193 tester, 118 positive, 1,6 %
uke 42: 6 970 tester, 136 positive, 2,0 %
uke 43: 7 366 tester, 239 positive, 3,2 %
uke 44: 7 283 tester, 275 positive, 3,8 %
uke 45: 7 884 tester, 429 positive, 5,4 %
uke 46: 7 244 tester, 436 positive, 6,0 %
uke 47: 7 346 tester, 640 positive, 8,7 %
uke 48: 8 295 tester, 1 352 positive, 16,3 %
uke 49: 9 618 tester, 2 269 positive, 23,6 %
uke 50: 10 748 tester, 3 068 positive, 28,5 %
uke 51: 11 021 tester, 3 177 positive, 28,8 %
uke 52: 5 822 tester, 1 477 positive, 25,4 %
uke 1: 7 716 tester, 1 734 positive, 22,5 %
uke 2: 9 829 tester, 1 560 positive, 15,9 %
uke 3: 8 238 tester, 1 330 positive, 16,1 %
uke 4: 8 181 tester, 1 282 positive, 15,7 %
uke 5: 8 403 tester, 1 443 positive, 17,2 %
uke 6: 8 682 tester, 1 447 positive, 16,7 %
uke 7: 8 952 tester, 1 450 positive, 16,2 %
uke 8: 8 592 tester, 1 301 positive, 15,1 %
uke 9: 8 200 tester, 919 positive, 11,2 %
uke 10: 7 634 tester, 648 positive, 8,5 %
uke 11: 7 347 tester, 389 positive, 5,3 %
uke 12: 7 230 tester, 303 positive, 4,2 %
uke 13: 6 868 tester, 241 positive, 3,5 %
uke 14: 3 987 tester, 98 positive, 2,5 %
uke 15: 5 712 tester, 94 positive, 1,6 %
uke 16: 5 726 tester, 60 positive, 1,0 %
uke 17: 5 246 tester, 47 positive, 0,9 %
uke 18: 4 735 tester, 44 positive, 0,9 %
uke 19: 5 432 tester, 57 positive, 1,0 %
uke 20: 4 552 tester, 37 positive, 0,8 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,9 % i uke 40. Deretter var det oppgang hver uke fram til uke 50. Andelen var høyest i uke 51, med 28,8 %. Etter uke 51 var det nedgang fram til uke 2.

Fra uke 2 til uke 8 var andelen dels stabil, med noen små oppganger og nedganger. Fra uke 9 var det nedgang igjen. Fra uke 16 til uke 20 var andelen stabil. I uke 20 var den 0,8 %.

## Utvalg 3: influensa, 2025/2026, 0-4

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
Influensa, sesongen 2025/2026, 0–4 år

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 464 tester, 3 positive, 0,6 %
uke 41: 502 tester, 8 positive, 1,6 %
uke 42: 476 tester, 9 positive, 1,9 %
uke 43: 470 tester, 7 positive, 1,5 %
uke 44: 544 tester, 29 positive, 5,3 %
uke 45: 599 tester, 25 positive, 4,2 %
uke 46: 558 tester, 59 positive, 10,6 %
uke 47: 558 tester, 81 positive, 14,5 %
uke 48: 593 tester, 109 positive, 18,4 %
uke 49: 751 tester, 228 positive, 30,4 %
uke 50: 920 tester, 342 positive, 37,2 %
uke 51: 884 tester, 335 positive, 37,9 %
uke 52: 467 tester, 144 positive, 30,8 %
uke 1: 491 tester, 114 positive, 23,2 %
uke 2: 477 tester, 85 positive, 17,8 %
uke 3: 612 tester, 120 positive, 19,6 %
uke 4: 804 tester, 119 positive, 14,8 %
uke 5: 852 tester, 142 positive, 16,7 %
uke 6: 871 tester, 119 positive, 13,7 %
uke 7: 892 tester, 112 positive, 12,6 %
uke 8: 924 tester, 95 positive, 10,3 %
uke 9: 816 tester, 95 positive, 11,6 %
uke 10: 838 tester, 53 positive, 6,3 %
uke 11: 786 tester, 39 positive, 5,0 %
uke 12: 729 tester, 33 positive, 4,5 %
uke 13: 683 tester, 9 positive, 1,3 %
uke 14: 388 tester, 6 positive, 1,5 %
uke 15: 425 tester, 5 positive, 1,2 %
uke 16: 431 tester, 8 positive, 1,9 %
uke 17: 411 tester, 3 positive, 0,7 %
uke 18: 403 tester, 2 positive, 0,5 %
uke 19: 386 tester, 3 positive, 0,8 %
uke 20: 335 tester, 3 positive, 0,9 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder barn fra 0 til 4 år. I uke 40 var andelen 0,6 %. Fra uke 46 var det oppgang hver uke. Andelen var høyest i uke 51, med 37,9 %.

Etter uke 51 var det mest nedgang, med noen små oppganger underveis. Fra uke 17 til uke 20 var andelen stabil. I uke 20 var den 0,9 %.

## Utvalg 4: rsv, 2024/2025, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
RSV, sesongen 2024/2025, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 11 730 tester, 9 positive, 0,1 %
uke 41: 12 394 tester, 6 positive, 0,0 %
uke 42: 13 397 tester, 21 positive, 0,2 %
uke 43: 13 850 tester, 22 positive, 0,2 %
uke 44: 14 391 tester, 27 positive, 0,2 %
uke 45: 16 204 tester, 42 positive, 0,3 %
uke 46: 15 977 tester, 62 positive, 0,4 %
uke 47: 15 911 tester, 73 positive, 0,5 %
uke 48: 15 815 tester, 109 positive, 0,7 %
uke 49: 15 325 tester, 140 positive, 0,9 %
uke 50: 15 705 tester, 220 positive, 1,4 %
uke 51: 16 243 tester, 311 positive, 1,9 %
uke 52: 7 060 tester, 187 positive, 2,6 %
uke 1: 11 707 tester, 302 positive, 2,6 %
uke 2: 16 726 tester, 380 positive, 2,3 %
uke 3: 14 860 tester, 452 positive, 3,0 %
uke 4: 15 160 tester, 661 positive, 4,4 %
uke 5: 15 800 tester, 798 positive, 5,1 %
uke 6: 16 630 tester, 893 positive, 5,4 %
uke 7: 16 913 tester, 1 081 positive, 6,4 %
uke 8: 16 762 tester, 1 199 positive, 7,2 %
uke 9: 15 673 tester, 1 291 positive, 8,2 %
uke 10: 14 137 tester, 1 235 positive, 8,7 %
uke 11: 12 321 tester, 1 253 positive, 10,2 %
uke 12: 11 321 tester, 1 079 positive, 9,5 %
uke 13: 11 323 tester, 1 139 positive, 10,1 %
uke 14: 9 907 tester, 986 positive, 10,0 %
uke 15: 9 346 tester, 783 positive, 8,4 %
uke 16: 4 730 tester, 354 positive, 7,5 %
uke 17: 7 285 tester, 421 positive, 5,8 %
uke 18: 6 727 tester, 258 positive, 3,8 %
uke 19: 6 727 tester, 258 positive, 3,8 %
uke 20: 6 609 tester, 212 positive, 3,2 %

Kontrollregler som slo inn (tom hvis ingen slo inn):
- Perioden går over 1. mars 2025. Fra den datoen er alle norske laboratorier med i tallene, så tall før og etter kan ikke sammenlignes direkte.

Kilde: MSIS-labdatabase og Referanselaboratoriet for RS-virus, Folkehelseinstituttet (FHI). Tabell 729 «RESPIaggr RSV antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Fra uke 40 til uke 49 var andelen stabil fra uke til uke. I uke 41 står andelen som 0,0 %. Likevel var 6 prøver positive. Fra uke 50 var det oppgang i de fleste ukene. Andelen var høyest i uke 11, med 10,2 %. Fra uke 14 til uke 18 var det nedgang. Uke 18 og 19 har like tall. I uke 20 var andelen 3,2 %.

Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte.

## Utvalg 5: rsv, 2025/2026, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
RSV, sesongen 2025/2026, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 6 487 tester, 13 positive, 0,2 %
uke 41: 6 587 tester, 15 positive, 0,2 %
uke 42: 6 394 tester, 14 positive, 0,2 %
uke 43: 6 669 tester, 20 positive, 0,3 %
uke 44: 6 638 tester, 25 positive, 0,4 %
uke 45: 7 338 tester, 41 positive, 0,6 %
uke 46: 6 695 tester, 60 positive, 0,9 %
uke 47: 6 822 tester, 69 positive, 1,0 %
uke 48: 7 634 tester, 84 positive, 1,1 %
uke 49: 8 803 tester, 139 positive, 1,6 %
uke 50: 9 808 tester, 189 positive, 1,9 %
uke 51: 10 001 tester, 231 positive, 2,3 %
uke 52: 4 951 tester, 165 positive, 3,3 %
uke 1: 6 654 tester, 328 positive, 4,9 %
uke 2: 9 074 tester, 387 positive, 4,3 %
uke 3: 7 592 tester, 512 positive, 6,7 %
uke 4: 7 653 tester, 645 positive, 8,4 %
uke 5: 7 842 tester, 795 positive, 10,1 %
uke 6: 8 048 tester, 979 positive, 12,2 %
uke 7: 8 300 tester, 1 150 positive, 13,9 %
uke 8: 8 039 tester, 1 160 positive, 14,4 %
uke 9: 7 707 tester, 1 174 positive, 15,2 %
uke 10: 7 227 tester, 1 210 positive, 16,7 %
uke 11: 6 977 tester, 1 109 positive, 15,9 %
uke 12: 6 917 tester, 976 positive, 14,1 %
uke 13: 6 616 tester, 788 positive, 11,9 %
uke 14: 3 682 tester, 360 positive, 9,8 %
uke 15: 5 523 tester, 458 positive, 8,3 %
uke 16: 5 534 tester, 333 positive, 6,0 %
uke 17: 5 143 tester, 257 positive, 5,0 %
uke 18: 4 596 tester, 134 positive, 2,9 %
uke 19: 5 356 tester, 136 positive, 2,5 %
uke 20: 4 461 tester, 104 positive, 2,3 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for RS-virus, Folkehelseinstituttet (FHI). Tabell 729 «RESPIaggr RSV antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. I uke 40 var andelen 0,2 %. Fram til uke 48 var den stabil fra uke til uke. Fra uke 49 var det mest oppgang. Oppgangen fortsatte etter nyttår, med en liten nedgang i uke 2. Andelen var høyest i uke 10, med 16,7 %.

Fra uke 11 til uke 18 var det nedgang hver uke. I uke 19 og 20 var andelen stabil. I uke 20 var den 2,3 %.

## Utvalg 6: rsv, 2026/2027, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
RSV, sesongen 2026/2027, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 5 472 tester, 7 positive, 0,1 %
uke 41: 5 496 tester, 6 positive, 0,1 %
uke 42: 5 682 tester, 4 positive, 0,1 %
uke 43: 5 820 tester, 6 positive, 0,1 %
uke 44: 5 975 tester, 13 positive, 0,2 %
uke 45: 6 107 tester, 16 positive, 0,3 %
uke 46: 5 694 tester, 18 positive, 0,3 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for RS-virus, Folkehelseinstituttet (FHI). Tabell 729 «RESPIaggr RSV antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder RSV fra uke 40 til uke 46 i sesongen som pågår. Andelen var stabil fra uke til uke i hele perioden. I uke 40 var andelen 0,1 %. I uke 46 var den 0,3 %. I uke 40 var 7 prøver positive. I uke 46 var 18 prøver positive.

## Utvalg 7: rsv, 2026/2027, 80+

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
RSV, sesongen 2026/2027, 80+ år

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 671 tester, 1 positive, 0,1 %
uke 41: 729 tester, 2 positive, 0,3 %
uke 42: 703 tester, 1 positive, 0,1 %
uke 43: 743 tester, 0 positive, 0,0 %
uke 44: 745 tester, 0 positive, 0,0 %
uke 45: 823 tester, 1 positive, 0,1 %
uke 46: 815 tester, 1 positive, 0,1 %

Kontrollregler som slo inn (tom hvis ingen slo inn):
- Utvalget har bare 6 positive prøver. Det trengs minst 20 for et sikkert tall.

Kilde: MSIS-labdatabase og Referanselaboratoriet for RS-virus, Folkehelseinstituttet (FHI). Tabell 729 «RESPIaggr RSV antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder personer som er 80 år eller eldre. Andelen var stabil fra uke til uke, mellom 0,0 % og 0,3 %. I uke 43 og 44 var det ingen påvist. I de andre ukene var det 1 eller 2 positive prøver.

Tallene er usikre fordi det bare er 6 positive prøver i utvalget. Det trengs minst 20 for et sikkert tall. Med så få positive kan én prøve mer eller mindre endre andelen mye.

## Utvalg 8: sars-cov-2, 2024/2025, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
SARS-CoV-2, sesongen 2024/2025, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 12 346 tester, 930 positive, 7,5 %
uke 41: 13 023 tester, 988 positive, 7,6 %
uke 42: 13 911 tester, 925 positive, 6,6 %
uke 43: 14 306 tester, 889 positive, 6,2 %
uke 44: 14 850 tester, 854 positive, 5,8 %
uke 45: 16 646 tester, 980 positive, 5,9 %
uke 46: 16 393 tester, 910 positive, 5,6 %
uke 47: 16 279 tester, 888 positive, 5,5 %
uke 48: 16 237 tester, 926 positive, 5,7 %
uke 49: 15 825 tester, 867 positive, 5,5 %
uke 50: 16 125 tester, 855 positive, 5,3 %
uke 51: 16 701 tester, 819 positive, 4,9 %
uke 52: 7 541 tester, 399 positive, 5,3 %
uke 1: 12 245 tester, 570 positive, 4,7 %
uke 2: 17 198 tester, 597 positive, 3,5 %
uke 3: 15 451 tester, 447 positive, 2,9 %
uke 4: 15 892 tester, 365 positive, 2,3 %
uke 5: 16 637 tester, 355 positive, 2,1 %
uke 6: 17 521 tester, 343 positive, 2,0 %
uke 7: 17 968 tester, 269 positive, 1,5 %
uke 8: 17 856 tester, 252 positive, 1,4 %
uke 9: 16 907 tester, 218 positive, 1,3 %
uke 10: 15 119 tester, 142 positive, 0,9 %
uke 11: 13 132 tester, 131 positive, 1,0 %
uke 12: 12 124 tester, 137 positive, 1,1 %
uke 13: 12 030 tester, 136 positive, 1,1 %
uke 14: 10 382 tester, 120 positive, 1,2 %
uke 15: 9 821 tester, 113 positive, 1,2 %
uke 16: 5 138 tester, 66 positive, 1,3 %
uke 17: 7 680 tester, 103 positive, 1,3 %
uke 18: 7 061 tester, 142 positive, 2,0 %
uke 19: 7 061 tester, 142 positive, 2,0 %
uke 20: 6 853 tester, 153 positive, 2,2 %

Kontrollregler som slo inn (tom hvis ingen slo inn):
- Perioden går over 1. mars 2025. Fra den datoen er alle norske laboratorier med i tallene, så tall før og etter kan ikke sammenlignes direkte.

Kilde: MSIS-labdatabase og Referanselaboratoriet for koronavirus med utbruddspotensiale, Folkehelseinstituttet (FHI). Tabell 731 «RESPIaggr SARS-CoV-2 antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Andelen var høyest i uke 41, med 7,6 %. I uke 42 var det en nedgang. Fra uke 43 til uke 52 var andelen stabil fra uke til uke. Etter nyttår var det nedgang i flere uker. Fra uke 8 til uke 17 var andelen stabil igjen. I uke 18 var det en oppgang. Uke 18 og 19 har like tall. I uke 20 var andelen 2,2 %.

Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte.

## Utvalg 9: sars-cov-2, 2025/2026, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
SARS-CoV-2, sesongen 2025/2026, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 7 109 tester, 471 positive, 6,6 %
uke 41: 7 295 tester, 472 positive, 6,5 %
uke 42: 7 057 tester, 425 positive, 6,0 %
uke 43: 7 442 tester, 417 positive, 5,6 %
uke 44: 7 314 tester, 390 positive, 5,3 %
uke 45: 7 853 tester, 414 positive, 5,3 %
uke 46: 7 224 tester, 309 positive, 4,3 %
uke 47: 7 278 tester, 285 positive, 3,9 %
uke 48: 8 187 tester, 340 positive, 4,2 %
uke 49: 9 487 tester, 342 positive, 3,6 %
uke 50: 10 640 tester, 422 positive, 4,0 %
uke 51: 10 890 tester, 404 positive, 3,7 %
uke 52: 5 691 tester, 210 positive, 3,7 %
uke 1: 7 570 tester, 281 positive, 3,7 %
uke 2: 9 710 tester, 319 positive, 3,3 %
uke 3: 8 142 tester, 273 positive, 3,4 %
uke 4: 8 086 tester, 332 positive, 4,1 %
uke 5: 8 283 tester, 354 positive, 4,3 %
uke 6: 8 585 tester, 356 positive, 4,1 %
uke 7: 8 856 tester, 352 positive, 4,0 %
uke 8: 8 516 tester, 299 positive, 3,5 %
uke 9: 8 124 tester, 244 positive, 3,0 %
uke 10: 7 592 tester, 179 positive, 2,4 %
uke 11: 7 329 tester, 130 positive, 1,8 %
uke 12: 7 236 tester, 101 positive, 1,4 %
uke 13: 6 884 tester, 102 positive, 1,5 %
uke 14: 3 987 tester, 38 positive, 1,0 %
uke 15: 5 736 tester, 38 positive, 0,7 %
uke 16: 5 757 tester, 39 positive, 0,7 %
uke 17: 5 273 tester, 49 positive, 0,9 %
uke 18: 4 753 tester, 29 positive, 0,6 %
uke 19: 5 467 tester, 14 positive, 0,3 %
uke 20: 4 543 tester, 14 positive, 0,3 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for koronavirus med utbruddspotensiale, Folkehelseinstituttet (FHI). Tabell 731 «RESPIaggr SARS-CoV-2 antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Andelen var høyest i uke 40, med 6,6 %. Fram til uke 49 var det nedgang i noen uker og stabilt i andre. Fra uke 50 til uke 3 var andelen stabil.

I uke 4 var det en oppgang. Fram til uke 7 var andelen stabil igjen. Fra uke 8 til uke 11 var det nedgang. Etter det var andelen stort sett stabil. Den var lavest de to siste ukene. Da var den 0,3 %.

## Utvalg 10: sars-cov-2, 2026/2027, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

### Prompt

~~~~markdown
# Forklaring av tallene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvor det er oppgang, nedgang eller stabilt gjennom perioden, og hvilke uker som har høyest og lavest andel.
- Ikke kall andelen «lav», «svært lav» eller «høy». Beskriv heller bevegelsen med ordene oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Ikke skriv tallet for endringen.

## Regler

- Bruk bare tall som står i dataene under. Ikke regn ut nye tall, for eksempel gjennomsnitt eller endring i prosent, og ikke bruk tall du kjenner fra andre steder.
- Noen uker har skjulte eller manglende tall. Ikke gjett hva tallene for de ukene er.
- Ikke gjett på hvorfor tallene går opp eller ned, for eksempel vær, vaksiner, tiltak eller ferier. Beskriv bare hva tallene viser.
- Ikke si hva som vil skje videre, for eksempel at smitten vil øke eller synke.
- Ikke gi råd om helse, behandling, vaksiner eller om man bør gå til lege.
- Ikke bruk faguttrykk uten å forklare dem med enkle ord. Bruker du «andel positive», forklar at det betyr hvor mange prosent av de testede som hadde en positiv prøve.
- Tester er personer som ble testet den uka. Ikke skriv at et antall personer var syke.
- Ikke legg sammen testede over flere uker og kall summen et antall personer. Samme person kan telles i flere uker.
- Ikke nevn når tallene ble hentet. Det står ved siden av forklaringen.
- Hvis det står regelutslag under, skal forklaringen si at tallene er usikre, og hvorfor, med enkle ord. Ikke skriv «vær forsiktig». Skriv for eksempel «Tallene er usikre fordi …».
- Er en andel 0,0 %, men det finnes positive prøver, skriv det nøyaktige antallet positive. Skriv «ingen påvist» bare når det er 0 positive.

## Dataene

Utvalget:
SARS-CoV-2, sesongen 2026/2027, alle aldersgrupper

Tallene uke for uke (tester, positive prøver og andel positive):
uke 40: 5 586 tester, 128 positive, 2,3 %
uke 41: 5 680 tester, 153 positive, 2,7 %
uke 42: 5 841 tester, 167 positive, 2,9 %
uke 43: 6 012 tester, 232 positive, 3,9 %
uke 44: 6 196 tester, 260 positive, 4,2 %
uke 45: 6 297 tester, 303 positive, 4,8 %
uke 46: 5 957 tester, 400 positive, 6,7 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for koronavirus med utbruddspotensiale, Folkehelseinstituttet (FHI). Tabell 731 «RESPIaggr SARS-CoV-2 antall og andel». Hentet 01.12.2026 kl. 14:24.

~~~~

### Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. SARS-CoV-2 er viruset som gir covid-19. Tallene gjelder uke 40 til uke 46 i sesongen som pågår. I uke 40 var andelen 2,3 %. Fram til uke 42 var den stabil. Fra uke 43 var det mest oppgang. I uke 46 var andelen 6,7 %. Det er den høyeste andelen så langt.
