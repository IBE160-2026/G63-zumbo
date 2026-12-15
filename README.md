# G63 — Biobytes

Prosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng). Gjennomføres solo etter godkjenning fra faglærer.

## Prosjekt: FHI Helsedata-utforsker

KI-assistert applikasjon for å utforske FHIs åpne statistikk om smittsomme sykdommer og laboratoriefunn.

### Hva appen gjør

Appen viser hvor stor andel av testene for influensa, RSV og koronavirus (SARS-CoV-2) som var positive, uke for uke, for hele Norge. Den er laget for folk uten medisinsk bakgrunn, for eksempel studenter som skriver om beredskap.

- Forsiden har ett kort per virus med andelen positive i den siste uka med tall.
- Et klikk på et kort åpner siden for viruset. Der kan du velge sesong og aldersgruppe og se en graf, en tabell, korte forklaringer av ordene og en kildehenvisning.
- Siden har tre faner:
  - «Uke for uke» (mal 1) viser én sesong.
  - «Mot i fjor» (mal 2) viser sesongen som pågår mot forrige sesong i samme graf og tabell.
  - «Aldersgrupper» (mal 3) viser andelen positive for hver av de seks aldersgruppene, samlet for de 4 siste ukene med tall, som stående søyler med andelen over hver søyle.
- Under hvert kort på forsiden står lenkene «Sammenlign med forrige sesong» (mal 2) og «Se aldersgruppene» (mal 3), og under kortene står «Hvorfor ikke bare spørre en chatbot?».
- Over grafen står nøkkeltall: den høyeste andelen, siste uke med tall og endringen i prosentpoeng, med begge andelene i parentes, for eksempel «opp 3,7 prosentpoeng (14,8 % mot 11,1 %)». «Prosentpoeng» er forklart i «Hva betyr ordene?».
- På telefon er tabellen kortere, med knappen «Vis alle ukene», og siden har en lenke for å åpne den samme siden på telefonen.
- Hver virusside har en boks «Les mer hos FHI» med faste lenker til FHIs rapporter og Smittevernhåndboka. Appen henter ikke innhold fra sidene (FR-28).
- Appen sier fra med et varsel når tallene er for usikre til å trekke konklusjoner, og forklarer hvorfor. Reglene for varselet står i koden (`kontrollregler.py`), ikke i KI-en.
- En kort forklaring med enkle ord skrives av KI (Claude) hvis du har en KI-nøkkel. Uten nøkkel virker alt annet.

### Data og kilde

Tallene hentes fra Folkehelseinstituttets (FHI) åpne statistikk-API, fra Meldingssystem for smittsomme sykdommer (MSIS):

| Tabell | Virus |
| --- | --- |
| 724 «RESPIaggr Influensa antall og andel» | Influensa |
| 729 «RESPIaggr RSV antall og andel» | RSV |
| 731 «RESPIaggr SARS-CoV-2 antall og andel» | SARS-CoV-2 |

Tallene er ukentlige for hele landet fra uke 40 i 2024, fra vanlig klinisk praksis. De er aggregerte og har ingen opplysninger om enkeltpersoner. FHI publiserer nye tall hver torsdag. Appen viser kilden og når tallene ble hentet under hver graf.

### Begrensninger

- Bare tre virus, og bare tall fra uke 40 i 2024 og senere. Eldre tall finnes bare på bestilling fra FHI.
- Bare hele landet, ingen fylker.
- Tester er personer som ble testet den uka. En person telles bare én gang per uke, men kan telles igjen en annen uke. Derfor kan tester fra flere uker ikke legges sammen til et antall personer.
- Appen er ikke en offisiell kilde, gir ingen råd om smittevern og spår ikke hvordan smitten vil utvikle seg.
- Appen kjøres lokalt. Publisering på Vercel er valgfritt (story 8.3) og ikke gjort.
- Mal 2 sammenligner bare sesongen som pågår med sesongen før. Mal 3 viser bare de 4 siste ukene med tall i sesongen, ikke utviklingen uke for uke.
- KI-forklaringen krever en egen nøkkel fra Anthropic, som koster penger å bruke.

## Medlemmer

- Irene Zumbo

## Dokumentasjon

- [Product Brief (proposal)](docs/product-brief.md)
- [PRD (kravene)](_bmad-output/planning-artifacts/prds/prd-fhi-helsedata-2026-11-06/prd.md), med tekniske detaljer om FHI-API-et i [addendum.md](_bmad-output/planning-artifacts/prds/prd-fhi-helsedata-2026-11-06/addendum.md)
- [Arkitektur](_bmad-output/planning-artifacts/architecture/architecture.md)
- [Epics og stories](_bmad-output/planning-artifacts/epics.md). Story-numrene i denne README-en (for eksempel «story 4.3») viser hit.
- [Sjekkliste](docs/sjekkliste.md) og [KI-logg](docs/ki-logg.md)
- [Brukertest-manus](docs/brukertest-manus.md), [brukertest-resultat](docs/brukertest-resultat.md), [fasit](fasit-inn/skjema.md) og [SM-4](docs/sm4-ny-runde.md)

## Kom i gang

Krever git og [uv](https://docs.astral.sh/uv/). Du trenger ikke installere Python selv: uv henter riktig versjon (3.13). Alle `uv`-kommandoene kjøres fra `backend/`.

Har du ikke uv, installerer du det slik og åpner en ny terminal etterpå:

    # macOS og Linux
    curl -LsSf https://astral.sh/uv/install.sh | sh

    # Windows (PowerShell)
    powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

Sjekk at det virker med `uv --version`.

### Installere

    git clone https://github.com/IBE160-2026/G63-zumbo.git
    cd G63-zumbo/backend
    uv sync

`uv sync` installerer appen og utviklingsverktøyene (pytest, pytest-socket, respx, ruff, httpx2 og Playwright) med versjonene som er låst i `uv.lock`. Første gang kan det ta et minutt, fordi uv også laster ned Python. uv lagrer Python og nedlastede pakker i sin egen mappe utenfor repoet (`uv cache dir` viser hvor), mens appen installeres i `backend/.venv/`. Playwright brukes bare av skjermbildeskriptet, og nettleseren lastes ikke ned av `uv sync`.

Kloner du til en mappe med et annet navn (`git clone … <mappe>`), bytter du `G63-zumbo` med det navnet i `cd`-kommandoen.

### Kjøre testene og ruff

Fra `backend/`:

    uv run pytest
    uv run ruff check
    uv run ruff format --check

Du skal se at pytest bare melder `passed` og ingen `failed`, at `ruff check` skriver `All checks passed!`, og at `ruff format --check` skriver `files already formatted`. Alle tre kommandoene skal bestå før hver commit. GitHub Actions kjører de samme tre på hver PR og hver push til main (`.github/workflows/tester.yml`), og PR-en får en grønn hake når alle består. Testene kjører uten nett: `pytest-socket` stopper alle nettverkskall, så ingen test kan kalle FHI eller Claude ved et uhell. Testene trenger heller ingen KI-nøkkel og leser aldri `.env`. De bruker lagrede svar i `backend/tests/fixtures/`. Ekte svar fra FHI for tabell 724 (influensa), 729 (RSV) og 731 (SARS-CoV-2) ligger i `backend/tests/fixtures/fhi/`, og README-en der forklarer formatet og hvordan de ble hentet.

### Starte appen

Fra `backend/`:

    uv run uvicorn backend.web:app --reload

Vent til terminalen skriver `Application startup complete`, og åpne så http://127.0.0.1:8000 i nettleseren. Er port 8000 i bruk, stopper appen med `[Errno 48] Address already in use` (på Linux `[Errno 98]`). Legg da til `--port 8002` og åpne http://127.0.0.1:8002. Forsiden på `/` viser ett kort per virus med andelen positive i siste uke med tall. Trykk på et kort for å åpne resultatsiden på `/resultat`, der du kan endre sesong og aldersgruppe. Fanen «Mot i fjor» og lenken «Sammenlign med forrige sesong» åpner mal 2 på `/sammenlign`, der du kan endre aldersgruppe. Fanen «Aldersgrupper» og lenken «Se aldersgruppene» åpner mal 3 på `/aldersgrupper`, der du kan endre sesong. Gamle adresser med valg (`/?mal=…`) sendes videre til `/resultat`. Appen starter uten `.env`. `--reload` starter appen på nytt når koden endres. Stopp den med Ctrl+C. Første gang tar forsiden et sekund eller to, fordi tallene hentes fra FHI. Det krever nett.

### Åpne appen på telefonen

Lenken under «Åpne siden på telefonen» virker bare på telefonen når appen kan nås fra den. Start appen slik at den lytter på nettverket, fra `backend/`:

    uv run uvicorn backend.web:app --host 0.0.0.0 --port 8000

Finn maskinens adresse på det lokale nettverket (på Mac: `ipconfig getifaddr en0`), og åpne `http://<adressen>:8000` på PC-en. Lenken på resultatsiden peker da dit, og den kan sendes til en telefon på samme wifi. Med `--host 0.0.0.0` kan alle på samme nettverk åpne appen, så bruk det bare på et nettverk du stoler på. Åpner du appen på http://127.0.0.1:8000, sier siden at lenken bare virker på maskinen appen kjører på.

### KI-nøkkel er valgfri

`.env` er valgfri. Appen virker uten KI-nøkkel: alt unntatt KI-forklaringen virker. Vil du ha KI-forklaringen, trenger du en nøkkel fra [Anthropic Console](https://console.anthropic.com/). Kopier `.env.example` til `.env` i reporoten (mappen over `backend/`) og fyll inn `ANTHROPIC_API_KEY`. Fra reporoten:

    cp .env.example .env

På Windows heter kommandoen `copy .env.example .env`.

Åpne `.env` i en teksteditor og lim inn nøkkelen etter likhetstegnet, uten mellomrom og uten anførselstegn:

    ANTHROPIC_API_KEY=din-nøkkel-her

Start appen på nytt etterpå, fordi `.env` bare leses når appen starter. Verdiene i `.env` vinner over miljøvariabler med samme navn i skallet. En tom verdi regnes som ikke satt, også når skallet har en verdi.

`ANTHROPIC_MODEL` kan stå tom; da brukes standardmodellen `claude-haiku-5-5`. `.env` og mellomlageret i `.cache/` holdes utenfor git.

Forklaringen lages i `backend/src/backend/ki.py` med prompten i `backend/src/backend/prompts/forklaring.md` (story 4.3). Mal 2 har sin egen prompt i `backend/src/backend/prompts/forklaring-mal2.md`, med fire ekstra regler for sammenligningen (FR-23). Mal 3 har sin egen prompt i `backend/src/backend/prompts/forklaring-mal3.md`, med tre ekstra regler for aldersgruppene (FR-33). Uten nøkkel kalles ikke Claude. Feiler kallet, blir det ingen forklaring, men resten av siden virker som før.

Forklaringen står nederst på siden, under «Forklaring» (story 4.5). Siden viser graf, tabell og varsel med en gang, og `app.js` henter forklaringen fra `GET /forklaring` etterpå. Mens den lages, står det «Forklaringen lages …». Uten nøkkel står det at forklaringen krever en KI-nøkkel, og feiler noe, står det at forklaringen ikke kunne lages akkurat nå.

Vil du se de tre utfallene uten en ekte nøkkel, starter du appen med en falsk Claude. Fra `backend/`:

    uv run python scripts/vis_forklaring.py forklaring
    uv run python scripts/vis_forklaring.py uten-nokkel
    uv run python scripts/vis_forklaring.py feil

Åpne så http://127.0.0.1:8001 (port 8001, så den ikke kolliderer med den vanlige appen), og trykk på et viruskort. Porten er fast i skriptet. Er port 8001 i bruk, for eksempel av en app du har startet med `--port 8001`, stopper skriptet med `[Errno 48] Address already in use`, og siden du ser på 8001, er den andre appen. Stopp den først. Med `forklaring` er teksten den samme faste eksempelteksten på alle sider, også i mal 2 og mal 3, så tallene i den stemmer ikke med grafen. Tallene hentes fra FHI som vanlig, men Claude kalles aldri, og mellomlageret er en midlertidig mappe, så den falske forklaringen havner ikke i `.cache/ki/`. Stopp med Ctrl+C.

### Testsettet med fasit

`backend/tests/test_testsett.py` sammenligner appen med Irenes fasit for 10 utvalg (story 7.1–7.3): tallene uke for uke, kildehenvisningen og varselet. Fasiten er hentet for hånd fra statistikk.fhi.no og ligger i `backend/tests/fixtures/testsett/`, og regnearkene den er laget fra ligger i `fasit-inn/`. De lagrede API-svarene for de samme utvalgene ligger i `backend/tests/fixtures/fhi/testsett-*.json`. Testsettet kjører med de andre testene, uten nett. Lagrede KI-forklaringer for testsettet ligger i `backend/tests/fixtures/ki/` (story 7.4) for mal 2 i `backend/tests/fixtures/ki/mal2/` og for mal 3 i `backend/tests/fixtures/ki/mal3/` (SM-4). Fasiten for influensa i mal 2 ligger i `fasit-inn/influensa-alle-2026-12-03.xlsx`, og API-svarene i `backend/tests/fixtures/fhi/mal2-influensa-*.json`. API-svarene for de seks aldersgruppene i mal 3 ligger i `backend/tests/fixtures/fhi/mal3-*.json` (FHIs oppdatering 3.12.2026).

### Skript

Skriptene i `backend/scripts/` kjøres for hånd fra `backend/`, aldri av testene:

- `vis_forklaring.py`: appen med en falsk Claude (se over).
- `hent_testsett.py`: henter og lagrer FHIs API-svar for de 10 utvalgene i testsettet. Krever nett.
- `lag_ki_prompter.py`: lager promptene for de lagrede KI-forklaringene for de 10 utvalgene i testsettet (story 7.4) med appens egen kode. Svaret skrives for hånd.
- `lag_fasit.py`: skriver fasiten fra regnearkene i `fasit-inn/` (`uv run --script scripts/lag_fasit.py`).
- `hent_influensa_mal2.py`: henter og lagrer FHIs API-svar for influensa 2025/2026 og 2026/2027 til mal 2. Krever nett.
- `lag_ki_prompter_mal2.py`: lager promptene for de lagrede KI-forklaringene i mal 2 med appens egen kode. Svaret skrives for hånd.
- `hent_mal3.py`: henter og lagrer FHIs API-svar for de seks aldersgruppene for alle tre virus i 2026/2027 til mal 3. Krever nett.
- `lag_ki_prompter_mal3.py`: lager promptene for de lagrede KI-forklaringene i mal 3 med appens egen kode. Svaret skrives for hånd.
- `skjermbilder_utvikling.py`: skjermbilder av appen ved milepæler, i `docs/skjermbilder/utvikling/`. Krever Playwright og Chromium; se toppen av skriptet.
- `skjermbilder.py`: skjermbilder av appen slik den er nå, med lagrede data, i `docs/skjermbilder/<dato>/`. Krever også Playwright og Chromium; se toppen av skriptet.

### Mellomlager

Svar fra FHI lagres i `.cache/` i reporoten. Tall du har sett før, brukes uten nytt kall, også når FHI er nede (da merket «sist lagrede»), og tall som er 24 timer eller eldre, hentes på nytt (`tjeneste.py`, story 2.9). Knappen «Hent nyeste tall nå» under tabellen henter tallene fra FHI med en gang, uten å bruke de lagrede, og lagrer dem med nytt hentetidspunkt (`POST /hent-nyeste`, story 4.6). FHI publiserer nye tall hver torsdag. Svarer ikke FHI, vises de sist lagrede tallene. Er tallene de samme som før, brukes den lagrede KI-forklaringen. Vil du ha mellomlageret et annet sted, setter du `CACHE_DIR` i `.env` eller i miljøet. En relativ sti regnes fra reporoten. På Vercel (miljøvariabelen `VERCEL` finnes) brukes `/tmp/fhi-helsedata-cache` når `CACHE_DIR` ikke er satt. KI-forklaringer lagres i `ki/` i den samme mappen, og de samme tallene gir den samme forklaringen uten nytt kall til Claude (story 4.4). En ny prompt, et nytt ukeformat (`UKEFORMAT` i `ki.py`) eller en annen modell gir en ny forklaring. Mappen kan slettes når som helst; alt hentes på nytt.

## Struktur

- `backend/`: Python-prosjektet (uv). Koden ligger i `backend/src/backend/`, testene i `backend/tests/`.
- `docs/`: prosjektdokumentasjon (product brief, sjekkliste, KI-logg, testoversikt, brukertest og skjermbilder)
- `fasit-inn/`: Irenes regneark med fasiten for testsettet
- `_bmad-output/`: planleggingen (PRD, arkitektur, epics og stories) og specene for hver story
- `.github/workflows/`: den automatiske sjekken med pytest og ruff
- `.logs/`: logg over arbeidsøktene og åpne punkter
