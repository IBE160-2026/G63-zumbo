"""Testsettet mot Irenes fasit (story 7.2 og 7.3, SM-1–SM-3).

Fasiten for de 10 utvalgene står i `fixtures/testsett/`, hentet manuelt fra
statistikk.fhi.no 1.12.2026 (`scripts/lag_fasit.py` skriver den fra regnearkene
i `fasit-inn/`). De lagrede API-svarene står i `fixtures/fhi/testsett-*.json`
(`scripts/hent_testsett.py`). FHI mockes med `respx`, cachen ligger i
`tmp_path`, og klokka står på tidspunktet API-svaret ble hentet. Ingen test når
nettet.

Testene sammenligner appen med fasiten. Er de uenige, er det et avvik som skal
vises Irene, ikke rettes i fasiten eller testen.
"""

import json
import re
from collections.abc import Iterator
from datetime import date, datetime, timedelta
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from typing import Any
from urllib.parse import urlencode
from zoneinfo import ZoneInfo

import pytest
import respx
from fastapi.testclient import TestClient

from backend import web
from backend.config import Innstillinger
from backend.domene import Utvalg
from backend.tjeneste import Tjeneste

FIXTURES = Path(__file__).parent / "fixtures"
FHI_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/{}"
NORSK_TID = ZoneInfo("Europe/Oslo")
NB = " "
KILDE_FASIT = (
    "Hentet manuelt fra statistikk.fhi.no 1.12.2026 (Statistikk per "
    "sykdomstilfelle, Non-Sentinel). FHI sist oppdatert 26.11.2026."
)
SESONGEN_SOM_PÅGÅR = "2026/2027"

KILDETEKST = {
    724: (
        "Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, "
        "Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa antall og "
        "andel»."
    ),
    729: (
        "Kilde: MSIS-labdatabase og Referanselaboratoriet for RS-virus, "
        "Folkehelseinstituttet (FHI). Tabell 729 «RESPIaggr RSV antall og andel»."
    ),
    731: (
        "Kilde: MSIS-labdatabase og Referanselaboratoriet for koronavirus med "
        "utbruddspotensiale, Folkehelseinstituttet (FHI). Tabell 731 «RESPIaggr "
        "SARS-CoV-2 antall og andel»."
    ),
}
"""Kildeteksten per tabell, skrevet ut her og ikke hentet fra `domene` (FR-12)."""

FORVENTET_VARSEL = {1: ["R5"], 4: ["R5"], 7: ["R1"], 8: ["R5"]}
"""Fra bestillingen: R5 for utvalg 1, 4 og 8, R1 for utvalg 7, ingen for de andre."""

TEKST_R5 = (
    "Perioden går over 1. mars 2025. Fra den datoen er alle norske laboratorier "
    "med i tallene, så tall før og etter kan ikke sammenlignes direkte."
)


def _les(sti: Path) -> dict[str, Any]:
    return json.loads(sti.read_text(encoding="utf-8"))


FASIT = {
    fasit["nr"]: fasit
    for fasit in map(_les, sorted((FIXTURES / "testsett").glob("*.json")))
}
NUMRE = sorted(FASIT)


def _api_fil(nr: int) -> Path:
    (fil,) = (FIXTURES / "fhi").glob(f"testsett-{nr:02d}-*.json")
    return fil


def _api(nr: int) -> dict[str, Any]:
    return _les(_api_fil(nr))


def _dimensjoner(tabell: int) -> dict[str, Any]:
    return _les(FIXTURES / "fhi" / f"testsett-{tabell}-dimensjoner.json")


def _tid(tekst: str) -> datetime:
    return datetime.fromisoformat(tekst)


def _utvalg(nr: int) -> Utvalg:
    f = FASIT[nr]
    return Utvalg(1, f["virus"], f["sesong"], f["aldersgruppe"])


def _sti(nr: int) -> str:
    u = _utvalg(nr)
    parametre = {
        "mal": 1,
        "virus": u.virus,
        "sesong": u.sesong,
        "alder": u.aldersgruppe,
    }
    return f"/resultat?{urlencode(parametre)}"


def _andel(påvisninger: int, testede: int) -> str:
    """Andelen regnet ut fra fasitens påvisninger og testede, med én desimal,
    avrundet halvt opp, slik siden skriver den. Regnes fra tallene og ikke fra
    fasitens `andel`, som allerede er avrundet til fire desimaler."""
    eksakt = Decimal(påvisninger * 100) / Decimal(testede)
    avrundet = eksakt.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{avrundet}".replace(".", ",") + f"{NB}%"


def _tall(verdi: int) -> str:
    return f"{verdi:,}".replace(",", NB)


@pytest.fixture
def fhi_mock() -> Iterator[respx.MockRouter]:
    """Dimensjonslistene for alle tre tabeller. Tallene legges til per test."""
    with respx.mock(assert_all_called=False) as router:
        for tabell in KILDETEKST:
            router.get(FHI_URL.format(f"{tabell}/dimension")).respond(
                json=_dimensjoner(tabell)["svar"]
            )
        yield router


def _klient(
    nr: int, mappe: Path, router: respx.MockRouter
) -> tuple[TestClient, datetime]:
    """En app der FHI svarer med det lagrede svaret for utvalget, og klokka står
    på tidspunktet svaret ble hentet."""
    api = _api(nr)
    router.post(FHI_URL.format(f"{_utvalg(nr).tabell}/data")).respond(json=api["svar"])
    hentet = _tid(api["hentet"])
    innstillinger = Innstillinger(None, "modell", mappe)
    return TestClient(web.lag_app(lambda: innstillinger, klokke=lambda: hentet)), hentet


def _rader(html: str) -> list[list[str]]:
    tbody = re.search(r"<tbody>(.*?)</tbody>", html, re.DOTALL)
    assert tbody, "fant ingen tabell"
    rader = []
    for rad in re.findall(r"<tr[^>]*>(.*?)</tr>", tbody[1], re.DOTALL):
        celler = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", rad, re.DOTALL)
        rader.append([re.sub(r"<[^>]+>", "", c).strip() for c in celler])
    return rader


def _varsel(html: str) -> str | None:
    treff = re.search(r'<section class="varsel"(.*?)</section>', html, re.DOTALL)
    return treff[1] if treff else None


def _punkter(varsel: str) -> list[str]:
    return [
        re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", p)).strip()
        for p in re.findall(r"<li>(.*?)</li>", varsel, re.DOTALL)
    ]


# --- Fasiten og de lagrede svarene (7.1, 7.2) ---


def test_testsettet_har_10_utvalg_med_alle_tre_virus() -> None:
    assert NUMRE == list(range(1, 11))
    assert {f["virus"] for f in FASIT.values()} == {"influensa", "rsv", "sars-cov-2"}


@pytest.mark.parametrize("nr", NUMRE)
def test_fasitfila_sier_hvor_og_når_den_er_hentet(nr: int) -> None:
    fasit = FASIT[nr]
    assert fasit["kilde"] == KILDE_FASIT
    assert fasit["hentet"] == "2026-12-01"
    assert fasit["fhi_sist_oppdatert"] == "2026-11-26"
    assert fasit["sum"]["uker"] == len(fasit["uker"])
    assert fasit["sum"]["påvisninger"] == sum(u["påvisninger"] for u in fasit["uker"])
    assert fasit["sum"]["testede"] == sum(u["testede"] for u in fasit["uker"])


@pytest.mark.parametrize("nr", NUMRE)
def test_api_svaret_er_fra_samme_fhi_oppdatering_som_fasiten(nr: int) -> None:
    """FHIs «sist oppdatert» i API-svaret er den samme datoen som i fasiten."""
    oppdatert = _tid(_api(nr)["svar"]["updated"]).astimezone(NORSK_TID)
    assert oppdatert.date().isoformat() == FASIT[nr]["fhi_sist_oppdatert"]


def _neste_oppdatering(oppdatert: date) -> datetime:
    """Torsdagen etter `oppdatert`, kl. 13 norsk tid. FHI oppdaterer hver torsdag."""
    dager = (3 - oppdatert.weekday()) % 7 or 7
    torsdag = oppdatert + timedelta(days=dager)
    return datetime(torsdag.year, torsdag.month, torsdag.day, 13, tzinfo=NORSK_TID)


def test_neste_oppdatering_etter_26_november_er_3_desember_kl_13() -> None:
    assert _neste_oppdatering(date(2026, 11, 26)) == datetime(
        2026, 12, 3, 13, tzinfo=NORSK_TID
    )


@pytest.mark.parametrize(
    "nr", [nr for nr in NUMRE if FASIT[nr]["sesong"] == SESONGEN_SOM_PÅGÅR]
)
def test_sesongen_som_pågår_er_hentet_før_neste_oppdatering(nr: int) -> None:
    """For sesongen som pågår, må API-svaret være hentet etter FHIs oppdatering
    som fasiten bygger på, og før neste oppdatering torsdag kl. 13 (Irenes
    beslutning 1. desember 2026)."""
    api = _api(nr)
    hentet = _tid(api["hentet"])
    oppdatert = _tid(api["svar"]["updated"])
    assert (
        oppdatert
        < hentet
        < _neste_oppdatering(date.fromisoformat(FASIT[nr]["fhi_sist_oppdatert"]))
    )


def test_tre_utvalg_er_fra_sesongen_som_pågår() -> None:
    pågår = [nr for nr in NUMRE if FASIT[nr]["sesong"] == SESONGEN_SOM_PÅGÅR]
    assert pågår == [6, 7, 10]


# --- Tallene på siden (7.2, SM-1) ---


@pytest.mark.parametrize("nr", NUMRE)
def test_tallene_på_siden_er_like_fasiten(
    nr: int, tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    klient, _ = _klient(nr, tmp_path / "cache", fhi_mock)
    with klient:
        svar = klient.get(_sti(nr))
    assert svar.status_code == 200
    rader = _rader(svar.text)
    fasit = FASIT[nr]["uker"]
    assert len(rader) == len(fasit)
    for rad, uke in zip(rader, fasit, strict=True):
        ukenummer = int(uke["uke"][-2:])
        assert rad[0] == f"uke {ukenummer}", uke["uke"]
        assert rad[1:] == [
            _andel(uke["påvisninger"], uke["testede"]),
            _tall(uke["testede"]),
            _tall(uke["påvisninger"]),
        ], uke["uke"]


@pytest.mark.parametrize("nr", NUMRE)
def test_tjenesten_gir_samme_tall_som_fasiten(
    nr: int, tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    """Uke for uke, med år, i dataserien bak siden og KI-forklaringen."""
    _klient(nr, tmp_path, fhi_mock)
    tjeneste = Tjeneste(Innstillinger(None, "modell", tmp_path))
    resultat = tjeneste.svar(_utvalg(nr), _tid(_api(nr)["hentet"]))
    assert resultat.serie is not None and resultat.melding is None
    appen = [
        (f"{u.år}-w{u.ukenummer:02d}", u.positive, u.tester)
        for u in resultat.serie.uker
    ]
    assert appen == [
        (u["uke"], u["påvisninger"], u["testede"]) for u in FASIT[nr]["uker"]
    ]


ALDERSKODE = {"alle": "Alle", "0-4": "0-4 år", "80+": "80+ år"}
"""FHIs kode for aldersgruppene i testsettet, skrevet ut her."""

FASTE_FILTRE = {
    724: {"influenzatypeandsubtype": ["A+B"], "surveillancetype": ["NONSTL"]},
    729: {"rsvtype": ["A+B"], "surveillancetype": ["NONSTL"]},
    731: {"surveillancetype": ["NONSTL"]},
}
"""Totalen for virustypen og vanlig klinisk praksis (fixtures/fhi/README.md)."""


@pytest.mark.parametrize("nr", NUMRE)
def test_appen_ber_fhi_om_utvalget_i_fasiten(
    nr: int, tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    """Mocken svarer på alle kall, så testen sjekker at appen ba om riktig
    aldersgruppe, filtre og uker. Ellers kunne et galt utvalg gi riktige tall."""
    _klient(nr, tmp_path, fhi_mock)
    tjeneste = Tjeneste(Innstillinger(None, "modell", tmp_path))
    tjeneste.svar(_utvalg(nr), _tid(_api(nr)["hentet"]))
    (kall,) = [k for k in fhi_mock.calls if k.request.method == "POST"]
    filtre = {
        d["code"]: d["values"] for d in json.loads(kall.request.content)["dimensions"]
    }
    fasit = FASIT[nr]
    assert filtre == {
        "dateusedforstatistics": [u["uke"] for u in fasit["uker"]],
        "aldersgruppe": [ALDERSKODE[fasit["aldersgruppe"]]],
        **FASTE_FILTRE[_utvalg(nr).tabell],
        "MEASURE_TYPE": ["Detections", "Tests", "pos_rate"],
    }


# --- Kildehenvisningen (7.2, SM-2) ---


@pytest.mark.parametrize("nr", NUMRE)
def test_kildehenvisningen_er_riktig(
    nr: int, tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    klient, hentet = _klient(nr, tmp_path / "cache", fhi_mock)
    with klient:
        html = klient.get(_sti(nr)).text
    tidspunkt = hentet.astimezone(NORSK_TID).strftime("%d.%m.%Y kl. %H:%M")
    kilde = f"{KILDETEKST[_utvalg(nr).tabell]} Hentet {tidspunkt}."
    assert kilde in html
    andre = [t for t in KILDETEKST if t != _utvalg(nr).tabell]
    for tabell in andre:
        assert f"Tabell {tabell} " not in html


# --- Varselet (7.3, SM-3) ---


def test_fasiten_har_varselet_fra_bestillingen() -> None:
    assert {nr: FASIT[nr]["forventet_varsel"] for nr in NUMRE} == {
        nr: FORVENTET_VARSEL.get(nr, []) for nr in NUMRE
    }


@pytest.mark.parametrize("nr", NUMRE)
def test_reglene_gir_forventet_varsel_og_regel(
    nr: int, tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    _klient(nr, tmp_path, fhi_mock)
    tjeneste = Tjeneste(Innstillinger(None, "modell", tmp_path))
    resultat = tjeneste.svar(_utvalg(nr), _tid(_api(nr)["hentet"]))
    assert [u.regel for u in resultat.regelutslag] == FASIT[nr]["forventet_varsel"]


@pytest.mark.parametrize("nr", NUMRE)
def test_siden_viser_varsel_bare_for_de_fire(
    nr: int, tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    klient, _ = _klient(nr, tmp_path / "cache", fhi_mock)
    with klient:
        varsel = _varsel(klient.get(_sti(nr)).text)
    forventet = FASIT[nr]["forventet_varsel"]
    if not forventet:
        assert varsel is None
        return
    assert varsel is not None
    påvisninger = FASIT[nr]["sum"]["påvisninger"]
    begrunnelse = {
        "R1": (
            f"Utvalget har bare {påvisninger} positive prøver. "
            "Det trengs minst 20 for et sikkert tall."
        ),
        "R5": TEKST_R5,
    }
    assert _punkter(varsel) == [begrunnelse[regel] for regel in forventet]
