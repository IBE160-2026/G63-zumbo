# KI-logg

*Alle sessionen så langt gjennomgått 7. desember fylt inn der hvor det har vært mangler eller endret formatering. Der jeg ikke husket detaljene, ba jeg chatten om stikkord ut fra commits, PR-er og sesjonsloggene. Teksten og vurderingene har ikke blitt lagret inn i mappen før nå på enkelte steder. Session 11–19 ble skrevet 15. desember på samme måte.*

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

### Session 11 – Telefonen først og tre maler
*Dato: 7. desember 2026, ettermiddag*

**Jeg bestemte eller ba om:** at appen skulle ha tre maler, alle med KI-forklaring, og at mal 3 skulle vise aldersgruppene. At telefonen skulle komme før mal 2. Jeg svarte også på spørsmålene før byggingen: endringen vises som nøytrale tall, toppuka velges blant alle ukene og får varsel (R6) når den er usikker, og en lenke i stedet for QR-kode.

**KI foreslo eller gjorde:** Claude Code oppdaterte PRD, epics og arkitektur og bygget telefonstoryen: faner, «Du ser nå», teksten ved knappen, nøkkeltall, markert toppuke og R6. Kodegjennomgangen fant to viktige og syv små feil, som ble rettet.

**Jeg kontrollerte:** sjekket løsningen på min egen telefon og noen utvalg mot regnearket, blant annet at influensa 2025/2026 for alle aldre har høyeste andel 28,8 % i uke 51.

**Min vurdering:** Jeg prioriterte telefonen fordi brukertesten viste at brukerne ikke så hvilket utvalg de så på. «Du ser nå» og teksten ved knappen skulle løse det.

---

### Session 12 – Mal 2
*Dato: 7. desember 2026, kveld*

**Jeg bestemte eller ba om:** å bygge mal 2 før mal 3. Jeg godkjente endringene i PRD-en med egne endringer: egen promptfil, egne grenser for «få uker» (influensa 10 %, RSV og SARS-CoV-2 tre uker), begge andelene i parentes og nøkkeltallet «Høyeste forrige sesong».

**KI foreslo eller gjorde:** Claude Code bygget mal 2 og skrev to lagrede KI-forklaringer. Kodegjennomgangen fant åtte feil, og sju ble rettet. Én av dem var en feil som mal 2 hadde laget i mal 1.

**Jeg kontrollerte:** at ingenting ble lagt utenfor arbeidsmappen, og endringene i PRD-en før byggingen startet.

**Min vurdering:** Det var riktig å se PRD-endringene før koden ble skrevet. Da kunne jeg endre reglene før de ble bygget inn.

---

### Session 13 – Skjermbilder, README og første runde i SM-4
*Dato: 8. desember 2026*

**Jeg bestemte eller ba om:** skjermbilder i 375 px og med 200 % tekst, at README-en skulle følges ordrett fra en ny klone, oppdatert sprint-status og en telling av commits med Claude.

**KI foreslo eller gjorde:** Claude Code tok skjermbildene og fulgte README-en. Den første runden med skjermbilder ga ikke 200 % tekst, og Claude Code oppdaget selv at bildene var like de vanlige.

**Jeg kontrollerte:** vurderte de 13 første KI-forklaringene mot fem kriterier. 12 av 13 besto. Tekst 9 hadde for mange tall i én setning.

**Min vurdering:** Skjermbildene viste feil jeg ikke ville sett ellers, for eksempel tekst som ble kuttet med stor skrift. Merknadene fra vurderingen av forklaringene ble til fem endringer i promptene.

---

### Session 14 – Kommentarer og merge etter min liste
*Dato: 8. desember 2026, kveld*

**Jeg bestemte eller ba om:** at Claude Code skulle følge lista mi over kommentarer og merge i rekkefølge, og stoppe og spørre ved konflikt om tall, regler, PRD eller arkitektur.

**KI foreslo eller gjorde:** Claude Code la inn kommentarene mine merket med [Irene, via Claude Code] og merget ti pull requests. Ved en konflikt i PRD-en stoppet den og spurte.

**Jeg kontrollerte:** valgte at begge sidene av konflikten i PRD-en skulle tas med. Det ble sjekket at uke 18 og 19 i 2025 er like hos FHI for alle tre virusene.

**Min vurdering:** Stoppregelen virket. Claude Code tok ikke valget selv da det kom en konflikt i kravene.

---

### Session 15 – Mal 3
*Dato: 8. desember 2026, natt*

**Jeg bestemte eller ba om:** godkjente endringene i PRD-en for mal 3. At det ikke skulle lages en ny regel for uke 18 og 19, men at det skulle stå i beskrivelsen.

**KI foreslo eller gjorde:** Claude Code bygget mal 3 med varsel per aldersgruppe, R6 for gruppa med høyest andel, testdata fra FHIs oppdatering 3. desember og to lagrede KI-forklaringer. Grafen ble rettet etter skjermbildene.

**Jeg kontrollerte:** endringene i PRD-en før byggingen, og tallene i fasiten senere (se Session 16).

**Min vurdering:** Mal 3 bygger direkte på funnet fra brukertesten. Alle seks aldersgruppene vises samtidig, slik at brukeren ikke trenger å bytte.

---

### Session 16 – Fasit for mal 3 og andre runde i SM-4
*Dato: 10. desember 2026*

**Jeg bestemte eller ba om:** en liste med seks punkter: merge av mal 3, en ny runde i SM-4, README, sprint-status, rydding og en innleveringssjekk. Jeg ville laste ned tallene til fasiten for mal 3 før FHI oppdaterte torsdag kl. 13.

**KI foreslo eller gjorde:** Chatten ga meg formlene til fasiten for mal 3. Claude Code merget mal 3 og fulgte README-en fra en ny klone. I andre runde av SM-4 skrev Opus 15 nye forklaringer i samme samtale som vurderingen.

**Jeg kontrollerte:** regnet ut fasiten for mal 3 i Excel. Alle 18 aldersgrupper og nøkkeltallene stemte med appen.

**Min vurdering:** Fasiten for mal 3 ble regnet ut, men fila ble ikke lagret eller committet. Det som bare ligger lokalt, er ikke levert.

---

### Session 17 – SM-4 med Haiku
*Dato: 12. desember 2026*

**Jeg bestemte eller ba om:** at forklaringene fra andre runde skulle merkes som ugyldige, fordi de var skrevet med vurderingen som kontekst. At alle 15 skulle lages på nytt av en ren Haiku-agent og lagres uten retting. Om natten bestemte jeg å godta funnene uten en ny runde.

**KI foreslo eller gjorde:** Claude Code laget de 15 forklaringene på nytt med Haiku, merket de gamle og rettet PRD-en. 1318 tester var grønne.

**Jeg kontrollerte:** vurderte de 15 Haiku-svarene mot de fem reglene, og fant at tekst 2, 3 og 9 brøt regel 3 ved å sjekke hver uke mot dataene.

**Min vurdering:** Den mekaniske sjekken fant ikke bruddene på regel 3. En test som bare sjekker form, gir falsk trygghet.

---

### Session 18 – Ferdig med koden
*Dato: 13. desember 2026*

**Jeg bestemte eller ba om:** at appen var ferdig. Jeg skrev vurderingen av Haiku-svarene inn i dokumentet for SM-4 og la inn kommentaren min før jeg merget.

**KI foreslo eller gjorde:** Claude Code rettet beskrivelsen av pull requesten etter at jeg hadde godkjent det.

**Jeg kontrollerte:** merget SM-4 etter at vurderingen og kommentaren var på plass.

**Min vurdering:** Jeg ventet med merge til vurderingen sto i dokumentet, fordi SM-4 handlet om hvordan KI-forklaringene skulle vurderes.

---

### Session 19 – Innlevering
*Dato: 15. desember 2026*

**Jeg bestemte eller ba om:** å ta innleveringssjekken og kommentarsjekken ut av repoet, å merge README-en og loggene, å legge inn brukertest-resultatet, å lage fasiten for mal 3 på nytt og å merke de to umerkede kommentarene fra Claude Code. Jeg ba også om hjelp til å skrive ferdig refleksjonsrapporten.

**KI foreslo eller gjorde:** Chatten sjekket pull requestene mot GitHub og fant at to kommentarer fortsatt var umerket. Den laget formlene til fasiten for mal 3 på nytt og sjekket at de ga de samme tallene som før. Den satte opp brukertest-resultatet som Markdown og formulerte deler av refleksjonsrapporten ut fra mine stikkord. Claude Code laget og merget pull requestene etter mine instruksjoner, med mine kommentarer.

**Jeg kontrollerte:** godkjente hver kommentar og hver tekst før den ble lagt inn. Ba om å ta bort PR-numre og KI-preg i rapporten. Chatten tok selv feil om hva faglærer ba om i tilbakemeldingen, og rettet det.

**Min vurdering:** Mye ble gjort i siste liten. Fasiten for mal 3 og den nyeste versjonen av refleksjonsnotatet fantes bare lokalt, og begge gikk tapt. Det viser at det som ikke er lagret og committet, ikke finnes.

---
