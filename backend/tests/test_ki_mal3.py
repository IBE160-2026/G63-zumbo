"""Prompten og de lagrede KI-forklaringene for mal 3 (story 8.4, SM-4, FR-33).

Forklaringene er laget med Claude Code via abonnementet, ikke med API-et, som
for mal 2 (Irenes beslutning 8.12.2026). Testen sjekker at filene er der, har
riktig form, og at prompten er den appen lager i dag, både fra skriptet og fra
`Tjeneste`. Innholdet vurderes av Irene mot FR-21 og de tre reglene for mal 3.
Claude kalles aldri.
"""

import importlib.util
import json
from datetime import datetime, timedelta
from pathlib import Path
from types import ModuleType
from typing import Any, Self

import pytest
from anthropic.types import Message, TextBlock, Usage

from backend import ki, mellomlager
from backend.config import Innstillinger
from backend.domene import Utvalg
from backend.tjeneste import GRUPPER, Tjeneste

SKRIPTER = Path(__file__).parent.parent / "scripts"
FHI = Path(__file__).parent / "fixtures" / "fhi"
MODELL = "Claude Opus 5.5 (claude-opus-5-5)"


def _skript() -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        "lag_ki_prompter_mal3", SKRIPTER / "lag_ki_prompter_mal3.py"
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


def test_to_forklaringer() -> None:
    assert len(NUMRE) == 2
    assert len(list(SKRIPT.MAPPE.glob("*.md"))) == 2


@pytest.mark.parametrize("nr", NUMRE)
def test_fila_har_modell_og_dato(nr: int) -> None:
    tekst = SKRIPT.fil(nr).read_text(encoding="utf-8")
    assert f"- Modell: {MODELL} i Claude Code, via abonnementet" in tekst
    assert "- Dato: 10. desember 2026" in tekst


@pytest.mark.parametrize("nr", NUMRE)
def test_svaret_er_skrevet_og_på_høyst_120_ord(nr: int) -> None:
    svar = _svar(nr)
    assert svar and svar != SKRIPT.IKKE_SKREVET
    assert len(svar.split()) <= 120


@pytest.mark.parametrize("nr", NUMRE)
def test_prompten_er_den_skriptet_lager(nr: int) -> None:
    """Endres prompten eller tallene, må forklaringen lages på nytt."""
    tekst = SKRIPT.fil(nr).read_text(encoding="utf-8")
    assert f"~~~~markdown\n{SKRIPT.prompt(nr)}\n~~~~" in tekst


@pytest.mark.parametrize("nr", NUMRE)
def test_svaret_sier_ikke_personer_om_summen(nr: int) -> None:
    """Regelen for mal 3: summen av tester er ikke et antall personer."""
    svar = _svar(nr)
    assert "ikke antall personer" in svar
    assert "personer ble testet" not in svar


def test_rsv_svaret_sier_hvilke_grupper_varselet_gjelder() -> None:
    svar = _svar(2)
    for gruppe in ("5–14 år", "15–29 år", "30–64 år", "65–79 år", "80+ år"):
        assert gruppe in svar


def test_promptfila_har_reglene_fra_mal_1_og_tre_egne() -> None:
    mal1 = ki.PROMPT.read_text(encoding="utf-8")
    mal3 = ki.PROMPT_MAL3.read_text(encoding="utf-8")
    regler1 = mal1.split("## Regler\n", 1)[1].split("\n## ", 1)[0].strip().splitlines()
    for linje in regler1:
        assert linje in mal3
    for regel in (
        "Sammenlign gruppene i samme periode, og si hvilken gruppe som har høyest andel.",
        "Ikke kall summen av tester et antall personer.",
        "Si hvilken gruppe et varsel eller en usikker gruppe gjelder.",
    ):
        assert regel in mal3


class FalskClaude:
    """Står i stedet for `anthropic.Anthropic` og husker prompten."""

    def __init__(self) -> None:
        self.prompter: list[str] = []
        self.messages = self

    def __call__(self, **_: Any) -> Self:
        return self

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        pass

    def create(self, **kwargs: Any) -> Message:
        self.prompter.append(kwargs["messages"][0]["content"])
        return Message(
            id="msg_test",
            type="message",
            role="assistant",
            model="claude-haiku-5-5",
            content=[TextBlock(type="text", text="Forklaring.")],
            stop_reason="end_turn",
            stop_sequence=None,
            usage=Usage(input_tokens=1, output_tokens=1),
        )


@pytest.mark.parametrize("nr", NUMRE)
def test_tjenesten_lager_samme_prompt_som_skriptet(nr: int, tmp_path: Path) -> None:
    """Appen lager nøyaktig den prompten som står i fila (SM-4)."""
    virus = SKRIPT.UTVALG[nr]
    hentet = []
    for alder in GRUPPER:
        lagret: dict[str, Any] = json.loads(
            (
                FHI / f"mal3-{virus}-2026-2027-{alder.replace('+', 'pluss')}.json"
            ).read_text(encoding="utf-8")
        )
        tid = datetime.fromisoformat(lagret["hentet"])
        hentet.append(tid)
        mellomlager.lagre_svar(
            tmp_path, Utvalg(1, virus, "2026/2027", alder), lagret["svar"], tid
        )
    claude = FalskClaude()
    tjeneste = Tjeneste(
        Innstillinger("nøkkel", "claude-haiku-5-5", tmp_path), ny_ki_klient=claude
    )
    nå = max(hentet) + timedelta(minutes=30)
    fordeling = tjeneste.aldersfordeling(virus, "2026/2027", nå)
    utfall = tjeneste.forklaring_aldersfordeling(fordeling, nå)
    assert isinstance(utfall, ki.Forklaring)
    assert claude.prompter == [SKRIPT.prompt(nr)]
    # Andre gang brukes den lagrede forklaringen (AD-7).
    tjeneste.forklaring_aldersfordeling(fordeling, nå)
    assert len(claude.prompter) == 1
