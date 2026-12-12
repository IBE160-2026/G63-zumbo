# Mal 3, utvalg 2: rsv, 2026/2027, aldersgruppene

- Modell: Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet
- Gyldighet: Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,
  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes
  beslutning 12. desember 2026).
- Dato: 10. desember 2026
- Prompten er laget med `scripts/lag_ki_prompter_mal3.py`.

## Prompt

~~~~markdown
# Forklaring av tallene: aldersgruppene

Du skriver en kort forklaring av tall fra Folkehelseinstituttet (FHI) til en person uten medisinsk bakgrunn. Tallene viser andelen positive for hver aldersgruppe, samlet for de siste ukene med tall. Forklaringen vises på en nettside, sammen med en graf og en tabell med de samme tallene.

## Slik skal forklaringen være

- Skriv på norsk bokmål.
- Skriv høyst 120 ord.
- Bruk enkle ord og korte setninger, med høyst to tall i hver setning, så teksten er lett å følge.
- Skriv vanlig tekst i ett eller to avsnitt, uten overskrifter, punktlister eller tabeller.
- Fortell hva tallene viser: hvilke aldersgrupper som har høyest og lavest andel positive i perioden, og hvor store forskjellene er.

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

## Regler for aldersgruppene

- Sammenlign gruppene i samme periode, og si hvilken gruppe som har høyest andel.
- Ikke kall summen av tester et antall personer.
- Si hvilken gruppe et varsel eller en usikker gruppe gjelder.

## Dataene

Utvalget:
RSV, sesongen 2026/2027: andel positive for hver aldersgruppe, samlet for uke 45–48

Tallene for hver aldersgruppe, samlet for perioden (summen av tester, summen av positive prøver og andel positive). En gruppe merket «(usikker)» har færre enn 30 tester i sum, skjult antall tester i minst én uke, eller flere positive prøver enn tester:
0–4 år: 2 024 tester i sum, 44 positive i sum, 2,2 %
5–14 år: 1 136 tester i sum, 3 positive i sum, 0,3 %
15–29 år: 3 677 tester i sum, 7 positive i sum, 0,2 %
30–64 år: 11 708 tester i sum, 17 positive i sum, 0,1 %
65–79 år: 5 955 tester i sum, 8 positive i sum, 0,1 %
80+ år: 3 860 tester i sum, 4 positive i sum, 0,1 %

Kontrollregler som slo inn (tom hvis ingen slo inn):
- 5–14 år: Utvalget har bare 3 positive prøver. Det trengs minst 20 for et sikkert tall.
- 15–29 år: Utvalget har bare 7 positive prøver. Det trengs minst 20 for et sikkert tall.
- 30–64 år: Utvalget har bare 17 positive prøver. Det trengs minst 20 for et sikkert tall.
- 65–79 år: Utvalget har bare 8 positive prøver. Det trengs minst 20 for et sikkert tall.
- 80+ år: Utvalget har bare 4 positive prøver. Det trengs minst 20 for et sikkert tall.

Kilde: MSIS-labdatabase og Referanselaboratoriet for RS-virus, Folkehelseinstituttet (FHI). Tabell 729 «RESPIaggr RSV antall og andel». Hentet 08.12.2026 kl. 23:23.

~~~~

## Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder RSV i uke 45–48, samlet for hver aldersgruppe. Gruppen 0–4 år har høyest andel, med 2,2 %. Gruppen 5–14 år har 0,3 %. Gruppen 15–29 år har 0,2 %. Gruppene 30–64 år, 65–79 år og 80+ år har 0,1 %.

Tallene er usikre for alle gruppene unntatt 0–4 år. Det er fordi hver av dem har færre enn 20 positive prøver. Med så få positive kan andelen bli tilfeldig. Testene er summen over fire uker, ikke antall personer.
