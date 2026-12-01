# Oversikt over de gamle PR-ene (#77–#83)

*2. desember 2026. Laget av Claude Code. Irene bestemmer hva som skjer med hver PR.*

Alle seks PR-ene ble laget 25.–26. november. Siden da er blant annet RSV og SARS-CoV-2 (epic 6), forsiden med viruskort, «Les mer hos FHI», at tester er personer per uke, testsettet mot fasiten (7.1–7.3) og skjermbilder merget til main.

Jeg prøvde å oppdatere hver PR fra main 2. desember. Ingen hadde konflikter i git. Fem er oppdatert og pushet. #79 er **ikke** oppdatert: den flettet uten konflikt i git, men tre tester i testsettet feilet etterpå (se under). Den konflikten har jeg ikke løst selv.

| PR | Hva den gjør | Fortsatt relevant? | Konflikter | Anbefaling |
|---|---|---|---|---|
| [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77) README testet fra en ny klone (story 7.6) | Legger til «Hva appen gjør», data og kilde, begrensninger, lenker til PRD, arkitektur og epics, og hvordan uv installeres. | Delvis. Mye er nyttig, men README-en er testet 25.11, og noe stemmer ikke lenger: den sier «Tallene teller tester, ikke personer», mens appen nå sier at tester er personer per uke (1.12). Forsiden, «Les mer hos FHI», testsettet og skriptene i `backend/scripts/` er ikke nevnt. | Ingen. Oppdatert fra main, 1010 tester består. | **Oppdater.** Rett teksten om tester og personer, legg til det nye, og test fra en ny klone på nytt rett før 6.12, slik story 7.6 sier. |
| [#78](https://github.com/IBE160-2026/G63-zumbo/pull/78) Meldingen for ukjent mal viser spørsmålet | Når adressen har en ukjent mal, viser meldingen malens spørsmål med valgt virus og sesong i stedet for malens tittel. Punkt fra kodegjennomgangen av 3.1. | Ja, men lite. Meldingen vises bare når noen endrer adressen for hånd. | Ingen. Oppdatert fra main, 1015 tester består, ruff er ren. | **Merge**, hvis du vil ha punktet lukket. Ellers lukk den uten tap for brukerne. |
| [#79](https://github.com/IBE160-2026/G63-zumbo/pull/79) Færre kall til FHI | Datakallet ber om hele sesongen, og siste publiserte uke leses fra datasvaret. Dimensjonslisten hentes bare for 724 (sesonglisten). Forsiden går fra opptil seks til fire kall når ingenting er lagret. | Ja, hvis antall kall betyr noe (publisering på Vercel, story 8.3). For lokal kjøring merkes det knapt, fordi svarene lagres i 24 timer. | **Ikke oppdatert.** Ingen konflikt i git, men etter fletting feiler 3 tester i `test_testsett.py` (utvalg 6, 7 og 10, sesongen som pågår). Og den bryter AD-3, se under. | **Lukk nå, eller vent.** Ta den opp igjen i story 8.3 hvis grensen for kall blir et problem. Skal den inn, må du først bestemme om AD-3 endres. |
| [#80](https://github.com/IBE160-2026/G63-zumbo/pull/80) Statusrapport mot sensorveiledningen | `docs/status-mot-sensorveiledning.md`: for hvert kriterium hva som er gjort, hva som mangler og hva du må gjøre selv. | Delvis. Rapporten er fra 25.11, og mye som står som «mangler», er gjort siden. Funnet om `docs/ki-logg.md` gjelder fortsatt: den har fortsatt bare to oppføringer. | Ingen. Oppdatert fra main. | **Oppdater** rapporten før innleveringen 15.12, eller lukk den og lag en ny da. Ikke merge den som den er. |
| [#81](https://github.com/IBE160-2026/G63-zumbo/pull/81) Mulighetsstudie: genomovervåkning og vaksinasjon | `docs/mulighetsstudie-flere-registre.md`: om NGS- og SYSVAK-data finnes i FHIs åpne API, og hva det ville kreve å ta dem inn. Ingen endring i appen. | Ja. Den handler om Vision i product brief og er ikke påvirket av det som er merget. | Ingen. Oppdatert fra main. | **Merge**, hvis du vil ha studien med i innleveringen. |
| [#83](https://github.com/IBE160-2026/G63-zumbo/pull/83) Arkitektur: mappestrukturen stemmer med koden | Oppdaterer §6 Mappestruktur i `architecture.md`. AD-3 endres ikke. | Ja, men den er utdatert igjen: `fixtures/testsett/` står som «kommer i epic 7», men finnes nå. `fasit-inn/` og skriptene `hent_testsett.py`, `lag_fasit.py` og `skjermbilder_utvikling.py` mangler. | Ingen. Oppdatert fra main. | **Oppdater**, så merge. Den kan merges uavhengig av #79. |

## #79 og #83: konflikten med AD-3, forklart enkelt

**Hva AD-3 sier i dag:** Appen spør først FHI «hvilke uker har dere publisert for denne tabellen?» (dimensjonslisten). Den høyeste uka i svaret er «siste publiserte uke». Så ber appen om tallene for akkurat de ukene. Det er to kall per virus.

**Hva #79 gjør:** Appen hopper over det første spørsmålet og ber om tallene for hele sesongen, uke 40 til uke 20. FHI sender bare de ukene som finnes, og den høyeste uka i svaret blir «siste publiserte uke». Det er ett kall per virus. Bare influensa (724) henter fortsatt listen, fordi den trengs for å vite hvilke sesonger som finnes.

**Hvorfor det er en konflikt:** AD-3 sier at siste publiserte uke kommer fra dimensjonslisten for tabellen. Med #79 kommer den fra datasvaret. Da stemmer ikke arkitekturen med koden. I tillegg er testsettet laget etter #79: testen `test_appen_ber_fhi_om_utvalget_i_fasiten` sjekker at appen ber om nøyaktig ukene i fasiten. For sesongen som pågår, ber #79 om hele sesongen, så testen feiler for utvalg 6, 7 og 10.

**Hvordan #83 henger sammen med det:** #83 endrer bare mappestrukturen og ikke AD-3. Den er ikke avhengig av #79. Den sier bare fra om konflikten, slik at AD-3 må skrives om hvis #79 merges.

**Det du må bestemme:**

1. **Behold AD-3 (anbefalt nå):** Lukk #79. Appen gjør ett kall ekstra per virus når ingenting er lagret, men alt stemmer med arkitekturen og testene. Ta det opp igjen i 8.3 hvis det trengs.
2. **Endre AD-3:** Skriv om AD-3 slik at siste publiserte uke kommer fra datasvaret, og bestem om testen i testsettet skal sjekke «hele sesongen» i stedet for fasitukene for sesongen som pågår. Begge deler er endringer i planen og testene, så det er din beslutning. Først etter det kan #79 oppdateres.
