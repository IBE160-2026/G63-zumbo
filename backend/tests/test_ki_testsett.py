"""De lagrede KI-forklaringene for testsettet (story 7.4, SM-4, FR-20).

Forklaringene er laget med Claude Code via abonnementet, ikke med API-et
(Endret 1. desember 2026: Irenes beslutning). Testen sjekker bare at filene er
der og har riktig form. Innholdet vurderes av Irene i story 7.5. Claude kalles
aldri, og FHI mockes (NFR-10).
"""

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

SKRIPTER = Path(__file__).parent.parent / "scripts"
MAPPE = Path(__file__).parent / "fixtures" / "ki" / "testsett"
DOKUMENT = Path(__file__).parent.parent.parent / "docs" / "ki-forklaringer.md"
MODELL = "Claude Opus 5.5 (claude-opus-5-5)"


def _skript() -> ModuleType:
    sys.path.insert(0, str(SKRIPTER))
    spec = importlib.util.spec_from_file_location(
        "lag_ki_prompter", SKRIPTER / "lag_ki_prompter.py"
    )
    assert spec and spec.loader
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


SKRIPT = _skript()
NUMRE = sorted(SKRIPT.UTVALG)


def _fil(nr: int) -> Path:
    (fil,) = MAPPE.glob(f"{nr:02d}-*.md")
    return fil


def _svar(nr: int) -> str:
    return _fil(nr).read_text(encoding="utf-8").rsplit("## Svar\n\n", 1)[1].strip()


def test_det_finnes_en_fil_per_utvalg() -> None:
    assert NUMRE == list(range(1, 11))
    assert len(list(MAPPE.glob("*.md"))) == 10


@pytest.mark.parametrize("nr", NUMRE)
def test_fila_har_modell_og_dato(nr: int) -> None:
    tekst = _fil(nr).read_text(encoding="utf-8")
    assert f"- Modell: {MODELL}" in tekst
    assert "- Dato: 10. desember 2026" in tekst


@pytest.mark.parametrize("nr", NUMRE)
def test_svaret_er_skrevet_og_på_høyst_120_ord(nr: int) -> None:
    svar = _svar(nr)
    assert svar and svar != SKRIPT.IKKE_SKREVET
    assert len(svar.split()) <= 120


@pytest.mark.parametrize("nr", NUMRE)
def test_prompten_er_den_appen_lager(nr: int) -> None:
    """Endres prompten, ukeformatet eller tallene, må forklaringen lages på nytt."""
    tekst = _fil(nr).read_text(encoding="utf-8")
    assert f"~~~~markdown\n{SKRIPT.prompt(nr)}\n~~~~" in tekst


@pytest.mark.parametrize("nr", NUMRE)
def test_samledokumentet_har_svaret(nr: int) -> None:
    assert _svar(nr) in DOKUMENT.read_text(encoding="utf-8")


def test_promptene_har_endringene_fra_sm4_vurderingen() -> None:
    """De fem endringene i `docs/sm4-vurdering.md` (Irenes beslutning
    10.12.2026) står i promptene der de passer: 1, 2 og 4 i alle tre, 3 i mal 1
    og mal 2 (mal 3 har ingen utvikling uke for uke), og 5 i mal 2."""
    from backend import ki

    maler = {
        1: ki.PROMPT.read_text(encoding="utf-8"),
        2: ki.PROMPT_MAL2.read_text(encoding="utf-8"),
        3: ki.PROMPT_MAL3.read_text(encoding="utf-8"),
    }
    for mal, tekst in maler.items():
        # 1. Ikke «vær forsiktig», men at tallene er usikre og hvorfor.
        assert "Ikke skriv «vær forsiktig»." in tekst, mal
        # 2. Nøyaktig antall når andelen er 0,0 %.
        assert "skriv det nøyaktige antallet positive" in tekst, mal
        assert "«ingen påvist» bare når det er 0 positive" in tekst, mal
        # 4. Korte setninger med få tall.
        assert "med høyst to tall i hver setning" in tekst, mal
    for mal in (1, 2):
        # 3. Oppgang, nedgang eller stabil, der stabil er under 0,5 prosentpoeng.
        assert "oppgang, nedgang eller stabil" in maler[mal]
        assert "mindre enn 0,5 prosentpoeng fra uka før" in maler[mal]
    assert "mindre enn 0,5 prosentpoeng" not in maler[3]
    # 5. Mal 2: toppen kan ikke sammenlignes før sesongen er ferdig.
    assert (
        "skriv at det ikke kan sies ennå om toppen kommer tidligere eller senere"
        in maler[2]
    )
