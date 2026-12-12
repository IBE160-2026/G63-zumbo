"""Lager KI-promptene for de 10 utvalgene i testsettet (story 7.4).

Kjøres for hånd, aldri fra testene:

    uv run python scripts/lag_ki_prompter.py

Kjør fra `backend/`. Skriptet bruker appens egen kode: `Tjeneste.svar` med de
lagrede API-svarene i `tests/fixtures/fhi/testsett-*.json` (FHI mockes med
`respx`, klokka står på hentetidspunktet), og så `ki.lag_prompt` med den samme
`prompts/forklaring.md` som appen bruker. Claude kalles ikke, og ingen
KI-nøkkel trengs.

Hver prompt lagres i `tests/fixtures/ki/testsett/NN-....md`, sammen med svaret.
Svarene er skrevet med Claude Code (Claude Opus 5.5) via abonnementet, ikke med
API-et (Endret 1. desember 2026: Irenes beslutning). Skriptet skriver ikke
svarene: finnes fila fra før, beholdes svaret som står der. Til slutt samles
alle utvalg, prompter og svar i `docs/ki-forklaringer.md`. Fasiten i
`tests/fixtures/testsett/` leses ikke.
"""

import json
import sys
import tempfile
from datetime import datetime
from pathlib import Path

import respx

from backend import ki
from backend.config import Innstillinger
from backend.domene import Utvalg
from backend.tjeneste import Tjeneste

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hent_testsett import UTVALG, dimensjonsfil, filnavn

BACKEND = Path(__file__).resolve().parent.parent
FHI = BACKEND / "tests" / "fixtures" / "fhi"
UT = BACKEND / "tests" / "fixtures" / "ki" / "testsett"
DOKUMENT = BACKEND.parent / "docs" / "ki-forklaringer.md"
MODELL = "Claude Opus 5.5 (claude-opus-5-5) i Claude Code, via abonnementet"
DATO = "10. desember 2026"
"""Ny runde etter Irenes vurdering i `docs/sm4-vurdering.md` (første runde: 1. desember)."""
SVAR = "## Svar\n\n"
IKKE_SKREVET = "(ikke skrevet ennå)"
GYLDIGHET = (
    "Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,\n"
    "  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes\n"
    "  beslutning 12. desember 2026)"
)
FHI_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/{}"


def _les(navn: str) -> dict:
    return json.loads((FHI / navn).read_text(encoding="utf-8"))


def prompt(nr: int) -> str:
    """Prompten appen ville sendt til Claude for utvalg `nr`."""
    virus, sesong, alder = UTVALG[nr]
    utvalg = Utvalg(1, virus, sesong, alder)
    api = _les(filnavn(nr))
    hentet = datetime.fromisoformat(api["hentet"])
    with tempfile.TemporaryDirectory() as mappe, respx.mock() as router:
        router.get(FHI_URL.format(f"{utvalg.tabell}/dimension")).respond(
            json=_les(dimensjonsfil(utvalg.tabell))["svar"]
        )
        router.post(FHI_URL.format(f"{utvalg.tabell}/data")).respond(json=api["svar"])
        tjeneste = Tjeneste(Innstillinger(None, "ingen", Path(mappe)))
        resultat = tjeneste.svar(utvalg, hentet)
    assert resultat.serie is not None and resultat.kilde is not None, resultat.melding
    return ki.lag_prompt(resultat.serie, resultat.regelutslag, resultat.kilde)


def _tittel(nr: int) -> str:
    virus, sesong, alder = UTVALG[nr]
    return f"Utvalg {nr}: {virus}, {sesong}, {alder}"


def _svar(sti: Path) -> str:
    """Svaret som står i fila fra før, eller `IKKE_SKREVET`."""
    if not sti.exists():
        return IKKE_SKREVET
    return sti.read_text(encoding="utf-8").rsplit(SVAR, 1)[1].strip()


def _fil(nr: int, svar: str) -> str:
    return (
        f"# {_tittel(nr)}\n\n"
        f"- Modell: {MODELL}\n"
        f"- Gyldighet: {GYLDIGHET}.\n"
        f"- Dato: {DATO}\n"
        f"- Prompten er laget med `scripts/lag_ki_prompter.py`.\n\n"
        f"## Prompt\n\n~~~~markdown\n{prompt(nr)}\n~~~~\n\n"
        f"{SVAR}{svar}\n"
    )


def main() -> None:
    UT.mkdir(parents=True, exist_ok=True)
    innledning = (
        "# KI-forklaringer for testsettet (story 7.4)\n\n"
        "Forklaringene for de 10 utvalgene i testsettet, med prompten slik appen "
        "bygger den og svaret. Laget med `backend/scripts/lag_ki_prompter.py`; "
        "hvert utvalg ligger også i `backend/tests/fixtures/ki/testsett/`.\n\n"
        f"- Modell: {MODELL}\n"
        f"- Dato: {DATO}\n\n"
        "*Endret 1. desember 2026: Irenes beslutning.* Forklaringene er laget "
        "med Claude Code via abonnementet i stedet for Haiku via API-et, fordi "
        "Irene ikke vil betale utover abonnementet. Svarene er skrevet uten å se "
        "fasiten eller forventet varsel utover det prompten selv inneholder. "
        "Vurderingen mot FR-21 gjøres i story 7.5.\n\n"
        "*Endret 10. desember 2026: Irenes beslutning.* Ny runde etter Irenes "
        "vurdering i `docs/sm4-vurdering.md`. Promptene har fått de fem "
        "endringene derfra, og forklaringene er laget på nytt. Gamle og nye svar "
        "står ved siden av hverandre i `docs/sm4-ny-runde.md`.\n\n"
        "*Endret 12. desember 2026: Irenes beslutning etter SM-4.* Svarene "
        "fra 10. desember er laget i samtale og er ikke gyldige: de ble skrevet "
        "av Claude Opus 5.5 i samme samtale som Irenes vurdering. Forklaringene "
        "er laget på nytt med Claude Haiku 5.5 som egen agent, med bare "
        "prompten, i `backend/tests/fixtures/ki/haiku/`. Opus- og Haiku-svarene "
        "står side om side i `docs/sm4-ny-runde.md`.\n"
    )
    deler = [innledning]
    for nr in sorted(UTVALG):
        navn = filnavn(nr).removeprefix("testsett-").removesuffix(".json")
        sti = UT / f"{navn}.md"
        innhold = _fil(nr, _svar(sti))
        sti.write_text(innhold, encoding="utf-8")
        print(sti.relative_to(BACKEND))
        # Ett nivå ned i samledokumentet, men ikke inne i prompten.
        deler.append(
            "#"
            + innhold.replace("\n## Prompt\n", "\n### Prompt\n", 1).replace(
                "\n" + SVAR, "\n#" + SVAR, 1
            )
        )
    DOKUMENT.write_text("\n".join(deler), encoding="utf-8")
    print(DOKUMENT.relative_to(BACKEND.parent))


if __name__ == "__main__":
    main()
