"""Tester for boksen «Les mer hos FHI» (story 3.9, FR-28).

Lenkene står ordrett slik Irene valgte dem 1. desember 2026, så testene fanger
opp om en lenke endres eller en ny dukker opp. FHI mockes med `respx`, og ingen
test når nettet.
"""

import dataclasses
import json
import re
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest
import respx
from fastapi.testclient import TestClient

from backend import domene, web
from backend.config import Innstillinger

FIXTURES = Path(__file__).parent / "fixtures"
TABELL_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/{}"
STIL = (Path(web.__file__).parent / "static" / "style.css").read_text(encoding="utf-8")

FELLES = [
    (
        "Statusrapporter om luftveisinfeksjoner",
        "https://www.fhi.no/publ/statusrapporter/luftveisinfeksjoner/",
    ),
    (
        "Sesongrapport 2025–2026",
        "https://www.fhi.no/publ/2026/luftveisinfeksjoner-i-norge-sesongen-2025-2026/",
    ),
    (
        "Luftveisinfeksjoner (temaside)",
        "https://www.fhi.no/sm/luftveisinfeksjoner/",
    ),
]
TORSDAG = "FHI oppdaterer tallene hver torsdag rundt kl. 13."

HÅNDBOK = {
    "influensa": (
        "Om influensa (Smittevernhåndboka, for helsepersonell)",
        "https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/influensa/",
    ),
    "rsv": (
        "Om RS-virusinfeksjon (Smittevernhåndboka, for helsepersonell)",
        "https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/rs-virusinfeksjon/",
    ),
    "sars-cov-2": (
        "Om covid-19 (Smittevernhåndboka, for helsepersonell)",
        "https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/covid-19/",
    ),
}

FIXTURFILER = {
    724: ("fhi/724-dimensjoner.json", "fhi/724-influensa-2025-2026-alle-nonstl.json"),
    729: ("fhi/729-dimensjoner.json", "fhi/729-rsv-2025-2026-alle-nonstl.json"),
    731: ("fhi/731-dimensjoner.json", "fhi/731-sars-cov-2-2025-2026-alle-nonstl.json"),
}


def _svar(navn: str) -> dict[str, Any]:
    return json.loads((FIXTURES / navn).read_text(encoding="utf-8"))["svar"]


@pytest.fixture
def klient(tmp_path: Path) -> Iterator[TestClient]:
    innstillinger = Innstillinger(None, "modell", tmp_path / "cache")
    with respx.mock(assert_all_called=False) as router:
        for tabell, (dimensjoner, data) in FIXTURFILER.items():
            router.get(TABELL_URL.format(f"{tabell}/dimension")).respond(
                json=_svar(dimensjoner)
            )
            router.post(TABELL_URL.format(f"{tabell}/data")).respond(json=_svar(data))
        with TestClient(web.lag_app(lambda: innstillinger)) as testklient:
            yield testklient


def _boks(klient: TestClient, virus: str) -> str:
    svar = klient.get(
        f"/resultat?mal=1&virus={virus}&sesong=2025/2026&alder=alle",
    )
    assert svar.status_code == 200
    treff = re.search(r'<section class="fhi-lenker".*?</section>', svar.text, re.DOTALL)
    assert treff, f"fant ikke boksen «Les mer hos FHI» for {virus}"
    return treff[0]


def _lenker(boks: str) -> list[tuple[str, str]]:
    return [
        (tekst, adresse)
        for adresse, tekst in re.findall(r'<a href="([^"]+)">([^<]+)</a>', boks)
    ]


@pytest.mark.parametrize("virus", list(HÅNDBOK))
def test_de_tre_felles_lenkene_finnes_på_hver_virusside(
    klient: TestClient, virus: str
) -> None:
    boks = _boks(klient, virus)
    assert "Les mer hos FHI" in boks
    lenker = _lenker(boks)
    for lenke in FELLES:
        assert lenke in lenker
    assert TORSDAG in boks


@pytest.mark.parametrize("virus", list(HÅNDBOK))
def test_virussiden_har_bare_sin_egen_lenke_til_smittevernhåndboka(
    klient: TestClient, virus: str
) -> None:
    lenker = _lenker(_boks(klient, virus))
    assert HÅNDBOK[virus] in lenker
    for annet, (_, adresse) in HÅNDBOK.items():
        if annet != virus:
            assert all(a != adresse for _, a in lenker), annet
    # Ingen andre lenker enn de Irene valgte (og ikke utsiktene for 2025–26).
    assert lenker == [*FELLES, HÅNDBOK[virus]]


@pytest.mark.parametrize("virus", list(HÅNDBOK))
def test_lenkene_viser_at_de_går_til_fhi(klient: TestClient, virus: str) -> None:
    boks = _boks(klient, virus)
    for _, adresse in _lenker(boks):
        assert adresse.startswith("https://www.fhi.no/")
    assert boks.count("(fhi.no)") == len(FELLES) + 1


def test_hvert_virus_har_nøyaktig_én_lenke_til_smittevernhåndboka() -> None:
    assert set(domene.VIRUS) == set(HÅNDBOK)
    for nøkkel, virus in domene.VIRUS.items():
        lenker = [
            getattr(virus, felt.name)
            for felt in dataclasses.fields(virus)
            if isinstance(getattr(virus, felt.name), domene.Lenke)
        ]
        håndbok = [lenke for lenke in lenker if "/smittevernhandboka/" in lenke.adresse]
        assert len(håndbok) == 1, nøkkel
        assert (håndbok[0].tekst, håndbok[0].adresse) == HÅNDBOK[nøkkel]
    # Ingen virus deler lenke med et annet.
    adresser = {v.smittevernhåndbok.adresse for v in domene.VIRUS.values()}
    assert len(adresser) == len(domene.VIRUS)


def test_de_felles_lenkene_i_domenemodellen() -> None:
    felles = domene.FHI_LENKER.felles
    assert [(lenke.tekst, lenke.adresse) for lenke in felles] == FELLES
    assert [lenke.merknad for lenke in felles] == [TORSDAG, None, None]


def test_alle_lenkene_står_i_én_konstant() -> None:
    """Hvert virus henter lenken sin fra `FHI_LENKER`, og ingen andre steder i
    domenemodellen har en adresse til fhi.no."""
    lenker = domene.FHI_LENKER
    assert set(lenker.smittevernhåndbok) == set(domene.VIRUS)
    for nøkkel, virus in domene.VIRUS.items():
        assert virus.smittevernhåndbok is lenker.smittevernhåndbok[nøkkel]
    kilde = Path(domene.__file__).read_text(encoding="utf-8")
    antall = len(lenker.felles) + len(lenker.smittevernhåndbok)
    assert kilde.count("https://www.fhi.no/") == antall


def test_ukjent_virus_viser_ikke_boksen(klient: TestClient) -> None:
    svar = klient.get("/resultat?mal=1&virus=ukjent&sesong=2025/2026&alder=alle")
    assert 'class="fhi-lenker"' not in svar.text


def test_boksen_bruker_bare_farger_som_kontrasttestene_dekker() -> None:
    """Bakgrunn, strek og lenker bruker fargene som test_stil.py sjekker."""
    regler = re.findall(r"\.fhi-lenker[^{]*\{([^}]*)\}", STIL)
    assert regler
    brukt = set(re.findall(r"var\((--[a-z-]+)\)", "".join(regler)))
    assert brukt <= {"--bakgrunn", "--hovedfarge"}
