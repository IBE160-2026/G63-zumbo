# Mal 3, utvalg 1: influensa, 2026/2027, aldersgruppene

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
Influensa, sesongen 2026/2027: andel positive for hver aldersgruppe, samlet for uke 45–48

Tallene for hver aldersgruppe, samlet for perioden (summen av tester, summen av positive prøver og andel positive). En gruppe merket «(usikker)» har færre enn 30 tester i sum, skjult antall tester i minst én uke, eller flere positive prøver enn tester:
0–4 år: 2 020 tester i sum, 189 positive i sum, 9,4 %
5–14 år: 1 136 tester i sum, 190 positive i sum, 16,7 %
15–29 år: 3 736 tester i sum, 280 positive i sum, 7,5 %
30–64 år: 11 978 tester i sum, 1 305 positive i sum, 10,9 %
65–79 år: 6 317 tester i sum, 683 positive i sum, 10,8 %
80+ år: 4 255 tester i sum, 359 positive i sum, 8,4 %

Kontrollregler som slo inn (tom hvis ingen slo inn):


Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa antall og andel». Hentet 08.12.2026 kl. 23:23.

~~~~

## Svar

Andel positive betyr hvor mange prosent av de testede som hadde en positiv prøve. Tallene gjelder influensa i uke 45–48, samlet for hver aldersgruppe. Gruppen 5–14 år har høyest andel, med 16,7 %. Deretter kommer 30–64 år, med 10,9 %. Gruppen 65–79 år har 10,8 %. Gruppen 0–4 år har 9,4 %. Gruppen 80+ år har 8,4 %. Lavest andel har 15–29 år, med 7,5 %.

Testene er summen over fire uker, ikke antall personer. Samme person kan være testet i flere av ukene. Ingen kontrollregler slo inn for disse tallene.
