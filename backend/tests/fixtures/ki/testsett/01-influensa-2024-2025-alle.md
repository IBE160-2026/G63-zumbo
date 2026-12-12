# Utvalg 1: influensa, 2024/2025, alle

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter.py`.

## Prompt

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

## Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,4 % i uke 40. Fra uke 47 var det oppgang nesten hver uke. Andelen var høyest i uke 8, med 34,6 %. Etter uke 8 var det nedgang fram til uke 18. I uke 18 og 19 var andelen den samme. I uke 20 var den 2,6 %.

Tallene er usikre fordi perioden går over 1. mars 2025. Fra da av er alle norske laboratorier med i tallene. Derfor kan tallene før og etter ikke sammenlignes direkte.
