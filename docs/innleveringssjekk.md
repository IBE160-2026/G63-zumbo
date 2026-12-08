# Innleveringssjekk

*2. desember 2026, dagen før brukertesten. Skrevet av Claude Code. Irene krysser av i [sjekklisten](sjekkliste.md) selv.*

Sjekken går gjennom [sjekklisten](sjekkliste.md), kravene i [PRD-en](../_bmad-output/planning-artifacts/prds/prd-fhi-helsedata-2026-11-06/prd.md) (FR, NFR og SM) og [sprint-status](../_bmad-output/implementation-artifacts/sprint-status.yaml), slik main var 2.12.2026. Den gamle statusrapporten mot sensorveiledningen ligger i [#80](https://github.com/IBE160-2026/G63-zumbo/pull/80).

Merkingen:
- ✅ **Ferdig:** står på main, og det er sjekket i filen eller PR-en det vises til.
- ❌ **Mangler:** ikke gjort.
- ❓ **Usikkert:** delvis gjort, venter på en PR som ikke er merget, eller kan ikke sjekkes uten Irene.

**Faste datoer:** brukertest 3.12, appen ferdig 6.12, innlevering 15.12.

## Det viktigste som gjenstår

1. Brukertesten (story 5.1) og omskriving av ord etterpå (5.2): SM-5, SM-6.
2. Gjennomgang av KI-forklaringene mot FR-21 (story 7.5, SM-4). Forklaringene ligger i [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89).
3. KI-loggen ([`docs/ki-logg.md`](ki-logg.md)) har to oppføringer. Kriterium 1 teller 30 %.
4. README fulgt fra en ny klone etter alle endringer (story 7.6, [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77)).
5. Én mal mot «3–5 maler» i sjekklisten: enten bygge mal 2 eller begrunne valget.
6. Åpne PR-er: #77, #78, #79, #80, #81, #83, #89, #90, #91, #92. Se [`docs/pr-oversikt.md`](https://github.com/IBE160-2026/G63-zumbo/pull/90) for #77–#83.

## Sprint-status

| Epic | Status i fila | Merknad |
|---|---|---|
| 1 Oppsett | ✅ done | |
| 2 Henting og regler | ✅ done | |
| 3 Siden | ❓ `in-progress` | Alle stories er done. Settes til done i [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89). |
| 4 KI-forklaring | ✅ done | |
| 5 Brukertesting | ❌ backlog | Manus og fasit er klare ([`brukertest-manus.md`](brukertest-manus.md)). Test 3.12. |
| 6 RSV og SARS-CoV-2 | ✅ done | |
| 7 Testsett og README | ❓ in-progress | 7.1–7.3 done. 7.4 i [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89) (fila sier backlog på main). 7.5 og 7.6 gjenstår. |
| 8 Mal 2 og Vercel | ❌ backlog | Strekkmål og valgfritt. |

## Sjekklisten

### Hele veien

| Punkt | Status | Henvisning |
|---|---|---|
| Commit ofte | ✅ | 380 commits på main |
| KI-loggen | ❌ | [`ki-logg.md`](ki-logg.md) har to oppføringer (6. og 14. oktober). Øktene står i `.logs/irene-zumbo/` |
| Noter når KI-en tar feil | ❓ | Spredt i `.logs/`, specene og PR-ene, for eksempel [#85](https://github.com/IBE160-2026/G63-zumbo/pull/85) og [#92](https://github.com/IBE160-2026/G63-zumbo/pull/92). Ikke samlet |
| Issue per story, branch og PR | ✅ | Issue #1–#40, PR per story |
| Beslutninger med begrunnelse | ✅ | PRD §11, AD-1–AD-11, «Irenes beslutning» med dato |
| Ingen nøkler eller `.env` i repoet | ✅ | `.gitignore`, `test_gitignore.py`. Treffet for `sk-ant-` i historikken er bare teksten i [#80](https://github.com/IBE160-2026/G63-zumbo/pull/80) |

### 1. Product brief

| Punkt | Status | Henvisning |
|---|---|---|
| Malbasert v1, fritekst i Vision, én hovedbruker, KI-ens rolle, regel for tynt datagrunnlag | ✅ | [`product-brief.md`](product-brief.md) (linje 5, 27, 31, 123) |
| Suksesskriterier med testsett, produktkriterium i stedet for eksamen | ❓ | Ikke sjekket linje for linje. Irene sjekker mot [tilbakemeldingen](tilbakemelding-product-brief.md) |
| Duplikatbriefen slettet | ✅ | Rotmappen har ingen brief |

### 2. Planlegging med BMAD

| Punkt | Status | Henvisning |
|---|---|---|
| BMAD satt opp, PRD, epics og stories | ✅ | `_bmad/`, `_bmad-output/planning-artifacts/` |
| Skisse av hovedskjermen | ✅ | PRD §6.0 |
| Arkitektur som begrunner mellomlagring | ✅ | AD-4 i [arkitekturen](../_bmad-output/planning-artifacts/architecture/architecture.md) |
| Dokumentene oppdateres når planen endres | ❓ | Ja for PRD og epics. Mappestrukturen i arkitekturen (§6) er utdatert ([#83](https://github.com/IBE160-2026/G63-zumbo/pull/83)) |

### 3. Bygge appen

| Punkt | Status | Henvisning |
|---|---|---|
| 3–5 maler | ❌ | Én mal for tre virus. Mal 2 er strekkmål (epic 8). Avviket bør begrunnes i PRD §11 og README-en |
| Varsel når det er for lite data | ✅ | `kontrollregler.py`, R1–R5 |
| Graf og tall uten KI-nøkkel | ✅ | NFR-1, `test_web_*.py` |
| Feilhåndtering ved feil input og når FHI ikke svarer | ✅ | FR-5, FR-8 |
| Fritekst (strekkmål) | ❌ | Ikke bygget, i Vision |

### 4. Testing

| Punkt | Status | Henvisning |
|---|---|---|
| Lagrede svar i `tests/fixtures/` | ✅ | `backend/tests/fixtures/` |
| Tester for henting og graf mot kjente tall, og for regelen om lite data | ✅ | `test_fhi_*.py`, `test_testsett.py`, `test_kontrollregler.py` |
| Sjekkliste for KI-forklaringene | ✅ | FR-21 i PRD-en |
| Testsettet med 10 spørsmål kjørt og dokumentert | ✅ | [#87](https://github.com/IBE160-2026/G63-zumbo/pull/87), `backend/tests/fixtures/testsett/README.md` |
| Alle tester uten nett og nøkkel | ✅ | `pytest-socket`, GitHub Actions. 1010 tester på main |

### 5. Design

| Punkt | Status | Henvisning |
|---|---|---|
| Konsistente farger, skrift og avstander | ✅ | `style.css`, `test_stil.py` |
| Grafer som kan leses uten farger, kontrast, tastatur og alternativtekst | ✅ | NFR-4–NFR-7, story 3.7 |
| Forståelige feilmeldinger og tomtilstander | ✅ | `resultat.html`, `forside.html` |
| Mobil og PC | ❓ | Virker i 375, 768 og 1280 px, men med funn ved 200 % tekst og i tabellen ([#91](https://github.com/IBE160-2026/G63-zumbo/pull/91), [`brukertest-forslag.md`](brukertest-forslag.md)) |

### 6. Kode

| Punkt | Status | Henvisning |
|---|---|---|
| Mappestrukturen stemmer med arkitekturen | ❌ | §6 er utdatert. [#83](https://github.com/IBE160-2026/G63-zumbo/pull/83) må oppdateres før merge |
| Ingen død kode | ❓ | `Mal.tittel` blir ubrukt hvis [#78](https://github.com/IBE160-2026/G63-zumbo/pull/78) merges. Ikke gått gjennom på nytt |
| ruff | ✅ | `pyproject.toml`, CI |

### 7. README

| Punkt | Status | Henvisning |
|---|---|---|
| Hva appen gjør, hvem den er for, mappeoversikt, lenker til BMAD og KI-loggen | ❓ | I [#77](https://github.com/IBE160-2026/G63-zumbo/pull/77), ikke merget |
| Skjermbilde | ❌ | Ikke i README-en. Bilder finnes i `docs/skjermbilder/` |
| Forutsetninger, oppstart, `.env.example`, tester | ✅ | README på main |
| Fulgt fra en ny klone | ❓ | Gjort 25.11 ([#77](https://github.com/IBE160-2026/G63-zumbo/pull/77)), men mye er endret siden. Story 7.6 |

### 8. Før innlevering

| Punkt | Status | Henvisning |
|---|---|---|
| `.gitignore`, ingen nøkler i historikken | ✅ | Se over |
| Ingen løse filer i rotmappen | ✅ | Rotmappen i git har bare det som hører hjemme der |
| Planen stemmer med appen, avvik forklart | ❓ | Arkitektur §6, AD-3 / #79 og én mal mangler |
| Alle tester består | ✅ | CI på main |
| Alt committet og pushet | ❓ | Sjekkes rett før 15.12 |

## PRD: funksjonelle krav (FR)

| Krav | Status | Henvisning |
|---|---|---|
| FR-1 Malliste | ✅ | Én mal. Mal 2 vises først med epic 8 |
| FR-2–FR-5 Virus, sesong, aldersgruppe, gyldige utvalg | ✅ | `domene.py`, `sesong.py`, epic 2, 3 og 6 |
| FR-6 Riktige tall mot fasiten | ✅ | `test_testsett.py` ([#87](https://github.com/IBE160-2026/G63-zumbo/pull/87)) |
| FR-7, FR-8 Mellomlager og FHI nede | ✅ | `mellomlager.py`, `tjeneste.py` |
| FR-9–FR-11 Graf, usikre uker, tabell | ✅ | `resultat.html`, `app.js`. Brukertesten kan gi endringer (funn 3 i [`brukertest-forslag.md`](brukertest-forslag.md)) |
| FR-12 Kildehenvisning | ✅ | `formatering.kildetekst`, testsettet |
| FR-13 Sju begrepsforklaringer | ✅ | `begreper.py` |
| FR-14–FR-18 R1–R5 | ✅ | `kontrollregler.py`, testsettet |
| FR-19 Varsel over grafen | ✅ | `resultat.html`. Brukertesten kan gi endringer (funn 2) |
| FR-20–FR-22 KI-forklaring | ✅ | `ki.py`, `prompts/forklaring.md`, epic 4 |
| FR-23, FR-24 Mal 2 (strekkmål) | ❌ | Epic 8, ikke startet |
| FR-25 Hent nyeste tall nå | ✅ | Story 4.6 |
| FR-26 «Hvorfor ikke bare spørre en chatbot?» | ✅ | `forside.html` |
| FR-27 Forside med viruskort | ✅ | Story 3.8 |
| FR-28 Les mer hos FHI | ✅ | Story 3.9 ([#84](https://github.com/IBE160-2026/G63-zumbo/pull/84)) |

## PRD: ikke-funksjonelle krav (NFR)

| Krav | Status | Henvisning |
|---|---|---|
| NFR-1 Virker uten KI-nøkkel | ✅ | `test_web_forklaring.py`, README |
| NFR-2 Under 5 sekunder med mellomlagrede tall | ❓ | Én testfil viser til NFR-2. Ikke målt i nettleser |
| NFR-3 Enkel norsk | ❓ | Brukertesten (SM-5) og story 5.2 avgjør |
| NFR-4 Kontrast | ✅ | `test_stil.py` |
| NFR-5 Tastatur og fokus | ✅ | `test_stil.py`, skjermbilde med fokus i [#91](https://github.com/IBE160-2026/G63-zumbo/pull/91) |
| NFR-6 Alternativtekst og tabell | ✅ | `alternativtekst` i `resultat.html` |
| NFR-7 Ikke bare farge | ✅ | Åpne og fylte sirkler, tegn i tabellen |
| NFR-8 Bare åpne, aggregerte data | ✅ | FHIs åpne API, ingen innlogging |
| NFR-9 Nøkkel i `.env`, `.env.example` | ✅ | `test_gitignore.py`, `test_config.py` |
| NFR-10 Tester uten nett og nøkkel | ✅ | `pytest-socket` |
| NFR-11 Mobil fra 360 px uten vannrett rulling | ❓ | Ingen rulling i 375 px. Med 200 % tekst ruller forsiden ([#91](https://github.com/IBE160-2026/G63-zumbo/pull/91)) |

## PRD: suksessmål (SM)

| Mål | Status | Henvisning |
|---|---|---|
| SM-1 Riktige tall, 10 av 10 | ✅ | `test_testsett.py` |
| SM-2 Kildehenvisning, 100 % | ✅ | `test_testsett.py` |
| SM-3 Riktig varsel | ✅ | `test_testsett.py` (R5 for 1, 4, 8, R1 for 7) |
| SM-4 KI-forklaringene består FR-21 | ❌ | Forklaringene er laget i [#89](https://github.com/IBE160-2026/G63-zumbo/pull/89), men ikke gått gjennom (story 7.5) |
| SM-5 Forståelighet, minst 4 av 5 | ❌ | Brukertesten 3.12 |
| SM-6 Under 1 minutt, minst 4 av 5 | ❌ | Brukertesten 3.12 |
| SM-C1, SM-C2 Motvekter | ❓ | Vurderes sammen med SM-4–SM-6 |
