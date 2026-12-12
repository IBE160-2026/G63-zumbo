# Innleveringssjekk

*Oppdatert 10. desember 2026 kl. 13, fem dager før innleveringen. Første versjon er fra 2. desember. Skrevet av Claude Code. Irene krysser av i [sjekklisten](sjekkliste.md) selv.*

Sjekken går gjennom [sjekklisten](sjekkliste.md), kravene i [PRD-en](../_bmad-output/planning-artifacts/prds/prd-fhi-helsedata-2026-11-06/prd.md) (FR, NFR og SM) og [sprint-status](../_bmad-output/implementation-artifacts/sprint-status.yaml), slik main var 10.12.2026 (`ffb3e6c`, etter #102).

Merkingen:
- ✅ **Ferdig:** står på main, og det er sjekket i filen eller PR-en det vises til.
- ❌ **Mangler:** ikke gjort.
- ❓ **Usikkert:** delvis gjort, venter på en PR som ikke er merget, eller kan ikke sjekkes uten Irene.

**Faste datoer:** innlevering 15.12.

## Det viktigste som gjenstår

1. **SM-4, ny runde:** de fem endringene i promptene fra Irenes vurdering, og nye forklaringer for mal 1, 2 og 3. Venter på `sm4-vurdering.md`.
2. **README (story 7.6, [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77)):** fulgt fra en ny klone 10.12 og rettet, men ikke merget. README-en har ikke noe skjermbilde.
3. **Fasiten for mal 3:** Irenes regneark skal i en egen PR.
4. **Åpne PR-er:**
   - #77 README
   - #103 kommentarmerkingen
   - #104 sprint-status for mal 3
   - PR-en for denne sjekken
5. **Sprint-status:**
   - 7-4 står som `review` selv om #89 er merget.
   - 7-5 og 7-6 står som `backlog`.
   - 5-2 står som `in-progress`. *Endret 12. desember 2026: Irenes beslutning.* Del 1 er det som ble gjort i story 5.2. Del 2 avsluttes ikke nå.

## Sprint-status (main)

| Epic | Status i fila | Merknad |
|---|---|---|
| 1 Oppsett | ✅ done | |
| 2 Henting og regler | ✅ done | |
| 3 Siden | ✅ done | |
| 4 KI-forklaring | ✅ done | |
| 5 Brukertesting | ❓ in-progress | 5.1 done, med fire testpersoner, ikke fem. 5.2 in-progress, del 1 er merget i #94. Del 1 er det som ble gjort, og del 2 avsluttes ikke nå (Irenes beslutning 12.12.2026). 5.3 done (#96). |
| 6 RSV og SARS-CoV-2 | ✅ done | |
| 7 Testsett og README | ❓ in-progress | 7.1–7.3 done. 7.4 står som `review`, men #89 er merget. 7.5 (Irenes vurdering, SM-4) og 7.6 (README, #77) står som `backlog`. |
| 8 Mal 2, mal 3 og valgfritt | ❓ in-progress | 8.1 og 8.2 done (#97). 8.4 og 8.5 står som `review` på main og settes til `done` i [#104](https://github.com/IBE160-2026/G63-zumbo/pull/104). 8.3 (Vercel) er valgfritt og backlog. |

## Sjekklisten

### Hele veien

| Punkt | Status | Henvisning |
|---|---|---|
| Commit ofte | ✅ | 474 commits på main |
| KI-loggen | ✅ | [`ki-logg.md`](ki-logg.md) har Session 1–10 (#95) |
| Noter når KI-en tar feil | ❓ | Spredt i `.logs/`, KI-loggen og PR-ene. Ikke samlet |
| Issue per story, branch og PR | ✅ | PR per story og oppgave, #77–#104 |
| Beslutninger med begrunnelse | ✅ | PRD §11, AD-1–AD-11, «Irenes beslutning» med dato, Irenes kommentarer i PR-ene |
| Ingen nøkler eller `.env` i repoet | ✅ | Sjekket 10.12 i hele historikken, alle brancher: bare `.env.example` er committet. Treffene for `ANTHROPIC_API_KEY=` er eksempler og testverdier (`din-nøkkel-her`, `skal-ikke-lastes`, `fra-env-fil`). «sk-ant-» står bare som tekst, uten nøkkel. |

### 1. Product brief

| Punkt | Status | Henvisning |
|---|---|---|
| Malbasert v1, fritekst i Vision, én hovedbruker, KI-ens rolle, regel for tynt datagrunnlag | ✅ | [`product-brief.md`](product-brief.md) |
| Suksesskriterier med testsett, produktkriterium i stedet for eksamen | ❓ | Ikke sjekket linje for linje. Irene sjekker mot [tilbakemeldingen](tilbakemelding-product-brief.md) |
| Duplikatbriefen slettet | ✅ | Rotmappen har ingen brief |

### 2. Planlegging med BMAD

| Punkt | Status | Henvisning |
|---|---|---|
| BMAD satt opp, PRD, epics og stories | ✅ | `_bmad/`, `_bmad-output/planning-artifacts/`, story 8.4 og 8.5 for mal 3 |
| Skisse av hovedskjermen | ✅ | PRD §6.0 |
| Arkitektur som begrunner mellomlagring | ✅ | AD-4 i [arkitekturen](../_bmad-output/planning-artifacts/architecture/architecture.md) |
| Dokumentene oppdateres når planen endres | ❓ | PRD og epics er oppdatert for mal 2 og mal 3. Mappetreet i arkitekturen (#83) mangler sidene, malene og skriptene for mal 2 og mal 3 (`/sammenlign`, `/aldersgrupper`, `sammenlign.html`, `aldersgrupper.html`, `_deler.html`) |

### 3. Bygge appen

| Punkt | Status | Henvisning |
|---|---|---|
| 3–5 maler | ✅ | Mal 1 (uke for uke), mal 2 (mot i fjor, #97) og mal 3 (aldersgrupper, #102) |
| Varsel når det er for lite data | ✅ | `kontrollregler.py`, R1–R6. I mal 2 per sesong, i mal 3 per aldersgruppe |
| Graf og tall uten KI-nøkkel | ✅ | NFR-1, `test_web_*.py`, `test_mal2.py`, `test_mal3.py` |
| Feilhåndtering ved feil input og når FHI ikke svarer | ✅ | FR-5, FR-8, og meldingen for ukjent mal viser alle tre malene (#78) |
| Fritekst (strekkmål) | ❌ | Ikke bygget, i Vision |

### 4. Testing

| Punkt | Status | Henvisning |
|---|---|---|
| Lagrede svar i `tests/fixtures/` | ✅ | `backend/tests/fixtures/`, også `mal2-*` og `mal3-*` fra FHIs oppdatering 3.12.2026 |
| Tester for henting og graf mot kjente tall, og for regelen om lite data | ✅ | `test_testsett.py`, `test_kontrollregler.py`, `test_mal2.py`, `test_mal3.py` |
| Sjekkliste for KI-forklaringene | ✅ | FR-21 i PRD-en, og egne regler for mal 2 (FR-23) og mal 3 (FR-33) |
| Testsettet med 10 spørsmål kjørt og dokumentert | ✅ | `backend/tests/fixtures/testsett/README.md`, fasit for mal 2 (#98) |
| Alle tester uten nett og nøkkel | ✅ | `pytest-socket`, GitHub Actions. 1256 tester, CI grønn på `ffb3e6c` |

### 5. Design

| Punkt | Status | Henvisning |
|---|---|---|
| Konsistente farger, skrift og avstander | ✅ | `style.css`, `test_stil.py` |
| Grafer som kan leses uten farger, kontrast, tastatur og alternativtekst | ✅ | NFR-4–NFR-7. Mal 2 har hel og stiplet linje, og mal 3 har åpen søyle for en usikker gruppe |
| Forståelige feilmeldinger og tomtilstander | ✅ | Malene for alle tre malene |
| Mobil og PC | ✅ | Skjermbilder i 375 px og med 200 % tekst: [`2026-12-08`](skjermbilder/2026-12-08/index.md), [`2026-12-08-mal3`](skjermbilder/2026-12-08-mal3/index.md) og forsiden [`2026-12-10-forside`](skjermbilder/2026-12-10-forside/index.md). Ingen vannrett rulling. Irene godtar i denne versjonen «Alle aldersgruppe» i valget og tabellen som må rulles med 200 % tekst (#101), og andelene uten «%» over søylene i mal 3 med 200 % tekst (#102). |

### 6. Kode

| Punkt | Status | Henvisning |
|---|---|---|
| Mappestrukturen stemmer med arkitekturen | ❓ | #83 er merget, men mal 2 og mal 3 mangler i mappetreet (se over) |
| Ingen død kode | ❓ | `Mal.tittel` brukes ikke lenger i appen etter #78, bare i testene. Ikke gått gjennom ellers |
| ruff | ✅ | `pyproject.toml`, CI |

### 7. README

| Punkt | Status | Henvisning |
|---|---|---|
| Hva appen gjør, hvem den er for, mappeoversikt, lenker til BMAD og KI-loggen | ❓ | I [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77), med alle tre malene. Ikke merget |
| Skjermbilde | ❌ | Ikke i README-en. Bilder finnes i `docs/skjermbilder/` |
| Forutsetninger, oppstart, `.env.example`, tester | ✅ | README på main, og mer i #77 |
| Fulgt fra en ny klone | ❓ | Gjort 10.12 på #77: tester, ruff, oppstart, alle tre malene, telefonlenken og den falske Claude. Funnene er rettet i #77. Ikke merget |

### 8. Før innlevering

| Punkt | Status | Henvisning |
|---|---|---|
| `.gitignore`, ingen nøkler i historikken | ✅ | Se over |
| Ingen løse filer i rotmappen | ✅ | Rotmappen i git har bare det som hører hjemme der. Irenes arbeidsfiler (`pr-kommentarer-2026-12-08.md`, regnearket for mal 2) ligger lokalt og er ikke committet |
| Planen stemmer med appen, avvik forklart | ❓ | Mappetreet i arkitekturen (se over). AD-3 er beholdt, og #79 er lukket |
| Alle tester består | ✅ | CI på main |
| Alt committet og pushet | ❓ | Sjekkes rett før 15.12. Per 10.12 har ingen branch commits som ikke er pushet |

## PRD: funksjonelle krav (FR)

| Krav | Status | Henvisning |
|---|---|---|
| FR-1 Malliste og faner | ✅ | Tre faner: «Uke for uke», «Mot i fjor» og «Aldersgrupper» |
| FR-2–FR-5 Virus, sesong, aldersgruppe, gyldige utvalg | ✅ | `domene.py`, `sesong.py` |
| FR-6 Riktige tall mot fasiten | ✅ | `test_testsett.py`, og fasit for mal 2 (#98) og mal 3 (Irene, 10.12) |
| FR-7, FR-8 Mellomlager og FHI nede | ✅ | `mellomlager.py`, `tjeneste.py` |
| FR-9–FR-11 Graf, usikre uker, tabell | ✅ | `app.js`, maler for alle tre malene |
| FR-12 Kildehenvisning | ✅ | `formatering.kildetekst` |
| FR-13 Åtte begrepsforklaringer | ✅ | `begreper.py`, med «Prosentpoeng» (#96) |
| FR-14–FR-18, FR-29 R1–R6 | ✅ | `kontrollregler.py` |
| FR-19 Varsel over grafen | ✅ | Løsning B fra brukertesten (#94) |
| FR-20–FR-22 KI-forklaring | ✅ | `ki.py`, tre promptfiler |
| FR-23, FR-24 Mal 2 | ✅ | #97 |
| FR-25 Hent nyeste tall nå | ✅ | Alle tre malene |
| FR-26 «Hvorfor ikke bare spørre en chatbot?» | ✅ | `forside.html`. Overlappen med lenkene er rettet i #102 |
| FR-27 Forside med viruskort | ✅ | Med lenkene til mal 2 og mal 3 |
| FR-28 Les mer hos FHI | ✅ | |
| FR-30–FR-32 Nøkkeltall, telefon, «Du ser nå» | ✅ | #96 |
| FR-33, FR-34 Mal 3 | ✅ | #102 |

## PRD: ikke-funksjonelle krav (NFR)

| Krav | Status | Henvisning |
|---|---|---|
| NFR-1 Virker uten KI-nøkkel | ✅ | Testene, og den nye klonen 10.12 |
| NFR-2 Under 5 sekunder med mellomlagrede tall | ❓ | Ikke målt i nettleser |
| NFR-3 Enkel norsk | ❓ | Brukertesten med fire personer. Av 5.2 ble bare del 1 gjort (Irenes beslutning 12.12.2026) |
| NFR-4 Kontrast | ✅ | `test_stil.py` |
| NFR-5 Tastatur og fokus | ✅ | `test_stil.py`. Radene i tabellen viser punktet eller søylen i grafen |
| NFR-6 Alternativtekst og tabell | ✅ | Alle tre malene |
| NFR-7 Ikke bare farge | ✅ | Åpne sirkler, stiplet linje, åpen søyle, trekant for toppuka |
| NFR-8 Bare åpne, aggregerte data | ✅ | FHIs åpne API |
| NFR-9 Nøkkel i `.env`, `.env.example` | ✅ | Se over |
| NFR-10 Tester uten nett og nøkkel | ✅ | `pytest-socket` |
| NFR-11 Mobil fra 360 px uten vannrett rulling | ✅ | Ingen vannrett rulling i 375 px, heller ikke med 200 % tekst (skjermbildene 8.12 og 10.12). Ikke testet på ekte telefon, i Safari eller med skjermleser |

## PRD: suksessmål (SM)

| Mål | Status | Henvisning |
|---|---|---|
| SM-1 Riktige tall, 10 av 10 | ✅ | `test_testsett.py` |
| SM-2 Kildehenvisning, 100 % | ✅ | `test_testsett.py` |
| SM-3 Riktig varsel | ✅ | `test_testsett.py`, `test_mal2.py`, `test_mal3.py` |
| SM-4 KI-forklaringene består FR-21 | ❓ | Mal 1: Irene vurderte de 10 forklaringene, og 9 av 10 besto (#89). Mal 2 (3 forklaringer) og mal 3 (2) er laget. Ny runde med endrede prompter venter på `sm4-vurdering.md` |
| SM-5 Forståelighet, minst 4 av 5 | ❓ | Brukertesten er gjort med fire personer. Resultatet mot målet er ikke skrevet inn her |
| SM-6 Under 1 minutt, minst 4 av 5 | ❓ | Som SM-5 |
| SM-C1, SM-C2 Motvekter | ❓ | Vurderes sammen med SM-4–SM-6 |
