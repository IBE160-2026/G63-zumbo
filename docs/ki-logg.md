# KI-logg

*Alle sessionen så langt gjennomgått 7. desember fylt inn der hvor det har vært mangler eller endret formatering. Der jeg ikke husket detaljene, ba jeg chatten om stikkord ut fra commits, PR-er og sesjonsloggene. Teksten og vurderingene har ikke blitt lagret inn i mappen før nå på enkelte steder.*

## Slik jobbet jeg
Jeg brukte to KI-verktøy med ulike roller. Jeg bestemte hva appen skulle gjøre og hvorfor. Claude i chat hjalp meg å planlegge og foreslo hvordan det kunne gjøres. Claude Code skrev koden og testene. Jeg kontrollerte resultatet mot FHIs egne tall, mot fasiten jeg regnet ut selv, i nettleseren og med testpersoner.

Promptene til Claude Code ble ofte formulert i chatten. Innholdet og beslutningene i dem var mine, og jeg endret dem før bruk når noe ikke stemte med det jeg ville.

Jeg kan ikke lese all koden linje for linje. Derfor ba jeg KI-en gå gjennom koden, og jeg bygde kontroller som ikke krever at jeg leser den: automatiske tester, kodegjennomgang før merge og sammenligning med FHIs tall. Der jeg har fagkunnskap, sjekket jeg selv: begreper, kilder og om tallene var rimelige.

## Mal for hver økt

### Session N – kort tittel
*Dato: …*

**Jeg bestemte eller ba om:**

**KI foreslo eller gjorde:**

**Jeg kontrollerte:**

**Min vurdering:** 2–4 setninger

---

### Session 1 – Tolke tilbakemeldingen på product brief
*Dato: 6. oktober 2026*
- **Verktøy:** Claude (chat)
- **Prompt:** Limte inn faglærerens tilbakemelding (`docs/tilbakemelding-product-brief.md`) og ba om en enklere forklaring av hva som mangler.
- **Svar (kort):** Briefen beskriver både fritekst og maler og må bestemme seg for malbasert v1. I tillegg trengs en fast regel for «for tynt datagrunnlag», et testsett med 10 spørsmål med fasit, én hovedbruker, sletting av duplikatbriefen, og oppsett av BMAD med PRD.
- **Hva jeg gjorde:** _noterte forandringene jeg må gjøre og begynte å endre product brief_

### Session 2 – Sjekkliste fra sensorveiledningen
*Dato: 14. oktober 2026*
- **Verktøy:** Claude (chat)
- **Prompt:** Lastet opp sensorveiledningen for del 1 og ba om en sjekkliste jeg kan legge i repoet og krysse av underveis.
- **Svar:** Lagde `docs/sjekkliste.md` med punkter fra både tilbakemeldingen og sensorveiledningen, sortert i den rekkefølgen jeg bør jobbe.
- **Hva jeg gjorde:** La sjekklisten inn i repoet. 
- **Commit:** `1bd7ecc`

### Session 3 – BMAD settes opp
*Dato: 6. november 2026*

**Jeg ba om:** BMAD v6 i stedet for v7 

**KI gjorde:** bmad-help fant at briefen ikke var committet, og nektet å committe en gammel versjon · tok feil om én dato

**Jeg kontrollerte:**

**Min vurdering:** jeg gikk med det KI foreslo denne gangen. Det virket fornuftig å ikke committe en gammel versjon.

### Session 4 – Ny retning, PRD og arkitektur
*Dato: 20. november 2026*

**Jeg ba om:** ny innramming (beredskap) i stedet for nytt register · R2, R3, uke 53. Bestemte lengden på KI-forklaringen. Jeg ønsket også at tallene skulle være senest 24 timer gamle og ikke torsdagsregelen. Altså hver torsdag som KI foreslo· Ønsket også «Hent nyeste tall nå» (FR-25)

**KI gjorde:** bmad-prd stilte fire spørsmål · fant at RSV (A+B) teller ukjent type · foreslo torsdagsregelen · mistolket technology.md · ni funn i gjennomgangen

**Jeg kontrollerte:** oppdaget at torsdagsregelen likevel sto i arkitekturen selv om jeg ba om å endre den

**Min vurdering:** Jeg valgte beredskap fordi det er mer aktuelt nå, og etter mer research så jeg at FHI allerede har egne registre og oversikter. I PRD-gjennomgangen viste ekte tall at to av reglene mine ikke slår inn, så eksemplene ble endret. Jeg avviste torsdagsregelen og valgte 24 timer fordi jeg ønsket så ferske tall som mulig. Med en fast tid kunne tall hentet før FHI hadde publisert, blitt regnet som ferske i en hel uke. Senere så jeg at FHI publiserer rundt kl. 13 på torsdager, så en regel på kl. 12 ville truffet feil. Jeg lærte også at KI kan gjøre feil selv om man setter rammer: beslutningen min havnet likevel feil i arkitekturen, og jeg måtte rette den.

### Session 5 – Første stories og første feil
*Dato: 23. november 2026*

**Jeg ba om:** full arbeidsflyt per story. Jeg la inn stoppregel (forklarer mer i min vurdering) og merge-kommandoen først når alle valg er tatt. Selv om mye var selvstyrt av KI ønsket jeg også å lære underveis og dobbeltsjekke så jeg ba om forklaring av alle kommandoer for hver kommando den gir meg. 

**KI gjorde:** story 1.1–1.5 og 2.1. Den hoppet over BMADs stoppunkter, seks feil funnet i gjennomgangen av 1.1

**Jeg kontrollerte:** tabellnavn og kildetekst for 724 mot FHI sine nettsider. Jeg utvidet #42 to ganger og merget #43 for tidlig men rettet i #44

**Min vurdering:** Jeg la inn stoppregelen for å få mer kontroll, styre mer og oppdage feil tidligere. Etter at jeg merget #43 for tidlig, rettet jeg det opp, og fra da av spurte jeg alltid hva som var merget. Jeg ba også om en forklaring før jeg godkjente, og den avslørte en feil som PR-beskrivelsen sa var rettet. Kildeteksten for tabell 724 sjekket jeg selv fordi det er mer pålitelig. Da er jeg mer involvert, og det blir en ekstra kilde, slik at det er dobbeltsjekket.

### Session 6 – Tempo og faglige valg
*Dato: 24. november 2026*

**Jeg ba om:** flere stories på rad hvor Claude Code merger rutine mens jeg merger kontrollreglene. Ba den vise uker over 100 % og merke dem usikre (mot chattens råd). La til ny fotnote · reglene i prompten · FHIs farger, Fraunces og Poppins, rosa varsel, Blå 1 · «hvorfor ikke en chatbot?» (FR-26) · bare abonnementet, ingen API-nøkkel · kommentarer i jeg-form

**KI foreslo:** epic 2 og 3 · chatten foreslo datafeil-løsningen · feil råd om stablede PR-er · Claude Code oppdaget #49

**Jeg kontrollerte:** appens andel mot FHIs statusrapporter (uke 5, 8, 9, 10) · begrepet «Test» mot statusrapporten (#59, se Session 8)

**Min vurdering:** Jeg ville at merging skulle gå raskere, men jeg ville fortsatt ha kontroll. Derfor fikk Claude Code merge de enkle storyene, og jeg merget kontrollreglene selv. Med uker over 100 % ville jeg være åpen om FHIs tall. Jeg var ikke sikker på om feilen lå hos FHI, så jeg viste tallene og merket dem som usikre. Jeg rettet også «Test», men fant senere ut at jeg tok feil.

### Session 7 – Ferdig mal 1, og en streng vurdering
*Dato: 25.–26. november 2026*

**Jeg bestemte og ba om:** forside etter testpersonens tilbakemelding, mulighetsstudie, ba om streng vurdering fra chatten --> «bevis før funksjoner», spurte hvordan jeg kunne ta mer styring

**KI foreslo eller gjorde:** epic 4 og 6 · CI med feil versjon av et verktøy · kommentarsjekk, testoversikt, fasitskjema

**Jeg kontrollerte:** «Koronavirus (SARS-CoV-2)» på forsiden og utfordret vurderingen av hvem som fanget feilene

**Min vurdering:** Jeg ba om en streng vurdering fordi jeg ville se hvordan jeg lå an, så jeg kunne planlegge videre. Jeg fikk inntrykk av at jeg kanskje ikke hadde så mye styring som jeg ønsket, og jeg trengte oversikt. Etter vurderingen bestemte jeg «bevis før funksjoner»: Jeg stoppet nye funksjoner en stund og brukte tiden på å vise at det som allerede fantes, var riktig. Jeg måtte gå nøye gjennom. Tilbakemeldingen fra testpersonen tok jeg på alvor fordi jeg ville ha en vurdering utenfra. Jeg ønsket selv en mer dynamisk og utviklet app. Når jeg ber chatten eller Claude Code gå gjennom noe, er det også en måte å styre på. Jeg kan ikke lese alle linjene med kode, men jeg kan sørge for at koden blir gjennomgått slik at feil blir funnet.

### Session 8 – Fasiten og «tester er personer»
*Dato: 1. desember 2026*

**Jeg bestemte eller ba om:** påminnelser om kommentarer · «Les mer hos FHI» som lenker, ikke henting eller KI-sammendrag · forenklet fasit (9 + 1 utvalg) · teksten som følger FHIs metadata · regel om summen av testede

**KI foreslo eller gjorde:** formler til regnearket· testsettet (#87) · spørsmålet om summen av testede

**Jeg kontrollerte:** lastet ned og regnet ut fasiten selv i excel,   jeg leste «Om dataene» og sammenlignet tallene, og fant at tester er personer, stikkprøver før merge av #87

**Min vurdering:** Jeg dobbeltsjekket på nett hva FHI regner som tester og ba chatten sammenligne det med tallene i appen. Da fant jeg ut at tester er personer per uke og ikke analyser, slik jeg hadde rettet det til 24. november. Det var fordi jeg mente at jeg burde ha flere kilder der hvor det er mulig. Fasiten lastet jeg ned og regnet ut selv fordi den skulle være mitt eget arbeid men samtidig stemme uavhengig av FHI sin live-oppdaterte tall. Jeg valgte at «Les mer hos FHI» skulle være lenker fordi appen ikke skulle ha en chatbot ennå. Jeg ville at brukeren skulle få mer informasjon. Jeg ba også om at KI ikke skulle tolke eller forklare FHIs rapporter selv. Av dette lærte jeg å dobbeltsjekke med en gang, og før jeg committer. Jeg sjekker også flere kilder, og hva jeg faktisk bruker som kilde. For eksempel sjekket jeg utvalg 7 og uke 51 mot mitt eget regneark før testsettet ble merget. Jeg sammenlignet også statistikkbanken, statusrapporten og appens tall og fant at FHI teller testene på tre ulike måter.

### Session 9 – Brukertesten
*Dato: 2.–3. desember 2026*

**Jeg bestemte:** fremskyndet testen · fasit merget før testen · Wi-Fi for fysiske, Zoom for de på avstand · testpersonene skriver sluttspørsmålene · jeg skriver resultatet selv · B for varselet (mot KI-ens anbefaling) · andel som 2. kolonne · ventet med funn 1

**KI foreslo eller gjorde:** manus, notatark, skjermbilder, 5.2 del 1 (#94)

**Jeg kontrollerte:** fjernet «Irene bekrefter» etter egen gjennomgang og vurderte alle svarene mot fasiten. Måtte ha en ny fasit for oppgave 3 etter FHIs oppdatering

**Min vurdering:** Jeg ble veldig overrasket over at de ikke skjønte at de måtte trykke «Vis tallene» for å oppdatere tabellen. Tre av fire så på feil tall uten å merke det. Jeg ventet med å velge løsning, fordi jeg kanskje skulle få en femte testperson, og hun skulle teste samme versjon som de andre. For varselet valgte jeg B. Jeg ville at de ikke skulle lete lenger enn varselet for å finne forklaringen. Sluttspørsmålene lot jeg dem skrive selv. Da kunne de tenke seg om uten tidspress, for jeg så at det stresset noen at det tok så lang tid. Og jeg ville ha deres egne ord, uten at jeg stod over dem.

### Session 10 – Etter brukertesten
*Dato: 7. desember 2026*

**Jeg bestemte:** Jeg fikk ikke en femte testperson og bestemte å gå videre med fire. Jeg ville at rollene skulle komme tydelig fram i loggen.

**KI foreslo eller gjorde:** Claude Code byttet ut oppsettet i loggfila.

**Jeg kontrollerte:** rettet en unøyaktig påstand fra chatten om hva jeg ba om

**Min vurdering:** Det gikk greit å skrive loggen i ettertid. Der jeg ikke husket detaljene, ba jeg chatten om stikkord. Det var viktig for meg at rollene kom fram, fordi det til tider kunne se ut som om chatten tok alle avgjørelsene. Hvis jeg skulle startet på nytt, ville jeg vært tydeligere på rollefordelingen og mer bevisst på den fra begynnelsen.

---
