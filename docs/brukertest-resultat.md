# Brukertest – gjennomføring, resultater og vurdering

## 1. Gjennomføring

Jeg hadde planlagt å gjennomføre brukertest med fem personer, men fire personer deltok. Jeg valgte å fremskynde testen fordi testpersonene var klare.

Testperson 1 og 2 gjennomførte testen fysisk 2. desember om kvelden. Testperson 3 og 4 gjennomførte testen på Zoom 3. desember. Jeg valgte å bruke Wi-Fi for de fysiske testene og sendte Zoom-lenke til dem som deltok på avstand.

Jeg vurderte først å la Claude Code kjøre appen, men bestemte meg for å kjøre appen selv. Testpersonene fikk oppgavene muntlig eller i Zoom-chatten. Jeg lot dem skrive ned sluttspørsmålene selv, slik at spørsmålene ble formulert med deres egne ord. Jeg bestemte også at jeg skulle skrive resultatrapporten selv.

Før testen gikk jeg gjennom testmaterialet og fjernet formuleringen «Irene bekrefter». Jeg sørget for at fasiten for oppgave 3 var merget før den første testpersonen gjennomførte testen.

FHI oppdaterte tallene 3. desember kl. 13.00. Dette fikk betydning for vurderingen av oppgave 3.

Appversjon: Ikke notert. Appen kjørte fra main, og hovedmappen var uendret under testen.

Testmanuset ble merget i PR #76 den 2. desember kl. 12.50.

## 2. Mål og resultat

Jeg hadde satt opp to mål for brukertesten. SM-5 handlet om hvorvidt testpersonene forstod hovedtrekket i grafene og kunne svare riktig på spørsmål om sikkerhet. SM-6 handlet om hvor raskt de klarte å gjennomføre de to første oppgavene.

| Mål | Resultat | Mål i PRD |
|---|---|---|
| SM-5: Riktig hovedtrekk og riktig svar om sikkerhet i oppgave 1 og 2 | 3 av 4 | Minst 4 av 5 |
| SM-6: Gjennomføre oppgave 1 og 2 på under ett minutt | 2 av 4 | Minst 4 av 5 |

Testperson 3 og 4 var under ett minutt på begge oppgavene. Testperson 1 brukte 2 minutter og 15 sekunder på oppgave 2 (fra hukommelse). Tiden for testperson 4 er ikke eksakt, men notatet sier under ett minutt.

Ingen av målene ble nådd. Målene var opprinnelig satt for fem personer, men jeg fikk gjennomført testen med fire. Resultatene må derfor ses i lys av at én testperson mangler.

## 3. Oppgavene i brukertesten

Testpersonene fikk oppgavene muntlig eller i Zoom-chatten.

### Oppgave 1: Influensa uten varsel (tid)

Du skriver en oppgave om influensa. Start på forsiden, og finn tallene for influensa i sesongen 2025/2026 for alle aldre. Fortell meg med egne ord hva grafen viser, og om du mener tallene er sikre.

### Oppgave 2: Influensa med varsel (tid)

Bytt til sesongen 2024/2025 på samme side. Fortell meg hva grafen viser, og om tallene er sikre. Hvis appen viser et varsel, hvorfor vises det?

### Oppgave 3: RSV hos de minste barna

Gå tilbake til forsiden. Finn andelen positive tester for RSV hos de minste barna i den siste uka det finnes tall for. Hvilken uke er det?

### Oppgave 4: Hva betyr «andel positive»?

Forklar med egne ord hva «andel positive» betyr. Du kan bruke appen for å finne ut av det.

### Oppgave 5: Hvor kommer tallene fra?

Hvor kommer tallene fra, og når ble de hentet?

## 4. Resultater fra hver testperson

### Testperson 1

Oppgave 1: Testpersonen beskrev at tallene startet lavt, økte kraftig fram mot uke 51 og deretter gikk ned. Hun svarte at tallene var sikre, og viste til at det sto at det var sikre uker. Svaret var i tråd med fasiten. Hun brukte 38,9 sekunder.

Oppgave 2: Testpersonen oppfattet raskt at datagrunnlaget var tynt. Hun beskrev at utbruddet kom senere enn vanlig, med lite aktivitet om høsten og mer om våren. Hun oppfattet grafen som om den bare viste sikre uker. Hun fant riktig hovedtrekk, men fant forklaringen på varselet i begrepslista i stedet for i selve varselet. Hun brukte 2 minutter og 15 sekunder (fra hukommelse). Svaret ble vurdert som godkjent for SM-5, men bare delvis riktig når det gjaldt årsaken til varselet.

Oppgave 3: Testpersonen oppga riktig uke, uke 46, men svarte 0,3 % i stedet for fasitens 3,1 %. Svaret ble derfor vurdert som feil.

Oppgave 4: Testpersonen forklarte «andel positive» på en måte som stemte med begrepsforklaringen i appen.

Oppgave 5: Testpersonen oppga riktig tidspunkt for når tallene var hentet. Det er ikke avklart om hun også nevnte FHI som kilde.

### Testperson 2

Oppgave 1: Testpersonen brukte 6 minutter og 18 sekunder. Vedkommende fant toppen i uke 51 på 28,8 % og sa at tallene var sikre.

Oppgave 2: Testpersonen brukte 4 minutter og 50 sekunder. Vedkommende fant toppen i uke 8 på 34,6 % og oppga riktig årsak til varselet (1. mars 2025).

Oppgave 3: Testpersonen valgte aldersgruppen 0–4 år, men ble i sesongen 2025/2026 og fant 2,6 % i uke 20. Dette var ikke svaret i den opprinnelige fasiten, som var 3,1 % i uke 46 i sesongen 2026/2027.

Oppgave 4: Testpersonen svarte riktig og brukte personer, ikke prøver.

Oppgave 5: Testpersonen fant riktig kilde, FHI, men oppga ikke når tallene var hentet.

### Testperson 3

Oppgave 1: Testpersonen brukte 54,9 sekunder. Vedkommende beskrev at alle tallene var sikre.

Oppgave 2: Testpersonen brukte 56 sekunder. Vedkommende fant riktig forløp, oppga at tallene var usikre og fant riktig årsak fra varselet.

Oppgave 3: Testpersonen svarte riktig.

Oppgave 4: Testpersonen svarte riktig.

Oppgave 5: Testpersonen svarte riktig og oppga både kilde og tidspunkt.

### Testperson 4

Oppgave 1: Testpersonen valgte feil sesong, 2026/2027. Vedkommende oppga ingen topp eller forløp, men svarte riktig på spørsmålet om sikkerhet.

Oppgave 2: Testpersonen fant riktig årsak fra varselet, men oppga ingen topp.

Oppgave 3: Testpersonen fant 3,0 % i uke 48, basert på 497 testede. Dette var riktig ut fra de oppdaterte FHI-tallene som var tilgjengelige på testtidspunktet.

Oppgave 4: Testpersonen svarte riktig og brukte begrepsforklaringen i appen.

Oppgave 5: Testpersonen svarte delvis riktig. Vedkommende fant riktig kilde, men oppga ikke når tallene var hentet.

Tidtaking: Notatet fra testen sier at begge oppgavene tok under ett minutt. De eksakte tidene er ikke bekreftet.

## 5. Oversikt over tidsbruk

| Testperson | Oppgave 1 | Oppgave 2 |
|---|---|---|
| 1 | 38,9 sekunder | 2 min 15 sek (fra hukommelse) |
| 2 | 6 min 18 sek | 4 min 50 sek |
| 3 | 54,9 sekunder | 56 sek |
| 4 | Under 1 minutt ifølge notatet | Under 1 minutt ifølge notatet |

Tidene for testperson 4 er ikke dokumentert med eksakte målinger. Notatet fra testen sier at begge oppgavene tok under ett minutt.

## 6. Fasiten for oppgave 3 og oppdateringen fra FHI

Fasiten for oppgave 3 ble laget 2. desember før brukertesten startet. Den var basert på FHI-tallene som lå i appen på dette tidspunktet.

Tidslinjen var slik:

| Tidspunkt | Hva skjedde |
|---|---|
| 2. desember kl. 12.48 | Appen leste tallene for oppgave 3. Manuset oppga at tallene var hentet 02.12.2026 kl. 12:48. |
| 2. desember kl. 12.50 | Testmanuset ble merget i PR #76. Fasiten ble bekreftet før første testperson. |
| 2. desember | Fasiten var 12 av 393 testede, som gir 3,05 %, avrundet til 3,1 % i uke 46 i sesongen 2026/2027. |
| 3. desember kl. 13.00 | FHI oppdaterte tallene. Dermed var ikke den opprinnelige fasiten lenger de nyeste tallene i appen. |

Etter oppdateringen fra FHI fant testperson 4 3,0 % i uke 48, basert på 497 testede. Dette var riktig ut fra de oppdaterte tallene.

I notatene ble det bedt om en ny fasit med klokkeslett før en eventuell femte testperson. Eksporten viser ikke at en ny fasit ble laget, og det ble heller ikke gjennomført noen femte test.

Jeg vurderer derfor svarene på oppgave 3 ut fra hvilke FHI-tall som var tilgjengelige da testen ble gjennomført. Testperson 4 svarte ikke feil.

Oppgaven ba testpersonene finne andelen positive tester for de minste barna i den siste uka det fantes tall for. Den presiserte ikke hvilken sesong som skulle brukes. Formuleringen «de minste barna» var også uklar for minst én testperson. Dette gjorde oppgaven mindre tydelig enn jeg hadde tenkt.

## 7. Funn fra brukertesten

Det tydeligste funnet var at tre av fire testpersoner så på et annet utvalg enn de trodde, uten å oppdage det. Dette skjedde blant annet ved at de glemte å velge «Vis tallene» eller valgte feil sesong.

Jeg registrerte også følgende funn:

| Funn | Antall | Prioritet i 5.2 |
|---|---|---|
| Så på et annet utvalg enn de trodde, uten å merke det | 3 av 4 | Høyest |
| Fant årsaken til varselet i begrepslista i stedet for i varselet | 1 av 4 | Middels |
| Trodde grafen viste bare sikre uker | 1 av 4 | Middels |
| Brukte «tilfeller» og «syke» om positive tester | 1 av 4 | Lav |
| Syntes «andel positive» var uklart før forklaringen ble lest | 1 av 4 | Virker som tenkt |
| Oppgave 3 var tvetydig formulert | 1 av 4 | Gjelder manuset |

### Mine observasjoner fra testperson 1

Jeg la merke til at testperson 1 brukte begrepslista for å finne årsaken til varselet, i stedet for å lese begrunnelsen i selve varselet. Der sto det: «Perioden går over 1. mars 2025». Dette tok ekstra tid.

Hun trodde også at grafen bare viste sikre uker. Varselet gjelder hele perioden, og appen viser alle ukene.

I oppgave 3 var det formuleringen «de minste barna» som var uklar for henne. Jeg vurderer dette som et problem med testmanuset, ikke med appen.

En mulig forklaring på svaret 0,3 % i oppgave 3 er at 0,32 % er andelen for RSV i uke 46 for alle aldre, ikke for 0–4 år. Hun kan ha lest av tallet uten å ha valgt riktig aldersgruppe. Dette er min tolkning og ikke noe jeg har fått bekreftet.

## 8. Tilbakemeldinger fra testpersonene

### Sluttspørsmålene

Svar fra testpersonene:

**1. Hva var vanskeligst å forstå eller å finne i appen?**

«Informasjonen var ganske oversiktelig, var ikke noen utfordringer med å finne informasjon.»

**2. Var det noen ord eller forklaringer du ikke skjønte?**

«Forsto ikke hva andel positive var i oppgaven før jeg leste forklaringen i appen. Bra oversikt.»

**3. Savnet du noe i appen, eller er det noe du ville ha gjort annerledes?**

«Nei ikke som jeg kommer på, godt gjennomført arbeid av mennesker!»

### Tidligere tilbakemelding (25. november)

Før brukertesten prøvde en testperson appen og sa, ordrett: «at appen mangler overganger som en forside, at når man trykker så kommer man til en annen side, at den gjør for lite». Jeg ga derfor appen en forside med tre viruskort (issue #72, story 3.8).

## 9. Endringer jeg valgte for versjon 5.2

Etter gjennomgangen av testresultatene valgte jeg følgende løsninger for versjon 5.2:

- Jeg valgte B for varselet.
- Jeg valgte A for «sikre uker».
- Jeg valgte begge mobilrettingene.
- Jeg valgte å plassere andel som andre kolonne.

Jeg gjorde en egen vurdering av løsningene og valgte det jeg mente var best.

Jeg valgte også å utsette funn 1. Dette var det største funnet i testen, siden tre av fire testpersoner så på et annet utvalg enn de trodde. Jeg har derfor ikke behandlet dette som et løst problem.

Jeg må fortsatt vurdere hvordan dette funnet bør følges opp. En ny test på telefon kan også være nyttig for å undersøke om mobilrettingene fungerer som tenkt.

## 10. Svakheter og usikkerhet ved testen

Det er flere forhold som gjør at resultatene må vurderes med forsiktighet.

For det første deltok fire personer i stedet for de fem som var planlagt. Det gir et begrenset grunnlag for å trekke generelle konklusjoner.

For det andre er tiden for testperson 4 ikke eksakt. Notatet sier under ett minutt på begge oppgavene. Tiden for testperson 1, oppgave 2, er hentet fra hukommelse.

For det tredje ble FHI-tallene oppdatert etter at den opprinnelige fasiten for oppgave 3 var laget. Fasiten var riktig da den ble laget, men tallgrunnlaget endret seg 3. desember kl. 13.00.

Oppgave 3 var heller ikke presist nok formulert. Den ba om den siste uka det fantes tall for, uten å angi hvilken sesong som skulle brukes. Formuleringen «de minste barna» var også uklar.

Alle fire testpersonene fikk se begrepsforklaringene i appen under testen.
