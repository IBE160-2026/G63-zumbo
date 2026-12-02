# Forslag etter funn fra brukertesten og skjermbildene

*2. desember 2026. Skrevet av Claude Code. Koden er ikke endret.*

Dette er mulige løsninger på fire funn. Ingen løsning er anbefalt. Irene bestemmer etter at alle brukertestene er gjort, og velger kanskje noe annet enn det som står her.

Funn 1–3 kommer fra brukertesten (story 5.1). Funn 4 kommer fra skjermbildene i [#91](https://github.com/IBE160-2026/G63-zumbo/pull/91).

**Arbeid** er grovt anslått:
- **Lite:** under en time, med tester.
- **Middels:** noen timer.
- **Stort:** en dag eller mer.

Alle endringer i tekst eller oppførsel må også rettes i testene som sjekker den gamle teksten (`test_web_*.py`, `test_stil.py`) og i [testoversikten](testoversikt.md).

## 1. Byttet aldersgruppe uten å trykke «Vis tallene»

**Funn:** Testpersonen byttet aldersgruppe, men trykket ikke «Vis tallene». Hen leste av tallene for alle aldre uten å merke det.

**Slik virker det i dag:** Sesong og aldersgruppe er to nedtrekkslister i et vanlig skjema (`templates/resultat.html`). Ingenting skjer før man trykker «Vis tallene». Overskriften over grafen og tabellen sier hvilket utvalg som vises («Influensa, sesongen 2024/2025, alle aldersgrupper»), men den står et stykke under skjemaet.

| Løsning | Fordeler | Ulemper | Arbeid |
|---|---|---|---|
| **A. Siden oppdateres med en gang** et valg endres (JavaScript sender skjemaet ved `change`). Knappen blir stående for dem uten JavaScript. | Man kan ikke lenger lese tall for et annet utvalg enn det man har valgt. Ett steg mindre. | Siden lastes på nytt mens man velger, og det kan overraske. Med tastatur kan piltastene bytte verdi og sende skjemaet før man er ferdig. Det kan bryte WCAG 3.2.2 (ingen uventet kontekstendring ved input), så det må testes nøye med tastatur og skjermleser. | Middels |
| **B. Varsel når valget ikke er vist:** når valget i en liste er forskjellig fra utvalget som vises, kommer en tekst ved knappen, for eksempel «Du har endret valget. Trykk «Vis tallene» for å se de nye tallene.» Knappen kan også bli tydeligere. | Brukeren bestemmer fortsatt selv når siden lastes. Ingen problemer med tastaturet. Virker sammen med dagens skjema. | Ett ord til å lese. Krever litt JavaScript. Uten JavaScript er det som i dag. | Lite til middels |
| **C. Valgt utvalg står tydeligere** rett under skjemaet, for eksempel «Du ser nå: alle aldersgrupper, 2024/2025», og tabell og graf gjentar aldersgruppen tydeligere. | Ingen JavaScript. Hjelper også dem som kommer til siden via en lenke. | Løser ikke at man glemmer knappen. Brukeren må selv se at teksten og valget ikke stemmer. | Lite |

## 2. Varsel bare fra R5: testpersonen leste begrepslista i stedet for begrunnelsen

**Funn:** Når bare R5 slår inn («Perioden går over 1. mars 2025 …»), leste testpersonen begrepslista nederst i stedet for begrunnelsen i varselet. Overskriften «For tynt datagrunnlag» passer kanskje dårlig, for R5 handler ikke om for lite data. Den handler om at tallene før og etter 1. mars ikke kan sammenlignes.

**Slik virker det i dag:** Varselet har alltid overskriften «For tynt datagrunnlag», teksten «Tallene bør tolkes med forsiktighet fordi:», én linje per regel og lenken «Hva betyr dette?» til begrepslista (FR-19).

| Løsning | Fordeler | Ulemper | Arbeid |
|---|---|---|---|
| **A. Overskriften følger reglene:** bare R5 gir for eksempel «Tallene kan ikke sammenlignes over hele perioden». R1–R4 gir «For tynt datagrunnlag». Flere typer gir en felles overskrift, for eksempel «Tolk tallene med forsiktighet». | Overskriften sier hva som er galt. Det passer med SM-5 (om tallene er sikre, og hvorfor). | FR-19, begrepet «For tynt datagrunnlag» og fasiten i brukertestmanuset må endres. Flere overskrifter å holde orden på. | Middels |
| **B. Samme overskrift, men begrunnelsen kommer først og er tydeligere:** regelteksten først, med uthevet første del. «Hva betyr dette?» flyttes ned eller gjøres mindre. | Ingen endring i kravene. Lett å teste. | Overskriften er fortsatt misvisende for R5. Det er usikkert om det hjelper nok. | Lite |
| **C. Fast overskrift som passer alle regler,** for eksempel «Tolk tallene med forsiktighet», og «for tynt datagrunnlag» står bare i linjene for R1–R4. | Én overskrift, som er riktig for alle regler. | Begrepet «For tynt datagrunnlag» i begrepslista og i PRD-en må skrives om. Overskriften blir mindre konkret. | Middels |

## 3. Testpersonen trodde grafen viste «bare sikre uker»

**Funn:** Testpersonen trodde grafen bare viste sikre uker.

**Slik virker det i dag:** Under grafen står «● Sikker uke ○ Usikker uke: færre enn 30 tester eller flere positive prøver enn tester. Uker uten andel … gir brudd i linjen.» Grafen viser alle uker. Usikre uker har åpen sirkel.

| Løsning | Fordeler | Ulemper | Arbeid |
|---|---|---|---|
| **A. Forklaringen bare når det finnes usikre uker:** uten usikre uker står for eksempel «Alle ukene har nok tester.» i stedet for symbolene. | Forklaringen sier bare det som gjelder for utvalget. «Sikker uke» blir ikke lest som en beskrivelse av hele grafen. | Forklaringen ser ulik ut fra utvalg til utvalg. Malen og testene for forklaringen må endres. | Lite til middels |
| **B. Ny ordlyd:** for eksempel «Grafen viser alle uker. ● nok tester, ○ usikker uke: …». | Liten endring. Sier rett ut at alle uker er med. | Lengre tekst. Det er usikkert om folk leser den. | Lite |
| **C. Usikre uker vises tydeligere i selve grafen,** for eksempel med en egen etikett eller et skravert felt, og forklaringen flyttes over grafen. | Man ser i grafen at usikre uker er med. | Mer arbeid i `app.js`, og må holde kravene til kontrast og at ingenting vises bare med farge (NFR-4, NFR-7). Grafen blir mer travel. | Middels til stort |

## 4. Funn på mobil fra skjermbildene ([#91](https://github.com/IBE160-2026/G63-zumbo/pull/91))

### 4a. 200 % tekst: ord deles midt i, og forsiden ruller vannrett

**Funn:** Med 200 % tekst i 375 px blir forsiden 480 px bred, og ord deles midt i («luftveisvir-us», «Folkehelseinstitutte-t», «datagrunnl-ag»). Valget «Alle aldersgrupper» kuttes. Teksten i grafen blir ikke større.

| Løsning | Fordeler | Ulemper | Arbeid |
|---|---|---|---|
| **A. Retting i CSS:** kortene ligger i et rutenett med `minmax(14rem, 1fr)` (`style.css` linje 125). Med 200 % tekst er 14rem 448 px, altså bredere enn skjermen. Det kan bli `minmax(min(14rem, 100%), 1fr)`. Ordene deles midt i fordi `overflow-wrap: break-word` står på linje 74. `hyphens: auto` med `lang="nb"` deler i stedet med bindestrek på riktig sted. | Retter årsaken. Orddeling med bindestrek på riktig sted er lettere å lese. | Orddelingen avhenger av nettleseren. Må sjekkes i flere nettlesere og på ekte telefon. | Lite |
| **B. Mindre overskrifter på smal skjerm** (`clamp()` på skriftstørrelsene), så lange ord får plass. | Enkelt. Hjelper også uten 200 % tekst. | Løser ikke alt ved 200 %. Endrer utseendet og testene i `test_stil.py`. | Lite |
| **C. Grafteksten følger tekststørrelsen:** `app.js` leser skriftstørrelsen fra siden når grafen tegnes. | Grafen blir lesbar med stor tekst. | Grafen kan bli trang på mobil. Må tegnes på nytt når tekststørrelsen endres. | Middels |

A og B kan kombineres. C gjelder bare grafen.

### 4b. Tabellen ruller for seg uten at det synes

**Funn:** I 375 px er kolonnen «Andel positive» skjult til man ruller sidelengs i tabellen. Ingenting viser at det finnes mer til høyre.

| Løsning | Fordeler | Ulemper | Arbeid |
|---|---|---|---|
| **A. Synlig hint:** skygge eller toning i høyre kant av tabellen når det finnes mer, og eventuelt teksten «Rull sidelengs for å se andelen». | Liten endring. Tabellen er som før. | Skygger kan være vanskelige å se. Teksten tar plass. | Lite |
| **B. «Andel positive» som andre kolonne,** så den viktigste kolonnen synes uten å rulle. | Det viktigste tallet synes alltid. | Ny rekkefølge i tabellen. Grafen og KI-prompten bruker en annen rekkefølge. Testene for tabellen må endres. | Lite |
| **C. Smalere tabell på mobil:** kortere kolonnenavn («Pos.», «Andel») eller to linjer i overskriftene, så alle fire kolonner får plass i 375 px. | Ingen rulling. | Forkortelser er vanskeligere å forstå (NFR-3). Ved 200 % tekst ruller den kanskje likevel. | Lite til middels |
