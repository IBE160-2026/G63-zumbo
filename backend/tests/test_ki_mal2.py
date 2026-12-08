"""De lagrede KI-forklaringene for mal 2 (story 8.1, SM-4, FR-23).

Forklaringene er laget med Claude Code via abonnementet, ikke med API-et, som i
story 7.4 (Irenes beslutning 7.12.2026). Testen sjekker at filene er der, har
riktig form, og at prompten er den appen lager i dag. Innholdet vurderes av
Irene mot FR-21 og de fire reglene for mal 2. Claude kalles aldri.
"""

import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

SKRIPTER = Path(__file__).parent.parent / "scripts"
MODELL = "Claude Opus 5.5 (claude-opus-5-5)"


def _skript() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "lag_ki_prompter_mal2", SKRIPTER / "lag_ki_prompter_mal2.py"
    )
    assert spec and spec.loader
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


SKRIPT = _skript()
NUMRE = sorted(SKRIPT.UTVALG)


def _svar(nr: int) -> str:
    tekst = SKRIPT.fil(nr).read_text(encoding="utf-8")
    return tekst.rsplit("## Svar\n\n", 1)[1].strip()


def test_to_eller_tre_forklaringer() -> None:
    assert 2 <= len(NUMRE) <= 3
    assert len(list(SKRIPT.MAPPE.glob("*.md"))) == len(NUMRE)


@pytest.mark.parametrize("nr", NUMRE)
def test_fila_har_modell_og_dato(nr: int) -> None:
    tekst = SKRIPT.fil(nr).read_text(encoding="utf-8")
    assert f"- Modell: {MODELL} i Claude Code, via abonnementet" in tekst
    assert f"- Dato: {SKRIPT.DATO[nr]}" in tekst


@pytest.mark.parametrize("nr", NUMRE)
def test_svaret_er_skrevet_og_på_høyst_120_ord(nr: int) -> None:
    svar = _svar(nr)
    assert svar and svar != SKRIPT.IKKE_SKREVET
    assert len(svar.split()) <= 120


@pytest.mark.parametrize("nr", NUMRE)
def test_prompten_er_den_appen_lager(nr: int) -> None:
    """Endres prompten, ukeformatet eller tallene, må forklaringen lages på nytt."""
    tekst = SKRIPT.fil(nr).read_text(encoding="utf-8")
    assert f"~~~~markdown\n{SKRIPT.prompt(nr)}\n~~~~" in tekst
    assert "Regler for sammenligningen" in SKRIPT.prompt(nr)


@pytest.mark.parametrize("nr", NUMRE)
def test_svaret_nevner_begge_sesongene(nr: int) -> None:
    svar = _svar(nr)
    assert "2026/2027" in svar
    assert "2025/2026" in svar
