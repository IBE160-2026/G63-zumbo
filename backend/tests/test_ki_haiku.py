"""De 15 KI-forklaringene laget på nytt med Haiku (SM-4, FR-21).

Irenes beslutning 12. desember 2026: svarene fra 10. desember ble skrevet av
Claude Opus 5.5 i samme samtale som vurderingen, og er merket «laget i
samtale, ikke gyldig». De er laget på nytt med Claude Haiku 5.5 som egen agent
i Claude Code, med bare prompten, og lagret uten retting. Testen sjekker at
filene er der, har riktig form, peker på en prompt som finnes, og at hvert tall
i svaret står i prompten (K1). Innholdet vurderes av Irene. Claude kalles
aldri.
"""

import re
from pathlib import Path

import pytest

KI = Path(__file__).parent / "fixtures" / "ki"
HAIKU = sorted((KI / "haiku").glob("*.md"))
OPUS = sorted(
    [
        *(KI / "testsett").glob("*.md"),
        *(KI / "mal2").glob("*.md"),
        *(KI / "mal3").glob("*.md"),
    ]
)


def _prompt(fil: Path) -> str:
    tekst = fil.read_text(encoding="utf-8")
    return tekst.split("~~~~markdown\n", 1)[1].split("\n~~~~", 1)[0]


def _svar(fil: Path) -> str:
    return fil.read_text(encoding="utf-8").rsplit("## Svar\n\n", 1)[1].strip()


def _promptfil(haiku: Path) -> Path:
    tekst = haiku.read_text(encoding="utf-8")
    sti = re.search(r"- Prompt: den samme som i `\.\./([^`]+)`", tekst)
    assert sti, haiku.name
    return KI / sti.group(1)


def test_femten_forklaringer_en_per_opus_forklaring() -> None:
    assert len(HAIKU) == 15
    assert sorted(_promptfil(h) for h in HAIKU) == OPUS


@pytest.mark.parametrize("fil", HAIKU, ids=lambda f: f.name[:2])
def test_fila_sier_modell_dato_og_at_den_ikke_er_rettet(fil: Path) -> None:
    tekst = fil.read_text(encoding="utf-8")
    assert "- Modell: Claude Haiku 5.5 (`model: haiku`) som egen agent" in tekst
    assert "Ikke et API-kall" in tekst
    assert "- Dato: 12. desember 2026" in tekst
    assert "uten retting" in tekst


@pytest.mark.parametrize("fil", HAIKU, ids=lambda f: f.name[:2])
def test_svaret_er_skrevet_og_på_høyst_120_ord(fil: Path) -> None:
    svar = _svar(fil)
    assert svar
    assert len(svar.split()) <= 120


@pytest.mark.parametrize("fil", HAIKU, ids=lambda f: f.name[:2])
def test_hvert_tall_i_svaret_står_i_prompten(fil: Path) -> None:
    """K1: ingen tall er regnet ut eller hentet utenfra."""
    prompt = _prompt(_promptfil(fil))
    for tall in re.findall(r"\d+(?:,\d+)?", _svar(fil)):
        assert tall in prompt, tall


@pytest.mark.parametrize("fil", OPUS, ids=lambda f: f"{f.parent.name}-{f.name[:2]}")
def test_opus_svarene_er_merket_ikke_gyldige(fil: Path) -> None:
    assert "- Gyldighet: Laget i samtale, ikke gyldig." in fil.read_text(
        encoding="utf-8"
    )
