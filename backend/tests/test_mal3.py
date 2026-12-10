"""Tester for mal 3: aldersgruppene (story 8.4 og 8.5, FR-33, FR-34).

Reglene og summene testes med konstruerte serier. Siden testes med de lagrede
API-svarene for de seks aldersgruppene i 2026/2027, hentet 8.12.2026 fra FHIs
oppdatering 3.12.2026 (`fixtures/fhi/mal3-*`). FHI mockes med `respx`, cachen
ligger i `tmp_path`, og klokka står like etter hentingen, så de lagrede svarene
er ferske. Ingen test når nettet.
"""

import json
import re
from collections.abc import Iterator
from datetime import datetime, timedelta
from html import unescape
from pathlib import Path
from typing import Any

import pytest
import respx
from fastapi.testclient import TestClient

from backend import formatering, kontrollregler, mellomlager, web
from backend import sesong as sesong_
from backend.config import Innstillinger
from backend.domene import (
    ALDERSGRUPPER,
    Dataserie,
    Gruppetall,
    Uke,
    Utvalg,
    gruppetall,
    høyest,
    lavest,
    periode,
)
from backend.tjeneste import GRUPPER, Tjeneste

FIXTURES = Path(__file__).parent / "fixtures" / "fhi"
FHI_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/{}"
NB = "\u00a0"
SESONG = "2026/2027"
VIRUS = ("influensa", "rsv", "sars-cov-2")


def _les(navn: str) -> dict[str, Any]:
    return json.loads((FIXTURES / navn).read_text(encoding="utf-8"))


def _fil(virus: str, alder: str) -> str:
    return f"mal3-{virus}-2026-2027-{alder.replace('+', 'pluss')}.json"


HENTET = max(
    datetime.fromisoformat(_les(_fil(v, a))["hentet"]) for v in VIRUS for a in GRUPPER
)
NÅ = HENTET + timedelta(minutes=30)


# --- Konstruerte serier ---


def _serie(
    alder: str, *tall: tuple[int | None, int | None], sesong: str = SESONG
) -> Dataserie:
    """En serie med de første ukene i sesongen."""
    uker = [
        Uke(år, nr, t, p)
        for (år, nr), (t, p) in zip(sesong_.uker(sesong), tall, strict=False)
    ]
    return Dataserie(Utvalg(1, "rsv", sesong, alder), tuple(uker))


def _grupper(*serier: Dataserie) -> tuple[Gruppetall, ...]:
    uker = periode(serier)
    return tuple(gruppetall(s, uker) for s in serier)


# --- Perioden og summene (FR-33) ---


def test_perioden_er_de_4_siste_ukene_med_tall() -> None:
    serie = _serie("0-4", *[(100, 1)] * 6)
    assert periode([serie]) == ((2026, 42), (2026, 43), (2026, 44), (2026, 45))


def test_perioden_er_felles_for_gruppene() -> None:
    """En uke har tall når minst én gruppe har tall for den."""
    a = _serie("0-4", (100, 1), (100, 1), (100, 1), (100, 1), (None, None))
    b = _serie("80+", (100, 1), (100, 1), (100, 1), (100, 1), (100, 1))
    assert periode([a, b])[-1] == (2026, 44)
    assert len(periode([a, b])) == 4


def test_færre_enn_4_uker_gir_alle_ukene_så_langt() -> None:
    serie = _serie("0-4", (100, 1), (100, 2))
    uker = periode([serie])
    assert uker == ((2026, 40), (2026, 41))
    assert formatering.periode(uker) == "uke 40–41 (2 uker med tall så langt)"
    assert formatering.periode(uker[:1]) == "uke 40 (1 uke med tall så langt)"
    assert formatering.periode(((2026, 45), (2026, 46), (2026, 47), (2026, 48))) == (
        "uke 45–48"
    )


def test_uten_uker_med_tall_er_perioden_tom() -> None:
    assert periode([_serie("0-4", (None, None))]) == ()
    assert periode([]) == ()


def test_samlet_andel_er_sum_delt_på_sum_ikke_snitt() -> None:
    """10 av 100 og 1 av 900 gir 11 av 1 000 = 1,1 %, ikke snittet 5,6 %."""
    (g,) = _grupper(_serie("0-4", (100, 10), (900, 1)))
    assert (g.tester, g.positive) == (1000, 11)
    assert g.andel == pytest.approx(1.1)


def test_skjulte_uker_telles_ikke_i_summen() -> None:
    """Uka med skjult antall tester er i perioden, fordi en annen gruppe har
    tall der, men den telles ikke i summen (FR-33)."""
    g, _ = _grupper(
        _serie("0-4", (100, 10), (None, 5), (200, 4), (300, 6)),
        _serie("80+", (100, 1), (100, 1), (100, 1), (100, 1)),
    )
    assert (g.tester, g.positive) == (600, 20)
    assert g.skjulte_tester
    assert g.usikker


@pytest.mark.parametrize(
    ("tall", "usikker"),
    [
        ([(10, 1), (10, 1), (9, 1)], True),  # 29 tester i sum
        ([(10, 1), (10, 1), (10, 1)], False),  # 30 tester i sum
        ([(30, 31)], True),  # flere positive enn tester
        ([(100, 1), (None, 1)], True),  # skjult antall tester i én uke
    ],
)
def test_usikker_gruppe_er_regelen_for_usikker_uke_brukt_på_summen(
    tall: list[tuple[int | None, int | None]], usikker: bool
) -> None:
    # En annen gruppe med tall i alle ukene, så perioden har alle ukene.
    annen = _serie("80+", *[(100, 1)] * len(tall))
    g, _ = _grupper(_serie("0-4", *tall), annen)
    assert g.usikker is usikker


def test_høyest_og_lavest_velger_den_yngste_ved_lik_andel() -> None:
    grupper = _grupper(
        _serie("0-4", (100, 5)), _serie("5-14", (100, 5)), _serie("80+", (100, 9))
    )
    assert høyest(grupper).aldersgruppe == "80+"  # type: ignore[union-attr]
    assert lavest(grupper).aldersgruppe == "0-4"  # type: ignore[union-attr]
    like = _grupper(_serie("0-4", (100, 5)), _serie("5-14", (200, 10)))
    assert høyest(like).aldersgruppe == "0-4"  # type: ignore[union-attr]


def test_høyest_tar_med_usikre_grupper() -> None:
    grupper = _grupper(_serie("0-4", (1000, 50)), _serie("80+", (29, 10)))
    topp = høyest(grupper)
    assert topp is not None and topp.aldersgruppe == "80+" and topp.usikker


# --- Kontrollreglene per gruppe (FR-34) ---


def _regler(*serier: Dataserie) -> list[tuple[str, str]]:
    return [
        (g, u.regel) for g, u in kontrollregler.vurder_aldersgrupper(_grupper(*serier))
    ]


def test_r1_per_gruppe_19_og_20_positive() -> None:
    nitten = _serie("0-4", (100, 5), (100, 5), (100, 5), (100, 4))
    tjue = _serie("5-14", (100, 5), (100, 5), (100, 5), (100, 5))
    assert _regler(nitten, tjue) == [("0-4", "R1")]


def test_r2_én_av_4_uker_med_færre_enn_30_tester() -> None:
    """1 av 4 uker er 25 %, over grensen på 20 %."""
    serie = _serie("0-4", (29, 10), (100, 10), (100, 10), (100, 10))
    assert ("0-4", "R2") in _regler(serie)
    alle_30 = _serie("0-4", (30, 10), (100, 10), (100, 10), (100, 10))
    assert ("0-4", "R2") not in _regler(alle_30)


def test_r3_én_manglende_uke_i_perioden() -> None:
    """Uka med skjulte tall er i perioden, fordi en annen gruppe har tall der."""
    a = _serie("0-4", (100, 10), (100, 10), (None, None), (100, 10))
    b = _serie("5-14", (100, 10), (100, 10), (100, 10), (100, 10))
    assert ("0-4", "R3") in _regler(a, b)
    assert ("5-14", "R3") not in _regler(a, b)


def test_r4_når_perioden_har_færre_enn_3_uker() -> None:
    to = _serie("0-4", (100, 20), (100, 20))
    assert _regler(to) == [("0-4", "R4")]
    tre = _serie("0-4", (100, 20), (100, 20), (100, 20))
    assert _regler(tre) == []


def test_r6_når_gruppa_med_høyest_andel_har_29_tester() -> None:
    stor = _serie("0-4", (1000, 50), (1000, 50))
    for n, forventet in ((29, True), (30, False)):
        topp = _serie("80+", (n, 15), (0, 0), sesong=SESONG)
        utslag = kontrollregler.vurder_aldersgrupper(_grupper(stor, topp))
        r6 = [u for g, u in utslag if u.regel == "R6"]
        assert bool(r6) is forventet
    topp = _serie("80+", (29, 15))
    utslag = kontrollregler.vurder_aldersgrupper(_grupper(stor, topp))
    (r6,) = [(g, u) for g, u in utslag if u.regel == "R6"]
    assert r6[0] == "80+"
    assert r6[1].tekst == (
        "Gruppa med høyest andel, 80+ år, er usikker fordi den har bare 29 tester "
        "i perioden. Den høyeste søylen kan derfor være tilfeldig."
    )


def test_r6_gjelder_bare_gruppa_med_høyest_andel() -> None:
    """En usikker gruppe som ikke har høyest andel, gir ikke R6, men markeres
    i grafen og tabellen."""
    usikker_lav = _serie("0-4", *[(7, 1)] * 4)
    sikker_høy = _serie("80+", *[(1000, 500)] * 4)
    grupper = _grupper(usikker_lav, sikker_høy)
    assert grupper[0].usikker
    assert _regler(usikker_lav, sikker_høy) == [("0-4", "R1"), ("0-4", "R2")]


def test_r5_slår_aldri_inn_i_2024_2025() -> None:
    """Perioden i 2024/2025 er uke 17–20 i 2025, etter 1. mars 2025 (FR-34).
    Uke 18 og 19 i 2025 har like tall hos FHI (#99), og det gir ingen egen regel."""
    tall = [(1000, 50)] * 33
    tall[30] = tall[31] = (7090, 278)
    serie = _serie("alle", *tall, sesong="2024/2025")
    uker = periode([serie])
    assert [nr for _, nr in uker] == [17, 18, 19, 20]
    assert kontrollregler.vurder(serie)[-1].regel == "R5"  # mal 1: hele sesongen
    assert _regler(serie) == []


def test_varselet_begynner_med_gruppa() -> None:
    utslag = kontrollregler.vurder_aldersgrupper(
        _grupper(_serie("80+", (100, 2), (100, 2), (100, 2), (100, 0)))
    )
    assert [(ALDERSGRUPPER[g].etikett, u.regel) for g, u in utslag] == [
        ("80+ år", "R1")
    ]


# --- Ekte tall fra FHI (oppdatering 3.12.2026) ---


@pytest.fixture
def fhi_mock() -> Iterator[respx.MockRouter]:
    with respx.mock(assert_all_called=False) as router:
        for tabell in (724, 729, 731):
            router.get(FHI_URL.format(f"{tabell}/dimension")).respond(
                json=_les(f"mal3-{tabell}-dimensjoner.json")["svar"]
            )
        yield router


@pytest.fixture
def mappe(tmp_path: Path) -> Path:
    mappe = tmp_path / "cache"
    for virus in VIRUS:
        for alder in GRUPPER:
            lagret = _les(_fil(virus, alder))
            mellomlager.lagre_svar(
                mappe,
                Utvalg(1, virus, SESONG, alder),
                lagret["svar"],
                datetime.fromisoformat(lagret["hentet"]),
            )
    return mappe


def _rå(virus: str, alder: str) -> dict[tuple[int, int], tuple[int, int]]:
    """(tester, positive) per uke rett fra det lagrede API-svaret."""
    svar = _les(_fil(virus, alder))["svar"]
    koder = svar["dimension"]["dateusedforstatistics"]["category"]["index"]
    koder = sorted(koder, key=koder.get) if isinstance(koder, dict) else koder
    mål = list(svar["dimension"]["MEASURE_TYPE"]["category"]["index"])
    steg = svar["size"][-1]
    ut = {}
    for i, kode in enumerate(koder):
        verdier = dict(zip(mål, svar["value"][i * steg : (i + 1) * steg], strict=True))
        år, uke = kode.split("-w")
        ut[(int(år), int(uke))] = (int(verdier["Tests"]), int(verdier["Detections"]))
    return ut


def test_api_svarene_er_fra_samme_fhi_oppdatering() -> None:
    for virus in VIRUS:
        oppdatert = {_les(_fil(virus, a))["svar"]["updated"] for a in GRUPPER}
        assert len(oppdatert) == 1
        assert next(iter(oppdatert)).startswith("2026-12-03T11:36")


@pytest.mark.parametrize("virus", VIRUS)
def test_summene_stemmer_med_api_svaret(
    virus: str, mappe: Path, fhi_mock: respx.MockRouter
) -> None:
    tjeneste = Tjeneste(Innstillinger(None, "claude-haiku-5-5", mappe))
    fordeling = tjeneste.aldersfordeling(virus, SESONG, NÅ)
    assert fordeling.periode == ((2026, 45), (2026, 46), (2026, 47), (2026, 48))
    assert [g.aldersgruppe for g in fordeling.grupper] == list(GRUPPER)
    for g in fordeling.grupper:
        rå = _rå(virus, g.aldersgruppe)
        tester = sum(rå[u][0] for u in fordeling.periode)
        positive = sum(rå[u][1] for u in fordeling.periode)
        assert (g.tester, g.positive) == (tester, positive)


def test_influensa_høyest_er_5_14_år(mappe: Path, fhi_mock: respx.MockRouter) -> None:
    fordeling = Tjeneste(
        Innstillinger(None, "claude-haiku-5-5", mappe)
    ).aldersfordeling("influensa", SESONG, NÅ)
    topp, bunn = høyest(fordeling.grupper), lavest(fordeling.grupper)
    assert topp is not None and bunn is not None
    assert (topp.aldersgruppe, formatering.andel(topp.andel)) == ("5-14", f"16,7{NB}%")
    assert (bunn.aldersgruppe, formatering.andel(bunn.andel)) == ("15-29", f"7,5{NB}%")
    assert fordeling.regelutslag == ()


def test_rsv_gir_r1_for_fem_grupper(mappe: Path, fhi_mock: respx.MockRouter) -> None:
    fordeling = Tjeneste(
        Innstillinger(None, "claude-haiku-5-5", mappe)
    ).aldersfordeling("rsv", SESONG, NÅ)
    assert [(g, u.regel) for g, u in fordeling.regelutslag] == [
        ("5-14", "R1"),
        ("15-29", "R1"),
        ("30-64", "R1"),
        ("65-79", "R1"),
        ("80+", "R1"),
    ]


# --- Siden (FR-1, FR-27, FR-33) ---


@pytest.fixture
def klient(mappe: Path, fhi_mock: respx.MockRouter) -> Iterator[TestClient]:
    innstillinger = Innstillinger(None, "claude-haiku-5-5", mappe)
    with TestClient(web.lag_app(lambda: innstillinger, klokke=lambda: NÅ)) as k:
        yield k


def _tekst(html: str) -> str:
    uten = re.sub(r"<script.*?</script>", " ", html, flags=re.DOTALL)
    tekst = unescape(re.sub(r"<[^>]+>", " ", uten.replace("<wbr>", ""))).replace(
        NB, " "
    )
    return re.sub(r"\s+", " ", tekst)


STI = "/aldersgrupper?virus=influensa&sesong=2026%2F2027"


def test_siden_har_tre_faner_og_hele_spørsmålet(klient: TestClient) -> None:
    html = klient.get(STI).text
    faner = re.search(r'<nav class="faner".*?</nav>', html, re.DOTALL)
    assert faner
    lenker = re.findall(r'<a href="([^"]+)"([^>]*)>([^<]+)</a>', faner[0])
    assert [(unescape(a), b, c) for a, b, c in lenker] == [
        (
            "/resultat?mal=1&virus=influensa&sesong=2026%2F2027&alder=alle",
            "",
            "Uke for uke",
        ),
        ("/sammenlign?virus=influensa&alder=alle", "", "Mot i fjor"),
        (
            "/aldersgrupper?virus=influensa&sesong=2026%2F2027",
            ' aria-current="page"',
            "Aldersgrupper",
        ),
    ]
    assert (
        '<h2 class="sporsmal">Sammenlign aldersgruppene for influensa i sesongen '
        "2026/2027</h2>" in html
    )
    # Sesong kan velges, aldersgruppe ikke (FR-33).
    assert 'id="sesong"' in html
    assert 'id="alder"' not in html


def test_nøkkeltall_og_du_ser_nå(klient: TestClient) -> None:
    tekst = _tekst(klient.get(STI).text)
    assert (
        "Du ser nå: Influensa, sesongen 2026/2027, alle seks aldersgrupper, uke 45–48"
        in tekst
    )
    assert "Perioden uke 45–48" in tekst
    assert "Høyest andel 16,7 % 5–14 år" in tekst
    assert "Lavest andel 7,5 % 15–29 år" in tekst


def test_tabellen_har_seks_grupper_og_fotnoten(klient: TestClient) -> None:
    html = klient.get(STI).text
    tbody = re.search(r"<tbody>(.*?)</tbody>", html, re.DOTALL)
    assert tbody
    rader = [
        _tekst(r).strip()
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", tbody[1], re.DOTALL)
    ]
    assert [r.split(" ", 2)[0] + " " + r.split(" ", 2)[1] for r in rader] == [
        "0–4 år",
        "5–14 år",
        "15–29 år",
        "30–64 år",
        "65–79 år",
        "80+ år",
    ]
    assert "Tester (sum)" in html
    assert (
        "Samme person kan være testet i flere uker, så tallet er ikke antall personer."
        in html
    )


def test_json_blokken_har_søylene(klient: TestClient) -> None:
    html = klient.get(STI).text
    blokk = re.search(
        r'<script type="application/json" id="aldersdata">(.*?)</script>',
        html,
        re.DOTALL,
    )
    assert blokk
    data = json.loads(blokk[1])
    assert data["grupper"][0] == "0–4 år"
    assert data["kort"][0] == "0–4"
    assert len(data["andel"]) == 6
    assert data["andelstekst"][1] == f"16,7{NB}%"
    assert data["topp"] == 1
    assert data["usikker"] == [False] * 6


def test_varselet_for_rsv_begynner_med_gruppa(klient: TestClient) -> None:
    tekst = _tekst(klient.get("/aldersgrupper?virus=rsv&sesong=2026%2F2027").text)
    assert "For tynt datagrunnlag" in tekst
    assert "80+ år: Utvalget har bare 4 positive prøver." in tekst


def test_forsiden_har_lenken_se_aldersgruppene(klient: TestClient) -> None:
    html = klient.get("/").text
    assert html.count("Se aldersgruppene") == 3
    assert 'href="/aldersgrupper?virus=rsv&amp;sesong=2026%2F2027"' in html


def test_resultat_med_mal_3_sendes_til_aldersgrupper(klient: TestClient) -> None:
    svar = klient.get(
        "/resultat?mal=3&virus=rsv&sesong=2026/2027&alder=alle", follow_redirects=False
    )
    assert svar.status_code == 303
    assert svar.headers["location"] == "/aldersgrupper?virus=rsv&sesong=2026%2F2027"


def test_uten_virus_sendes_brukeren_til_forsiden(klient: TestClient) -> None:
    svar = klient.get("/aldersgrupper", follow_redirects=False)
    assert svar.status_code == 303
    assert svar.headers["location"] == "/"


def test_ugyldig_sesong_gir_norsk_melding(klient: TestClient) -> None:
    tekst = _tekst(klient.get("/aldersgrupper?virus=rsv&sesong=1999/2000").text)
    assert "Velg en sesong:" in tekst


def test_hent_nyeste_for_mal_3_sender_tilbake_til_siden(
    klient: TestClient, fhi_mock: respx.MockRouter
) -> None:
    fhi_mock.post(FHI_URL.format("724/data")).respond(status_code=503)
    svar = klient.post(
        "/hent-nyeste",
        data={"mal": "3", "virus": "influensa", "sesong": SESONG, "alder": "alle"},
        follow_redirects=False,
    )
    assert svar.status_code == 303
    adresse = svar.headers["location"]
    assert adresse.startswith("/aldersgrupper?virus=influensa&sesong=2026%2F2027")
    # FHI svarte ikke, så de lagrede tallene vises merket «sist lagrede» (FR-8).
    assert "nyeste_feilet=" in adresse


def test_forklaringen_uten_nøkkel(klient: TestClient) -> None:
    svar = klient.get("/forklaring?mal=3&virus=rsv&sesong=2026/2027&alder=alle")
    assert svar.status_code == 200
    assert "krever en KI-nøkkel" in svar.text


def test_app_js_tegner_søyler_med_andelen_over(klient: TestClient) -> None:
    kode = (Path(web.__file__).parent / "static" / "app.js").read_text(encoding="utf-8")
    assert 'document.getElementById("aldersdata")' in kode
    assert 'type: "bar"' in kode
    assert "let etiketter = søyler.andelstekst;" in kode
    assert "ctx.fillText(etiketter[i], søyle.x, søyle.y - 4);" in kode
    # Samme størrelse for alle andelene, og «%» tas bort under 12 px.
    assert "if (størrelse < 12) {" in kode
    # Aldersgruppene deles i to linjer ved tankestreken når de ikke får plass.
    assert "return akse.todelt ? del(navn) : navn;" in kode
    # Usikker gruppe: åpen søyle og teksten «usikker» (FR-10, FR-33).
    assert "søyler.usikker[ctx.dataIndex] ? bakgrunn : linje" in kode
    assert "ctx.fillText(tekster.tekstUsikker" in kode


def test_en_gruppe_uten_tall_vises_ikke_og_siden_sier_det(
    tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    """Mangler tallene for én gruppe og FHI ikke svarer, vises de andre
    gruppene, og siden sier hvilken gruppe som mangler (FR-8, FR-33)."""
    mappe = tmp_path / "cache"
    for alder in GRUPPER[:-1]:
        lagret = _les(_fil("influensa", alder))
        mellomlager.lagre_svar(
            mappe,
            Utvalg(1, "influensa", SESONG, alder),
            lagret["svar"],
            datetime.fromisoformat(lagret["hentet"]),
        )
    fhi_mock.post(FHI_URL.format("724/data")).respond(status_code=503)
    innstillinger = Innstillinger(None, "claude-haiku-5-5", mappe)
    with TestClient(web.lag_app(lambda: innstillinger, klokke=lambda: NÅ)) as k:
        tekst = _tekst(k.get(STI).text)
    assert "5 av 6 aldersgrupper, uke 45–48" in tekst
    assert "Det finnes ingen tall for 80+ år, så den gruppa er ikke med." in tekst
    assert "0–4 år 9,4 %" in tekst


def test_lenkene_under_kortene_renner_ikke_ut_over_seksjonen_under() -> None:
    """Hvert punkt på forsiden er en kolonne der kortet fyller plassen og
    lenkene står under. Med `height: 100%` på kortet rant lenkene ut og la seg
    oppå «Hvorfor ikke bare spørre en chatbot?» (Irenes beslutning 10.12.2026).
    At ingenting overlapper, er sjekket i nettleseren på skjermbildene i
    `docs/skjermbilder/2026-12-10-forside/`."""
    css = (Path(web.__file__).parent / "static" / "style.css").read_text("utf-8")
    li = re.search(r"\.viruskort > li \{(.*?)\}", css, re.DOTALL)
    assert li and "display: flex;" in li[1] and "flex-direction: column;" in li[1]
    kort = re.search(r"\n\.kort \{(.*?)\}", css, re.DOTALL)
    assert kort and "flex: 1 1 auto;" in kort[1]
    assert "height: 100%" not in kort[1]
    # Teksten i seksjonen er ikke endret, og den står etter kortene.
    mal = (Path(web.__file__).parent / "templates" / "forside.html").read_text("utf-8")
    assert mal.index('class="viruskort"') < mal.index('class="om-appen"')
    assert "Hvorfor ikke bare spørre en chatbot?" in mal
