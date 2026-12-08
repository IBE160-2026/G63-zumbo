# G63 — Biobytes

Prosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng). Gjennomføres solo etter godkjenning fra faglærer.

## Prosjekt: FHI Helsedata-utforsker

KI-assistert applikasjon for å utforske FHIs åpne statistikk om smittsomme sykdommer og laboratoriefunn.

## Medlemmer

- Irene Zumbo

## Dokumentasjon

- [Product Brief (proposal)](docs/product-brief.md)

## Kom i gang

Krever git og [uv](https://docs.astral.sh/uv/) (se lenken for hvordan uv installeres). uv henter selv riktig Python-versjon (3.13). Alle `uv`-kommandoene kjøres fra `backend/`.

### Installere

    git clone https://github.com/IBE160-2026/G63-zumbo.git
    cd G63-zumbo/backend
    uv sync

`uv sync` installerer appen og utviklingsverktøyene (pytest, pytest-socket, respx og ruff) med versjonene som er låst i `uv.lock`.

### Kjøre testene og ruff

Fra `backend/`:

    uv run pytest
    uv run ruff check
    uv run ruff format --check

Alle tre kommandoene skal bestå før hver commit. GitHub Actions kjører de samme tre på hver PR og hver push til main (`.github/workflows/tester.yml`), og PR-en får en grønn hake når alle består. Testene kjører uten nett: `pytest-socket` stopper alle nettverkskall, så ingen test kan kalle FHI eller Claude ved et uhell. Testene trenger heller ingen KI-nøkkel og leser aldri `.env`. De bruker lagrede svar i `backend/tests/fixtures/`. Ekte svar fra FHI for tabell 724 (influensa), 729 (RSV) og 731 (SARS-CoV-2) ligger i `backend/tests/fixtures/fhi/`, og README-en der forklarer formatet og hvordan de ble hentet.

### Starte appen

Fra `backend/`:

    uv run uvicorn backend.web:app --reload

Åpne så http://127.0.0.1:8000 i nettleseren. Forsiden på `/` viser ett kort per virus med andelen positive i siste uke med tall. Trykk på et kort for å åpne resultatsiden på `/resultat`, der du kan endre sesong og aldersgruppe. Gamle adresser med valg (`/?mal=…`) sendes videre til `/resultat`. Appen starter uten `.env`. `--reload` starter appen på nytt når koden endres. Stopp den med Ctrl+C.

### Åpne appen på telefonen

Lenken under «Åpne siden på telefonen» virker bare på telefonen når appen kan nås fra den. Start appen slik at den lytter på nettverket, fra `backend/`:

    uv run uvicorn backend.web:app --host 0.0.0.0 --port 8000

Finn maskinens adresse på det lokale nettverket (på Mac: `ipconfig getifaddr en0`), og åpne `http://<adressen>:8000` på PC-en. Lenken på resultatsiden peker da dit, og den kan sendes til en telefon på samme wifi. Med `--host 0.0.0.0` kan alle på samme nettverk åpne appen, så bruk det bare på et nettverk du stoler på. Åpner du appen på http://127.0.0.1:8000, sier siden at lenken bare virker på maskinen appen kjører på.

### KI-nøkkel er valgfri

`.env` er valgfri. Appen virker uten KI-nøkkel: alt unntatt KI-forklaringen virker. Vil du ha KI-forklaringen, kopierer du `.env.example` til `.env` i reporoten og fyller inn `ANTHROPIC_API_KEY`. Fra reporoten:

    cp .env.example .env

Åpne `.env` i en teksteditor og lim inn nøkkelen etter likhetstegnet, uten mellomrom og uten anførselstegn:

    ANTHROPIC_API_KEY=din-nøkkel-her

Start appen på nytt etterpå, fordi `.env` bare leses når appen starter. Verdiene i `.env` vinner over miljøvariabler med samme navn i skallet. En tom verdi regnes som ikke satt, også når skallet har en verdi.

`ANTHROPIC_MODEL` kan stå tom; da brukes standardmodellen `claude-haiku-5-5`. `.env` og mellomlageret i `.cache/` holdes utenfor git.

Forklaringen lages i `backend/src/backend/ki.py` med prompten i `backend/src/backend/prompts/forklaring.md` (story 4.3). Uten nøkkel kalles ikke Claude. Feiler kallet, blir det ingen forklaring, men resten av siden virker som før.

Forklaringen står nederst på siden, under «Forklaring» (story 4.5). Siden viser graf, tabell og varsel med en gang, og `app.js` henter forklaringen fra `GET /forklaring` etterpå. Mens den lages, står det «Forklaringen lages …». Uten nøkkel står det at forklaringen krever en KI-nøkkel, og feiler noe, står det at forklaringen ikke kunne lages akkurat nå.

Vil du se de tre utfallene uten en ekte nøkkel, starter du appen med en falsk Claude. Fra `backend/`:

    uv run python scripts/vis_forklaring.py forklaring
    uv run python scripts/vis_forklaring.py uten-nokkel
    uv run python scripts/vis_forklaring.py feil

Åpne så http://127.0.0.1:8001 (port 8001, så den ikke kolliderer med den vanlige appen), og trykk på et viruskort. Tallene hentes fra FHI som vanlig, men Claude kalles aldri, og mellomlageret er en midlertidig mappe, så den falske forklaringen havner ikke i `.cache/ki/`. Stopp med Ctrl+C.

### Mellomlager

Svar fra FHI lagres i `.cache/` i reporoten. Tall du har sett før, brukes uten nytt kall, også når FHI er nede (da merket «sist lagrede»), og tall som er 24 timer eller eldre, hentes på nytt (`tjeneste.py`, story 2.9). Knappen «Hent nyeste tall nå» under tabellen henter tallene fra FHI med en gang, uten å bruke de lagrede, og lagrer dem med nytt hentetidspunkt (`POST /hent-nyeste`, story 4.6). FHI publiserer nye tall hver torsdag. Svarer ikke FHI, vises de sist lagrede tallene. Er tallene de samme som før, brukes den lagrede KI-forklaringen. Vil du ha mellomlageret et annet sted, setter du `CACHE_DIR` i `.env` eller i miljøet. En relativ sti regnes fra reporoten. På Vercel (miljøvariabelen `VERCEL` finnes) brukes `/tmp/fhi-helsedata-cache` når `CACHE_DIR` ikke er satt. KI-forklaringer lagres i `ki/` i den samme mappen, og de samme tallene gir den samme forklaringen uten nytt kall til Claude (story 4.4). En ny prompt, et nytt ukeformat (`UKEFORMAT` i `ki.py`) eller en annen modell gir en ny forklaring. Mappen kan slettes når som helst; alt hentes på nytt.

## Struktur

- backend/: Python-prosjekt (uv)
- docs/: prosjektdokumentasjon
