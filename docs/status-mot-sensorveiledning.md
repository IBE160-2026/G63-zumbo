# Status mot sensorveiledningen (del 1)

Skrevet 26.11.2026 som utkast og oppdatert 2.12.2026, dagen før brukertesten. Irene går gjennom rapporten og krysser av i [sjekklisten](sjekkliste.md) selv.

**Kilder.** Selve sensorveiledningen ligger ikke i repoet. Rapporten følger de sju kriteriene og vektene slik de står i [tilbakemeldingen på product brief](tilbakemelding-product-brief.md) (§2), og punktene i [sjekklisten](sjekkliste.md), som bygger på sensorveiledningen. Sjekk kriteriene mot den fullstendige sensorveiledningen før innlevering.

**Tilstand 2.12.2026.** 380 commits på main. Siden 26.11 er [#76](https://github.com/IBE160-2026/G63-zumbo/pull/76), [#82](https://github.com/IBE160-2026/G63-zumbo/pull/82), [#84](https://github.com/IBE160-2026/G63-zumbo/pull/84), [#85](https://github.com/IBE160-2026/G63-zumbo/pull/85), [#86](https://github.com/IBE160-2026/G63-zumbo/pull/86), [#87](https://github.com/IBE160-2026/G63-zumbo/pull/87) og [#88](https://github.com/IBE160-2026/G63-zumbo/pull/88) merget. Epic 1, 2, 4 og 6 er ferdige, og alle stories i epic 3 er ferdige (sprint-status sier fortsatt `in-progress` til [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89) er merget). Epic 5 (brukertesting) starter med testen 3.12. I epic 7 er 7.1–7.3 ferdige, 7.4 ligger i [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89), og 7.5 og 7.6 gjenstår. Epic 8 (mal 2 og Vercel) er strekkmål og valgfritt. Disse PR-ene er åpne:

| PR | Hva |
|---|---|
| [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77) | README (story 7.6), oppdatert 2.12 |
| [#78](https://github.com/IBE160-2026/G63-zumbo/pull/78) | Meldingen for ukjent mal viser spørsmålet |
| [#79](https://github.com/IBE160-2026/G63-zumbo/pull/79) | Færre kall til FHI. Venter på beslutning om AD-3 |
| [#80](https://github.com/IBE160-2026/G63-zumbo/pull/80) | Denne rapporten |
| [#81](https://github.com/IBE160-2026/G63-zumbo/pull/81) | Mulighetsstudie: genomovervåkning og vaksinasjon |
| [#83](https://github.com/IBE160-2026/G63-zumbo/pull/83) | Arkitektur: mappestrukturen |
| [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89) | Story 7.4: KI-forklaringer for testsettet |
| [#90](https://github.com/IBE160-2026/G63-zumbo/pull/90) | Oversikt over de gamle PR-ene |
| [#91](https://github.com/IBE160-2026/G63-zumbo/pull/91) | Skjermbilder av appen, med funn på mobil |
| [#92](https://github.com/IBE160-2026/G63-zumbo/pull/92) | To tester sjekker nå appens egen kode |

## Oversikt

| Kriterium | Vekt | Status | Det viktigste som mangler |
|---|---|---|---|
| 1. Prosess og KI-styring | 30 % | Godt i gang | KI-loggen har bare to oppføringer |
| 2. Funksjonalitet og omfang | 20 % | Kjerneflyten er ferdig | Én mal, ikke 3–5 |
| 3. Kvalitetssikring og testing | 15 % | Nesten ferdig | Gjennomgangen av KI-forklaringene (SM-4, story 7.5) |
| 4. Design og brukeropplevelse | 10 % | Ferdig, brukertest 3.12 | Resultatet av brukertesten og funnene på mobil i #91 |
| 5. Kodekvalitet og arkitektur | 10 % | Godt | Mappestrukturen i arkitekturen er utdatert |
| 6. README og kjørbarhet | 10 % | Nesten ferdig | Merge #77 og test fra en ny klone før 6.12 |
| 7. Ryddighet i repoet | 5 % | Godt | Gå gjennom rotmappen før innlevering |

## 1. Prosess og KI-styring (30 %)

**Gjort**
- BMAD er satt opp i [`_bmad/`](../_bmad/), og planen ligger i [`_bmad-output/`](../_bmad-output/): [PRD](../_bmad-output/planning-artifacts/prds/prd-fhi-helsedata-2026-11-06/prd.md), [arkitektur](../_bmad-output/planning-artifacts/architecture/architecture.md), [epics og stories](../_bmad-output/planning-artifacts/epics.md) og [sprint-status](../_bmad-output/implementation-artifacts/sprint-status.yaml).
- Hver story har et issue (#1–#40), egen branch og en PR. Én spec per story ligger i [`_bmad-output/implementation-artifacts/`](../_bmad-output/implementation-artifacts/), og ting som er utsatt fra kodegjennomgangene, står i [`deferred-work.md`](../_bmad-output/implementation-artifacts/deferred-work.md).
- Beslutninger er skrevet ned med begrunnelse: i PRD-en (§11 «Avvik fra planen», for eksempel forsiden i FR-27 etter tilbakemelding fra en testperson) og i arkitekturen (AD-1 til AD-11, §1 om hvorfor `technology.md` ikke brukes).
- Planen er oppdatert når den endret seg, for eksempel PRD-en i [#59](https://github.com/IBE160-2026/G63-zumbo/pull/59) og sprint-status i hver story.
- Sesjonslogger for hver arbeidsøkt med KI ligger i [`.logs/irene-zumbo/`](../.logs/irene-zumbo/) (46 filer), med åpne punkter i [`issues.md`](../.logs/irene-zumbo/issues.md).
- Prompten til KI-forklaringen er skrevet av KI og rettet og godkjent av Irene ([#64](https://github.com/IBE160-2026/G63-zumbo/pull/64), [#65](https://github.com/IBE160-2026/G63-zumbo/pull/65)).
- Irene kontrollerte KI-arbeidet mot kildene: fasiten for testsettet er hentet for hånd fra statistikkbanken ([#86](https://github.com/IBE160-2026/G63-zumbo/pull/86)), og kontrollen der viste at «tester» er personer per uke, ikke prøver ([#85](https://github.com/IBE160-2026/G63-zumbo/pull/85)). Fasiten i brukertestmanuset er bekreftet av Irene, og KI-en rettet «under 1 % i mai» til «rundt 1 %» fordi uke 19 er 1,0 % ([#76](https://github.com/IBE160-2026/G63-zumbo/pull/76)).
- Avvik fra planen står med dato og «Irenes beslutning», for eksempel KI-forklaringene for testsettet laget via abonnementet i stedet for API-et ([#89](https://github.com/IBE160-2026/G63-zumbo/pull/89)).

**Mangler**
- [`docs/ki-logg.md`](ki-logg.md) har bare to oppføringer, fra 6. og 14. oktober. Sjekklisten ber om prompt, kort svar, hva jeg gjorde og commit for hele veien. Det meste av KI-arbeidet står bare i `.logs/`.
- Sjekklistepunktet «Noter når KI-en tar feil, og hvordan jeg rettet det» er ikke samlet noe sted. Eksemplene ligger spredt i `.logs/` og i triagen i specene.

**Irene må selv**
- Bestemme om KI-loggen skal fylles ut med de viktigste øktene, eller om den skal lenke til `.logs/` og forklare hvordan den brukes. Det teller mest av alle kriteriene.
- Skrive noen eksempler på når KI-en tok feil og hvordan du rettet det. Kandidater: `setup-uv@v10`, som ikke fantes ([#75](https://github.com/IBE160-2026/G63-zumbo/pull/75)), «tester» som prøver i stedet for personer ([#85](https://github.com/IBE160-2026/G63-zumbo/pull/85)), og to tester som ikke kunne feile ([#92](https://github.com/IBE160-2026/G63-zumbo/pull/92)).

## 2. Funksjonalitet og omfang (20 %)

**Gjort**
- Kjerneflyten virker for alle tre virus: velg virus på forsiden, så hent, graf, tabell, begrepsforklaringer, varsel og KI-forklaring (epic 2, 3, 4 og 6, PR [#47](https://github.com/IBE160-2026/G63-zumbo/pull/47)–[#73](https://github.com/IBE160-2026/G63-zumbo/pull/73)).
- Varselet om tynt datagrunnlag følger faste regler R1–R5 i [`kontrollregler.py`](../backend/src/backend/kontrollregler.py) ([#53](https://github.com/IBE160-2026/G63-zumbo/pull/53), [#58](https://github.com/IBE160-2026/G63-zumbo/pull/58)).
- Graf, tabell og varsel virker uten KI-nøkkel. Det er sjekket fra en ny klone i [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77).
- Hver virusside har «Les mer hos FHI» med faste lenker (FR-28, [#84](https://github.com/IBE160-2026/G63-zumbo/pull/84)).
- Feil input gir norske meldinger (FR-5, [#48](https://github.com/IBE160-2026/G63-zumbo/pull/48), [#78](https://github.com/IBE160-2026/G63-zumbo/pull/78)). Når FHI er nede, vises de sist lagrede tallene med dato ([#52](https://github.com/IBE160-2026/G63-zumbo/pull/52), [#54](https://github.com/IBE160-2026/G63-zumbo/pull/54), [#56](https://github.com/IBE160-2026/G63-zumbo/pull/56)).
- Ekstra: «Hent nyeste tall nå» ([#69](https://github.com/IBE160-2026/G63-zumbo/pull/69)) og forsiden med viruskort ([#73](https://github.com/IBE160-2026/G63-zumbo/pull/73)).

**Mangler**
- Sjekklisten sier «3–5 maler». Appen har én mal (andel positive uke for uke) for tre virus. Mal 2 (to sesonger) er et strekkmål (#38, #39), og mal 3 og 4 er tatt ut i PRD §9.
- Fritekst er ikke bygget. Det er et strekkmål og står under Vision i briefen, så det er i tråd med planen.

**Irene må selv**
- Bestemme om mal 2 skal bygges (fristen for appen er 6.12), eller om valget av én mal for tre virus skal begrunnes i PRD §11 og i README-en. Sensor sammenligner med «3–5 maler».

## 3. Kvalitetssikring og testing (15 %)

**Gjort**
- 1010 tester på main som kjører uten nett og uten nøkkel (`pytest-socket`, [#43](https://github.com/IBE160-2026/G63-zumbo/pull/43)). [`docs/testoversikt.md`](testoversikt.md) beskriver hver test og merker de som ikke kan feile på grunn av appen ([#82](https://github.com/IBE160-2026/G63-zumbo/pull/82)).
- Testsettet med 10 utvalg mot Irenes fasit: tall uke for uke, kildehenvisning og varsel (SM-1–SM-3, story 7.1–7.3, [#86](https://github.com/IBE160-2026/G63-zumbo/pull/86), [#87](https://github.com/IBE160-2026/G63-zumbo/pull/87)). Fasiten er hentet for hånd fra statistikkbanken, og regnearkene ligger i `fasit-inn/`.
- Lagrede svar fra FHI og KI ligger i [`backend/tests/fixtures/`](../backend/tests/fixtures/).
- GitHub Actions kjører pytest og ruff på hver PR ([#75](https://github.com/IBE160-2026/G63-zumbo/pull/75)).
- Kodegjennomgang med `bmad-code-review` for hver story, med triage i specen.

**Mangler**
- KI-forklaringene for testsettet er laget i [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89) (story 7.4), men ikke merget og ikke gått gjennom mot FR-21 (story 7.5, SM-4).
- To tester kunne ikke feile på grunn av appen. Det er rettet i [#92](https://github.com/IBE160-2026/G63-zumbo/pull/92), som ikke er merget.
- Brukertesten (SM-5, SM-6) er 3.12. Manuset og fasiten er klare ([#76](https://github.com/IBE160-2026/G63-zumbo/pull/76)).

**Irene må selv**
- Gå gjennom KI-forklaringene mot FR-21 (story 7.5, #36).
- Kjøre brukertesten og skrive resultatet inn (story 5.1, #28).

## 4. Design og brukeropplevelse (10 %)

**Gjort**
- Skisse av hovedskjermen i PRD §6.0.
- Faste farger, skrift og avstander i [`style.css`](../backend/src/backend/static/style.css), med egne tester i `test_stil.py`. Designjusteringer i [#62](https://github.com/IBE160-2026/G63-zumbo/pull/62) og [#63](https://github.com/IBE160-2026/G63-zumbo/pull/63).
- Tilgjengelighet og mobil i story 3.7 ([#61](https://github.com/IBE160-2026/G63-zumbo/pull/61)): kontrast, tastaturnavigasjon, alternativtekst på grafen (NFR-6) og usikre uker merket med tekst, ikke bare farge.
- Forståelige feilmeldinger og tomtilstander, for eksempel «Tallene kan ikke vises akkurat nå» og «FHI har ikke publisert tall for sesongen … ennå».
- Forsiden ble laget etter tilbakemelding fra en testperson ([#73](https://github.com/IBE160-2026/G63-zumbo/pull/73)), og Irene sjekket den med Tab og i et smalt vindu.
- Skjermbilder av utviklingen ([#88](https://github.com/IBE160-2026/G63-zumbo/pull/88)) og av appen i dag i 375, 768 og 1280 px, med tastaturfokus og 200 % tekst ([#91](https://github.com/IBE160-2026/G63-zumbo/pull/91)).

**Mangler**
- Brukertesten med fem personer (SM-5, SM-6) er 3.12, og story 5.2 om å skrive om ord kommer etterpå.
- Funn på mobil i #91: med 200 % tekst deles ord midt i og forsiden ruller vannrett, og tabellen viser ikke at det finnes en kolonne til høyre.

**Irene må selv**
- Kjøre brukertesten og skrive resultatet inn i #28.
- Bestemme hva som skal gjøres med funnene fra brukertesten og fra #91.

## 5. Kodekvalitet og arkitektur (10 %)

**Gjort**
- Arkitekturdokumentet begrunner mellomlagring i JSON-filer i stedet for database (AD-4), og SQLAlchemy er fjernet ([#41](https://github.com/IBE160-2026/G63-zumbo/pull/41)).
- Rene funksjoner skilt fra nett og filer (AD-1). Bare `fhi.py` kaller FHI, og det er testet.
- ruff for lint og formatering, også i CI.
- Død kode er ryddet underveis i triagen, for eksempel veien for virus som ikke var klare (story 6.2).

**Mangler**
- Mappestrukturen i arkitektur §6 er utdatert. [#83](https://github.com/IBE160-2026/G63-zumbo/pull/83) retter den, men må oppdateres med `fasit-inn/`, `fixtures/testsett/` og de nye skriptene før merge.
- AD-3 og #79 er i konflikt: med #79 feiler tre tester i testsettet. Valget er forklart i `docs/pr-oversikt.md` ([#90](https://github.com/IBE160-2026/G63-zumbo/pull/90)).
- `Mal.tittel` brukes ikke lenger i koden hvis [#78](https://github.com/IBE160-2026/G63-zumbo/pull/78) merges.

**Irene må selv**
- Bestemme om AD-3 beholdes (lukk #79) eller endres.

## 6. README og kjørbarhet (10 %)

**Gjort**
- [README](../README.md) med installering med uv, testkommandoer, oppstart, `.env.example` og hva som virker uten nøkkel ([#46](https://github.com/IBE160-2026/G63-zumbo/pull/46) og senere stories).
- Fulgt fra en ny klone 25.11.2026: alt virket. Rettelsene ligger i [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77), oppdatert 2.12 med at tester er personer per uke, «Les mer hos FHI», testsettet, skriptene og `--host 0.0.0.0` for telefon.
- Appen krever ingen betalt konto. KI-nøkkelen er valgfri.

**Mangler**
- [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77) er ikke merget, og README-en er ikke testet fra en ny klone etter endringene siden 25.11 (story 7.6).
- Ingen skjermbilde i README-en (sjekklisten sier «gjerne»). Bilder finnes i `docs/skjermbilder/`.
- Den automatiske testen som sjekker at kommandoene i README-en finnes (siste kriterium i #37).
- Windows-kommandoene i README-en er ikke prøvd.

**Irene må selv**
- Merge [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77), og følge README-en fra en ny klone rett før 6.12. Notere det i #37 med dato.
- Bestemme om et skjermbilde skal inn i README-en.

## 7. Ryddighet i repoet (5 %)

**Gjort**
- `.gitignore` holder ute `.venv`, `.env`, `.cache/` og andre cache-filer, og det er testet i `test_gitignore.py`.
- Ingen `.env` er noen gang lagt til i git-historikken, og ingen tekst som ligner en Anthropic-nøkkel (`sk-ant-…`) finnes i historikken (sjekket 26.11.2026).
- Duplikatbriefen i rotmappen er fjernet. Testdata ligger i `backend/tests/fixtures/`.
- Rotmappen har bare `README.md`, `CLAUDE.md`, `.env.example`, `.gitignore` og mappene `backend/`, `docs/`, `fasit-inn/`, `_bmad/`, `_bmad-output/`, `.github/`, `.claude/` og `.logs/`. `.worktrees/` er ignorert av git.

**Mangler**
- Ingenting kjent.

**Irene må selv**
- Bestemme om `.claude/` og `.logs/` skal ligge i repoet ved innlevering, og i så fall nevne dem i README-en (det gjør #77).
- Sjekke på nytt rett før fristen at alt er committet og pushet.

## Det Irene må gjøre, samlet

1. Kjøre brukertesten 3.12 (#28) og skrive om ord etterpå (#29).
2. Fylle ut eller lenke opp KI-loggen, med eksempler på når KI-en tok feil (kriterium 1, 30 %).
3. Gå gjennom KI-forklaringene mot FR-21 (story 7.5, #36).
4. Gå gjennom og merge de åpne PR-ene, og bestemme AD-3 / #79 (se `docs/pr-oversikt.md`).
5. Bestemme om mal 2 skal bygges, eller begrunne én mal i PRD §11.
6. Følge README-en fra en ny klone før 6.12 (story 7.6).
7. Krysse av i sjekklisten før innleveringen 15.12.
