# Epic 3 Context: Influensa på skjermen

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Brukeren (Sara, student uten medisinsk bakgrunn) starter på en forside med tre viruskort, går videre til en resultatside med ett klikk, kan endre utvalget i et enkelt skjema og ser varsel, graf, tabell, kildehenvisning og begrepsforklaringer for influensa, også på mobil og med tastatur. Epicen bygger `web` (FastAPI og Jinja2), `templates/`, `static/app.js`, `static/style.css` og `begreper.py` oppå det ferdige svaret fra `tjeneste.svar` i epic 2. Den rører ikke regler eller tall. KI-forklaringen og «Hent nyeste tall nå» kommer i epic 4. Story 3.8 (forside og egen resultatside, FR-27) ble lagt til 25.11.2026 etter tilbakemelding fra en testperson om at appen manglet overganger og «gjør for lite». Veiledende: 26.–28. november 2026. Mal 1 for influensa må virke senest 2. desember.

## Stories

- Story 3.1: Velge mal og utvalg på siden
- Story 3.2: Tabell, kildehenvisning og feilmelding
- Story 3.3: Graf uke for uke
- Story 3.4: Varsel om tynt datagrunnlag
- Story 3.5: Skrive tekstene til de sju begrepsforklaringene (Irene)
- Story 3.6: Begrepsforklaringer i appen
- Story 3.7: Tilgjengelighet og mobil
- Story 3.8: Forside med viruskort (etter tilbakemelding fra testperson)

## Requirements & Constraints

- **Forside (FR-27, Irenes beslutning 25.11.2026):** `GET /` uten valg viser overskrift, introteksten ordrett «Se hvordan influensa, RSV og koronavirus utvikler seg uke for uke i Norge, med tall fra Folkehelseinstituttet. Appen sier fra når tallene er for usikre til å trekke konklusjoner, og forklarer ordene underveis.», tre viruskort, teksten «Hvorfor ikke bare spørre en chatbot?» (FR-26) og avsenderlinjen. Hvert kort viser virusnavnet, andelen positive i siste uke med tall for sesongen som pågår og alle aldre, og hvilken uke det gjelder. Mangler tallene (for eksempel FHI nede), sier kortet det i stedet for å vise feil tall eller en feilside. Et klikk på kortet går til resultatsiden for viruset med sesongen som pågår og alle aldre.
- **Resultatside (FR-27):** viser viruset, et skjema der sesong og aldersgruppe kan endres, resultatet og en tydelig lenke tilbake til forsiden. Gamle adresser med valg (`/?mal=…&virus=…`) må fortsatt virke.
- **Skjema:** malene vises som spørsmål på vanlig norsk. Mal 1 er «Vis andel positive tester for [virus] i sesongen [sesong]». Mal 2 vises ikke før epic 8. Bare influensa kan velges i epic 3. Sesonglisten har bare sesonger med minst én publisert uke, og siste sesong er standard. Aldersgruppe er valgfri med «Alle aldersgrupper» som standard pluss seks grupper, uten «Ukjent alder». Knappen heter «Vis tallene».
- **Ugyldig utvalg** (manglende felt, ukjent verdi, manipulert URL) gir den norske meldingen fra `Utvalg.fra_parametre` og ingen henting. `/resultat` uten parametre sender brukeren til forsiden.
- **Rekkefølge på resultatsiden** (også på mobil, under hverandre): skjema, varsel, graf og tabell, kildehenvisning med hentetidspunkt og «FHI publiserer nye tall hver torsdag», begrepsforklaringer. Plassen til KI-forklaringen og knappen «Hent nyeste tall nå» kommer i epic 4.
- **Tabell:** kolonnene uke, tester, positive prøver og andel positive, med de samme tallene som grafen. Skjulte verdier vises som «skjult» eller «mangler», aldri som 0. «mangler» brukes bare for skjulte tall, og en uke med 0 tester viser «kan ikke regnes ut» i andelskolonnen (Irenes beslutning 24.11.2026). Usikre uker (færre enn 30 tester, skjult antall tester, eller flere positive enn tester) får tegn og fotnote. Uker med flere positive enn tester viser andelen som den er (over 100 %) og får ordrett fotnoten «Flere positive prøver enn tester denne uka. Det kan skyldes hvordan prøvene er registrert. Tolk tallet med forsiktighet.» En uke med 0 tester og flere enn 0 positive får fotnoten, men ingen andel.
- **Graf:** linjegraf med uker langs x-aksen og andel positive (%) langs y-aksen. Manglende uker og andre uker uten andel (skjult antall tester, 0 tester) gir brudd i linjen, ikke 0. Tittelen gjentar utvalget, for eksempel «Influensa, sesongen 2025/2026, alle aldersgrupper». Usikre uker har en annen punktform (for eksempel åpen sirkel), og forklaringen under grafen sier hva markeringen betyr. Den vises alltid, også uten usikre uker (Irenes beslutning 24.11.2026). Alternativteksten har utvalg og hovedtrekk.
- **Varsel:** står over grafen bare når minst én regel slår inn. Det har ikon og overskrift (ikke bare farge), lister hver regel med den ferdige setningen fra `Regelutslag` og lenker til forklaringen av «for tynt datagrunnlag». Uten utslag vises det ikke.
- **Kildehenvisning:** under graf og tabell, med FHIs kildetekst ordrett, tabellnummer, tabellnavn og hentetidspunkt i norsk tid. Den vises også når KI-forklaringen mangler.
- **FHI nede:** FR-8-meldingen på norsk uten tekniske koder. Med lagrede tall vises de med «Sist lagrede tall, hentet [dato og klokkeslett]». Uten lagrede tall vises ingen graf eller tabell, og brukeren får forslag om å prøve igjen senere. Varsel og begrepsforklaringer gjelder også for lagrede tall.
- **Begrepsforklaringer:** sju faste tekster (andel positive, test og positiv prøve, sesong, aldersgruppe, overvåkingstype, MSIS, «for tynt datagrunnlag»), høyst tre setninger hver, skrevet av Irene og ikke av KI. «Test og positiv prøve» sier at tester er personer testet for viruset den uka, og at en person telles én gang per uke (endret 1.12.2026: Irenes kontroll mot FHIs statistikkbank). Overvåkingstype sier at appen bruker vanlig klinisk praksis og nevner kort fyrtårnsystemet. De åpnes med mus, Enter og mellomrom.
- **Om appen (FR-26, Irenes beslutning 24.11.2026):** nederst på siden står den faste teksten «Hvorfor ikke bare spørre en chatbot?». Under den står avsenderlinjen «Laget av en student ved Høgskolen i Molde, med tall fra FHI. Dette er ikke en tjeneste fra FHI.» Fra 25.11.2026 står chatbot-teksten på forsiden, ikke på resultatsiden. Siden bruker ikke FHIs logo. Under hentetidspunktet står «Tallene for den siste uka kan bli justert når flere prøvesvar kommer inn.»
- **Designjustering (Irenes beslutninger 24.11.2026):** varselet har rosa bakgrunn (FHIs Rød 3, `#FBD1CD`), med ramme og ikon i Rød 1. Punktene i grafen blir mindre på smale skjermer. Verktøytipset viser tester, positive og andel. Graf og tabell markerer samme uke når brukeren peker på den ene eller går til en rad med tastaturet, og markeringen er ikke bare farge.
- **Språk:** enkel norsk bokmål, `lang="nb"`. Ingen FHI-koder (`NONSTL`, `A+B`, `pos_rate`, «Non-Sentinel», «RS-virus (A+B)») vises. Feilmeldinger og tomme tilstander sier hva som skjedde og hva brukeren kan gjøre.
- **Tilgjengelighet:** kontrast minst 4,5:1 for tekst og 3:1 for linjer og symboler i grafen. Alt virker med tastatur alene og har synlig fokusmarkering. Ingen informasjon formidles bare med farge (sjekkes i gråtoner). Alle skjemafelt har `<label>`. Siden virker fra 360 piksler bredde uten vannrett rulling, og tabellen ruller inni sin egen boks.
- **Svartid og nøkkel:** med lagrede tall vises graf, tabell og varsel på under 5 sekunder. Alt i epic 3 virker uten `.env` og uten KI-nøkkel.
- **Ferdigkriterier for hver utviklerstory:** egne tester for akseptansekriteriene (app-tester med FastAPIs `TestClient`), `uv run pytest` består uten nett og uten nøkkel, `ruff check` og `ruff format --check` består, ingen import bryter avhengighetsretningen, og README oppdateres ved endret installering, oppstart, konfigurasjon eller tester.

## Technical Decisions

- **Server-HTML:** Jinja2-maler i `templates/` (`base.html`, `index.html`). Tabell, varsel, kildehenvisning og begrepsforklaringer (`<details>`/`<summary>`) står i HTML og virker uten JavaScript. All egen JavaScript ligger i `static/app.js`, og all stil i `static/style.css`. Ingen Node og ingen byggesteg.
- **Chart.js 4.6.1** fra `cdn.jsdelivr.net` med fast versjon og `integrity`-attributt. Grafen leser tallene fra en `<script type="application/json">`-blokk laget fra samme `Dataserie` som tabellen, med `null` for manglende uker.
- **Ruter (endret 25.11.2026):** `GET /` er forsiden. Hvert viruskort bruker `tjeneste.svar` for den nyeste sesongen i sesonglisten og alle aldre, og forsiden henter aldri KI-forklaringer. `GET /resultat` med query-parametrene `mal`, `virus`, `sesong` og `alder` er resultatsiden. Mal og virus følger med som skjulte felt i skjemaet. Uten parametre sendes brukeren til `/`. `GET /` med minst ett utvalgsparameter svarer `301` til `/resultat` med samme query-streng. `POST /hent-nyeste` svarer `303` til `GET /resultat` for samme utvalg, og `GET /forklaring` tar de samme parametrene. Validering skjer bare i `domene.Utvalg.fra_parametre`. `web` kaller `tjeneste.svar(utvalg, nå)` og `tjeneste.sesonger(nå)`, og viser bare faste norske tekster. `tjeneste` fanger allerede `FhiUtilgjengelig`, markerer «sist lagrede» tall og gir en norsk melding for sesonger uten publiserte uker. Alle tre virusene (influensa, RSV, SARS-CoV-2) kan velges etter epic 6.
- **Avhengigheter:** `web` kan importere `tjeneste`, `domene` og `begreper`. `begreper.py` er en del av den rene kjernen og importerer aldri `httpx`, `anthropic`, `mellomlager`, `config` eller `web`.
- **Konfigurasjon:** `config.les_innstillinger()` kalles bare én gang, ved oppstart i `web`. Ingen modul laster `.env` ved import. App-testene overstyrer `les_innstillinger` og lager `Innstillinger` direkte, uten nøkkel og med `CACHE_DIR` lik `tmp_path`. FHI mockes med `respx`.
- **Formatering bare i Jinja2-filtre i `web`:** andel med én desimal og komma («20,8 %»), mellomrom som tusenskille, uker som «uke 50», hentetidspunkt i norsk tid (`Europe/Oslo`) som «20.11.2026 kl. 14:05». Tid lagres i UTC.
- **Kildehenvisning** lages bare av `domene.kildehenvisning(tabell, hentet)`. For 724: «Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI).» og tabellnavnet «RESPIaggr Influensa antall og andel».
- **Faste tekster:** begrepsforklaringene i `begreper.py`. Feil-, varsel- og fotnotetekster i malene. Ingen tekst lages av KI i epic 3.
- **Farger og skrift (Irenes valg 24.11.2026):** FHIs palett som CSS-variabler i `style.css`, som `app.js` leser: hovedfarge `#386E84`, varselfarge `#D14641`, bakgrunn `#FFFFFF`, tekst `#222222`. En automatisk test regner ut kontrasten. Overskrifter i Fraunces (fet, SOFT 100, WONK 0), brødtekst og tabeller i Poppins. Skriftene ligger som woff2 i `static/fonts/` med OFL-lisensene og hentes ikke fra Google.
- **Oppstart:** `cd backend && uv run uvicorn backend.web:app --reload`. Appen starter uten `.env`.
- **Navn:** moduler, funksjoner og dataklasser på norsk. Ord fra rammeverk og biblioteker beholdes på engelsk.

## Cross-Story Dependencies

- Alle stories bygger på `tjeneste.svar` og `tjeneste.sesonger` fra story 2.9 og på `Uke`, `Dataserie`, `Regelutslag` og `Kildehenvisning` fra epic 2.
- 3.1 lager `web`, `base.html` og skjemaet. 3.2–3.4 og 3.6 legger til deler av samme side.
- 3.3 bruker samme `Dataserie` som tabellen i 3.2, og testene sjekker at JSON-blokken har de samme tallene.
- 3.6 krever tekstene fra 3.5 (Irene) og legger lenken fra varselet i 3.4 til forklaringen av «for tynt datagrunnlag».
- 3.7 gjelder hele hovedskjermen (skjema, varsel, graf, tabell og begrepsforklaringer). En manuell sjekk i gråtoner, med tastatur og ved 360 piksler noteres i issuet.
- 3.8 kommer etter 3.1–3.7 og etter at epic 4 (KI-forklaring, «Hent nyeste tall nå») og epic 6 (RSV og SARS-CoV-2) er ferdige. Den flytter hele hovedskjermen til `GET /resultat` og må oppdatere omdirigeringen i `POST /hent-nyeste` og app-testene som bruker `/?…`. Forsiden har kort for alle tre virusene, med samme farger og skrifter som før. Issue #72.
- Epic 4 legger til `GET /forklaring`, KI-området med `aria-live="polite"` og `POST /hent-nyeste` på resultatsiden. Epic 5 kan skrive om ord på siden etter brukertestingen. Epic 6 åpner RSV og SARS-CoV-2 i skjemaet. Mal 2 (epic 8) bruker hel og stiplet linje i samme graf.
