# Utvalg 2: influensa, 2025/2026, alle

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

## Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Sesongen startet med 0,9 % i uke 40. Deretter var det oppgang hver uke fram til uke 50. Andelen var høyest i uke 51, med 28,8 %. Etter uke 51 var det nedgang fram til uke 2.

Fra uke 2 til uke 8 var andelen dels stabil, med noen små oppganger og nedganger. Fra uke 9 var det nedgang igjen. Fra uke 16 til uke 20 var andelen stabil. I uke 20 var den 0,8 %.
