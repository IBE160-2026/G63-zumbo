"""Tester for de faste begrepsforklaringene (story 3.6, FR-13).

Tekstene er Irenes fra story 3.5 (issue #19). Testene sjekker at alle åtte
finnes, at hver har høyst tre setninger, og at modulen hører til den rene
kjernen.
"""

import ast
import re
import sys
from pathlib import Path

import pytest

from backend import begreper
from backend.begreper import BEGREPER, TYNT_DATAGRUNNLAG

NAVN = [
    "Andel positive",
    "Prosentpoeng",
    "Test og positiv prøve",
    "Sesong",
    "Aldersgruppe",
    "Overvåkingstype",
    "MSIS",
    "For tynt datagrunnlag",
]
"""De åtte begrepene i FR-13, i samme rekkefølge."""


def setninger(tekst: str) -> int:
    """Antall setninger: punktum, spørsmålstegn eller utropstegn som står sist
    eller før mellomrom og stor bokstav.

    Slik telles ikke «1. mars» som to setninger.
    """
    return len(re.findall(r"[.!?](?=$|\s+[A-ZÆØÅ«])", tekst.strip()))


def test_alle_åtte_begrepene_finnes() -> None:
    assert [b.navn for b in BEGREPER] == NAVN


@pytest.mark.parametrize("begrep", BEGREPER, ids=lambda b: b.nøkkel)
def test_hver_tekst_har_høyst_tre_setninger(begrep: begreper.Begrep) -> None:
    assert 1 <= setninger(begrep.tekst) <= 3, begrep.tekst


SETNINGSSTARTER = {
    "andel-positive": ["Andel positive viser", "Ble 1 000", "Andelen påvirkes"],
    "prosentpoeng": ["Forskjellen mellom", "Går andelen fra"],
    "test-og-positiv-prove": ["Tester er antall", "En person telles", "En positiv"],
    "sesong": ["En sesong går", "Det er omtrent", "FHIs egne ukerapporter"],
    "aldersgruppe": ["Du kan se", "Virus rammer", "Jo smalere"],
    "overvakingstype": ["Appen viser tall", "Fyrtårnsystemet er", "Appen bruker"],
    "msis": ["MSIS står for", "Laboratoriene sender", "Appen viser bare"],
    "tynt-datagrunnlag": ["Varselet betyr", "Det kan skyldes", "Da kom alle"],
}
"""Begynnelsen på hver setning i appens begrepstekster, talt for hånd.

«Ble 1 000 personer», «5 %», «2 % til 3 %» og «1. mars 2025» står midt i en
setning og er de vanskelige tilfellene for `setninger`."""


@pytest.mark.parametrize("begrep", BEGREPER, ids=lambda b: b.nøkkel)
def test_setningstellingen(begrep: begreper.Begrep) -> None:
    """`setninger` teller setningene i appens egne tekster riktig.

    Testen bruker tekstene i `begreper.py`, ikke egne eksempler. Den feiler
    hvis en tekst får en setning mer eller mindre uten at lista over er rettet,
    og hvis `setninger` teller feil, for eksempel deler ved «1. mars».
    """
    starter = SETNINGSSTARTER[begrep.nøkkel]
    assert begrep.tekst.startswith(starter[0]), begrep.tekst
    for start in starter[1:]:
        assert re.search(rf"[.!?] {re.escape(start)}", begrep.tekst), start
    assert setninger(begrep.tekst) == len(starter), begrep.tekst


def test_nøklene_er_unike_og_gyldige_som_html_id() -> None:
    nøkler = [b.nøkkel for b in BEGREPER]
    assert len(set(nøkler)) == len(nøkler)
    for nøkkel in nøkler:
        assert re.fullmatch(r"[a-z0-9-]+", nøkkel), nøkkel
    assert BEGREPER[0].html_id == "begrep-andel-positive"


def test_varselets_begrep_finnes() -> None:
    begrep = next(b for b in BEGREPER if b.nøkkel == TYNT_DATAGRUNNLAG)
    assert begrep.navn == "For tynt datagrunnlag"


def test_prosentpoeng_har_irenes_tekst() -> None:
    """Teksten er Irenes, ordrett (beslutning 8.12.2026)."""
    tekst = next(b.tekst for b in BEGREPER if b.navn == "Prosentpoeng")
    assert tekst == (
        "Forskjellen mellom to prosenttall. Går andelen fra 2 % til 3 %, er det "
        "opp 1 prosentpoeng."
    )


def test_overvåkingstype_nevner_klinisk_praksis_og_fyrtårnsystemet() -> None:
    tekst = next(b.tekst for b in BEGREPER if b.navn == "Overvåkingstype")
    assert "vanlig klinisk praksis" in tekst
    assert "Fyrtårnsystemet" in tekst


def test_test_og_positiv_prøve_sier_at_en_person_telles_én_gang_per_uke() -> None:
    """Tester er personer testet per uke (PRD kapittel 3, «Test»).

    Endret 1. desember 2026: Irenes kontroll mot FHIs statistikkbank.
    """
    tekst = next(b.tekst for b in BEGREPER if b.navn == "Test og positiv prøve")
    assert tekst.startswith("Tester er antall personer som ble testet")
    assert "bare én gang per uke" in tekst
    assert "prøver som et laboratorium" not in tekst


def test_andel_positive_regner_av_de_testede() -> None:
    """Andelen er positive prøver av de testede (PRD kapittel 3, «Andel positive»).

    Endret 1. desember 2026: Irenes kontroll mot FHIs statistikkbank.
    """
    tekst = next(b.tekst for b in BEGREPER if b.navn == "Andel positive")
    assert "prosent av de testede som hadde en positiv prøve" in tekst
    assert "1 000 personer testet" in tekst
    assert "prøvene som var positive" not in tekst


# --- Ren kjerne (AD-1) ---


def test_begreper_importerer_bare_standardbiblioteket() -> None:
    tre = ast.parse(Path(begreper.__file__).read_text(encoding="utf-8"))
    moduler: set[str] = set()
    for node in ast.walk(tre):
        if isinstance(node, ast.Import):
            moduler |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom):
            moduler.add((node.module or "").split(".")[0])
    assert moduler <= set(sys.stdlib_module_names), moduler
