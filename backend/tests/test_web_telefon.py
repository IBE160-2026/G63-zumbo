"""Tester for brukeropplevelsen på telefon (mal 1, Irenes beslutning 7.12.2026).

Fanene (FR-1), nøkkeltallene (FR-30), toppuka i grafen (FR-9), R6 i varselet
(FR-29), «Du ser nå» og teksten ved knappen (FR-32), den korte tabellen på
smal skjerm (FR-11) og lenken for å åpne siden på telefonen (FR-31).

FHI mockes med `respx`, cachen ligger i `tmp_path`, og klokka er fast. Ingen
test når nettet. Det som skjer i nettleseren (`app.js`), testes bare ved at
HTML-en og koden har det `app.js` trenger. Det er sjekket for hånd i
skjermbildene.
"""

import json
import re
from collections.abc import Iterator
from datetime import UTC, datetime
from html import unescape
from pathlib import Path
from typing import Any

import pytest
import respx
from fastapi.testclient import TestClient

from backend import formatering, mellomlager, web
from backend.config import Innstillinger
from backend.domene import Dataserie, Uke, Utvalg

FIXTURES = Path(__file__).parent / "fixtures"
STATIC = Path(web.__file__).parent / "static"
DATA_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/724/data"
DIMENSJON_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/724/dimension"
NÅ = datetime(2026, 11, 24, 12, 0, tzinfo=UTC)
HENTET = datetime(2026, 11, 24, 10, 5, tzinfo=UTC)
UTVALG = Utvalg(1, "influensa", "2025/2026", "alle")
STI = "/resultat?mal=1&virus=influensa&sesong=2025/2026&alder=alle"
NB = " "


def _svar(navn: str) -> dict[str, Any]:
    return json.loads((FIXTURES / navn).read_text(encoding="utf-8"))["svar"]


DIMENSJONER = _svar("fhi/724-dimensjoner.json")
DATA = _svar("fhi/724-influensa-2025-2026-alle-nonstl.json")
R6 = _svar("konstruert/724-r6-29-tester.json")
UTEN_R6 = _svar("konstruert/724-r6-30-tester.json")


@pytest.fixture
def fhi_mock() -> Iterator[respx.MockRouter]:
    with respx.mock(assert_all_called=False) as router:
        router.get(DIMENSJON_URL, name="dimensjoner").respond(json=DIMENSJONER)
        router.post(DATA_URL, name="data").respond(json=DATA)
        yield router


@pytest.fixture
def mappe(tmp_path: Path) -> Path:
    return tmp_path / "cache"


@pytest.fixture
def klient(mappe: Path, fhi_mock: respx.MockRouter) -> Iterator[TestClient]:
    innstillinger = Innstillinger(None, "modell", mappe)
    app = web.lag_app(lambda: innstillinger, klokke=lambda: NÅ)
    with TestClient(app) as testklient:
        yield testklient


def _side(klient: TestClient, mappe: Path, svar: dict[str, Any] = DATA) -> str:
    mellomlager.lagre_svar(mappe, UTVALG, svar, HENTET)
    return klient.get(STI).text


def _tekst(html: str) -> str:
    """Synlig tekst uten tagger, med vanlige mellomrom."""
    uten = re.sub(r"<script.*?</script>", " ", html, flags=re.DOTALL)
    uten = uten.replace("<wbr>", "")
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", uten))).replace(NB, " ")


def _blokk(html: str, klasse: str) -> str:
    treff = re.search(
        rf'<(\w+) class="{klasse}"[^>]*>(.*?)</\1>', html, flags=re.DOTALL
    )
    assert treff, f"fant ikke .{klasse}"
    return treff[0]


def _serie(sesong: str, *tall: tuple[int | None, int | None]) -> Dataserie:
    år = int(sesong[:4])
    utvalg = Utvalg(1, "influensa", sesong, "alle")
    return Dataserie(
        utvalg, tuple(Uke(år, 40 + i, t, p) for i, (t, p) in enumerate(tall))
    )


# --- Fanene og spørsmålet (FR-1) ---


def test_fanen_uke_for_uke_er_valgt_og_mot_i_fjor_er_nummer_to(
    klient: TestClient, mappe: Path
) -> None:
    html = _side(klient, mappe)
    faner = _blokk(html, "faner")
    assert 'aria-label="Spørsmål"' in html
    lenker = re.findall(r'<a href="([^"]+)"([^>]*)>([^<]+)</a>', faner)
    assert [(unescape(a), b, c) for a, b, c in lenker] == [
        (
            "/resultat?mal=1&virus=influensa&sesong=2025%2F2026&alder=alle",
            ' aria-current="page"',
            "Uke for uke",
        ),
        # «Mot i fjor» er fane nummer to, uten sesong (FR-1, FR-23).
        ("/sammenlign?virus=influensa&alder=alle", "", "Mot i fjor"),
        # «Aldersgrupper» er fane nummer tre, med sesongen (FR-1, FR-33).
        ("/aldersgrupper?virus=influensa&sesong=2025%2F2026", "", "Aldersgrupper"),
    ]


def test_fanen_tar_med_valgt_aldersgruppe(klient: TestClient, mappe: Path) -> None:
    utvalg = Utvalg(1, "influensa", "2025/2026", "0-4")
    mellomlager.lagre_svar(mappe, utvalg, DATA, HENTET)
    html = klient.get("/resultat?mal=1&virus=influensa&sesong=2025/2026&alder=0-4").text
    assert "alder=0-4" in _blokk(html, "faner")


def test_hele_spørsmålet_står_under_fanene(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe)
    assert (
        '<h2 class="sporsmal">Vis andel positive tester for influensa i sesongen '
        "2025/2026</h2>"
    ) in html
    assert html.index('class="faner"') < html.index('class="sporsmal"')
    assert html.index('class="sporsmal"') < html.index('class="skjema"')


def test_ingen_faner_ved_ukjent_virus(klient: TestClient) -> None:
    html = klient.get("/resultat?mal=1&virus=ukjent&sesong=2025/2026").text
    assert 'class="faner"' not in html
    assert 'class="sporsmal"' not in html


@pytest.mark.parametrize(
    ("virus", "forventet"),
    [
        ("influensa", "for influensa i"),
        ("rsv", "for RSV i"),
        ("sars-cov-2", "for SARS-CoV-2 i"),
    ],
)
def test_spørsmålet_skriver_virusnavnet_riktig(virus: str, forventet: str) -> None:
    tekst = formatering.spørsmål(Utvalg(1, virus, "2025/2026", "alle"))
    assert forventet in tekst
    assert tekst.startswith("Vis andel positive tester")


# --- «Du ser nå» og teksten ved knappen (FR-32, funn 1 B og C) ---


def test_du_ser_nå_rett_under_skjemaet(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe)
    assert (
        _tekst(_blokk(html, "du-ser-naa")).strip()
        == "Du ser nå: Influensa, sesongen 2025/2026, alle aldersgrupper"
    )
    # Rett etter skjemaet: ingen andre tagger mellom.
    slutt = html.index("</form>") + len("</form>")
    assert html[slutt : html.index('<p class="du-ser-naa"')].strip() == ""


def test_teksten_ved_knappen_er_tom_til_valget_endres(
    klient: TestClient, mappe: Path
) -> None:
    html = _side(klient, mappe)
    felt = re.search(r'<p class="valg-endret"([^>]*)></p>', html)
    assert felt, "feltet skal stå tomt i HTML-en"
    assert 'aria-live="polite"' in felt[1]
    assert (
        'data-tekst="Du har endret valget. Trykk «Vis tallene» for å se de nye '
        'tallene."' in felt[1]
    )
    # Feltet står i skjemaet, rett etter knappen.
    skjema = html[html.index('<form method="get"') : html.index("</form>")]
    assert skjema.index("Vis tallene</button>") < skjema.index('class="valg-endret"')


def test_ingen_du_ser_nå_ved_ugyldig_utvalg(klient: TestClient) -> None:
    html = klient.get("/resultat?mal=1&virus=influensa&sesong=1999/2000").text
    assert 'class="du-ser-naa"' not in html


def test_app_js_sier_fra_når_valget_er_endret() -> None:
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert ".valg-endret" in kode
    assert "defaultSelected" in kode
    assert "melding.dataset.tekst" in kode


# --- Nøkkeltall (FR-30) ---


def test_nøkkeltall_over_grafen(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe)
    blokk = _tekst(_blokk(html, "nokkeltall"))
    # Fasiten for utvalg 2 i testsettet: toppen er 28,8 % i uke 51.
    assert "Høyeste 28,8 % i uke 51" in blokk
    assert "Høyeste så langt" not in blokk
    assert "Siste uke med tall 0,8 % i uke 20" in blokk
    assert "Fra uka før (uke 19) ned 0,2 prosentpoeng (0,8 % mot 1,0 %)" in blokk
    assert "Fra 4 uker før (uke 16) ned 0,2 prosentpoeng (0,8 % mot 1,0 %)" in blokk
    assert "usikker" not in blokk
    # Over grafen og under varselet.
    assert html.index('class="nokkeltall"') < html.index('class="graf"')


def test_nøkkeltall_med_usikker_toppuke_og_r6(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe, R6)
    blokk = _tekst(_blokk(html, "nokkeltall"))
    assert "34,5 % i uke 49, usikker uke" in blokk
    varsel = _tekst(_blokk(html, "varsel"))
    assert (
        "Uka med høyest andel, uke 49, er usikker fordi den har bare 29 tester."
        in varsel
    )
    assert html.index('class="varsel"') < html.index('class="nokkeltall"')


def test_ingen_r6_når_toppuka_har_30_tester(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe, UTEN_R6)
    assert "Uka med høyest andel" not in html
    assert "usikker uke" not in _tekst(_blokk(html, "nokkeltall"))


def test_høyeste_så_langt_i_sesongen_som_pågår() -> None:
    serie = _serie("2026/2027", (100, 10), (100, 20), (100, 15))
    tall = web.nøkkeltall(serie)
    assert tall is not None
    assert tall.høyeste == "Høyeste så langt"
    assert tall.topp == serie.uker[1]
    assert tall.siste == serie.uker[2]
    assert tall.forrige == serie.uker[1]
    assert tall.fire_før is None


def test_ingen_nøkkeltall_uten_andel() -> None:
    assert web.nøkkeltall(_serie("2026/2027", (None, None), (0, 0))) is None


@pytest.mark.parametrize(
    ("fra", "til", "forventet"),
    [
        ((100, 10), (100, 12), f"opp 2,0{NB}prosentpoeng (12,0{NB}% mot 10,0{NB}%)"),
        (
            (1000, 123),
            (1000, 119),
            f"ned 0,4{NB}prosentpoeng (11,9{NB}% mot 12,3{NB}%)",
        ),
        ((100, 10), (1000, 100), f"uendret (10,0{NB}% mot 10,0{NB}%)"),
        # Regnes av de avrundede andelene, så tallet stemmer med tabellen:
        # 10,05 % vises som 10,1 %, og 10,0 % som 10,0 %.
        (
            (10000, 1005),
            (100, 10),
            f"ned 0,1{NB}prosentpoeng (10,0{NB}% mot 10,1{NB}%)",
        ),
        ((None, None), (100, 10), "kan ikke regnes ut"),
        ((0, 0), (100, 10), "kan ikke regnes ut"),
    ],
)
def test_endring(
    fra: tuple[int | None, int | None], til: tuple[int, int], forventet: str
) -> None:
    assert formatering.endring(Uke(2025, 40, *fra), Uke(2025, 41, *til)) == forventet


def test_endring_fra_uke_uten_andel_vises_som_kan_ikke_regnes_ut(
    klient: TestClient, mappe: Path
) -> None:
    serie = _serie("2025/2026", (100, 10), (None, None), (100, 12))
    tall = web.nøkkeltall(serie)
    assert tall is not None
    assert formatering.endring(tall.forrige, tall.siste) == "kan ikke regnes ut"


# --- Toppuka i grafen (FR-9) ---


def test_grafdata_har_toppuka_og_etiketten() -> None:
    # Serien slutter i uke 42, før sesongen er over, så det står «så langt».
    serie = _serie("2026/2027", (100, 10), (2, 1), (100, 20))
    data = web.grafdata(serie)
    assert data["topp"] == 1
    assert data["topp_tekst"] == f"Høyeste så langt: 50,0{NB}%"


def test_grafdata_uten_andel_har_ingen_toppuke() -> None:
    data = web.grafdata(_serie("2025/2026", (None, None)))
    assert data["topp"] is None
    assert data["topp_tekst"] is None


def test_app_js_markerer_toppuka_med_form_farge_og_etikett() -> None:
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert '(erTopp(ctx) ? "triangle" : "circle")' in kode
    assert 'farge("--graf-topp")' in kode
    assert "graf.topp_tekst" in kode
    assert "fillText(graf.topp_tekst" in kode


def test_app_js_større_tekst_og_færre_ukeetiketter_på_smal_skjerm() -> None:
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert "return smal ? 6 : 12;" in kode
    assert "maxTicksLimit: ukeetiketter" in kode
    assert "onResize" in kode
    css = (STATIC / "style.css").read_text(encoding="utf-8")
    assert re.search(
        r"@media \(max-width: 40em\) \{\s*\.grafboks \{\s*height: 24rem;", css
    )


# --- Tabellen på smal skjerm (FR-11) ---


def test_alle_ukene_står_i_html_uten_javascript(
    klient: TestClient, mappe: Path
) -> None:
    html = _side(klient, mappe)
    rader = re.findall(r"<tr data-indeks=\"\d+\"([^>]*)>", html)
    assert len(rader) == 33
    assert all("hidden" not in r for r in rader)
    panel = _blokk(html, "alle-uker")
    assert panel.startswith('<p class="alle-uker" hidden>')
    assert ">Vis alle ukene</button>" in panel
    assert 'aria-expanded="false"' in panel


def test_app_js_viser_de_siste_8_ukene_på_smal_skjerm() -> None:
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert "const ANTALL = 8;" in kode
    assert 'window.matchMedia("(max-width: 40em)")' in kode
    # Peker brukeren på en skjult uke i grafen, vises alle ukene.
    assert 'new CustomEvent("vis-uke")' in kode
    assert 'boks.addEventListener("vis-uke"' in kode


# --- Åpne siden på telefonen (FR-31) ---


def test_delelenken_peker_på_samme_utvalg(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe)
    blokk = _blokk(html, "delelenke")
    adresse = (
        "http://testserver/resultat?mal=1&virus=influensa&sesong=2025%2F2026&alder=alle"
    )
    assert f'href="{adresse.replace("&", "&amp;")}"' in blokk
    assert f'data-lenke="{adresse.replace("&", "&amp;")}"' in blokk
    # Knappen er skjult til app.js vet at nettleseren kan dele eller kopiere.
    assert re.search(r'<button type="button" class="del-knapp" hidden', blokk)
    assert "virker bare på maskinen" not in blokk


def test_delelenken_har_merknad_på_localhost(mappe: Path, fhi_mock: Any) -> None:
    innstillinger = Innstillinger(None, "modell", mappe)
    app = web.lag_app(lambda: innstillinger, klokke=lambda: NÅ)
    mellomlager.lagre_svar(mappe, UTVALG, DATA, HENTET)
    with TestClient(app, base_url="http://127.0.0.1:8000") as lokal:
        html = lokal.get(STI).text
    blokk = _tekst(_blokk(html, "delelenke"))
    assert "http://127.0.0.1:8000/resultat" in blokk
    assert "Denne lenken virker bare på maskinen appen kjører på." in blokk


def test_ingen_delelenke_uten_tall(klient: TestClient) -> None:
    html = klient.get("/resultat?mal=1&virus=influensa&sesong=1999/2000").text
    assert 'class="delelenke"' not in html


def test_adressen_kan_brytes_foran_spørsmålstegn_og_og_tegn() -> None:
    tekst = str(web.med_brytepunkter("http://x/resultat?a=1&b=<2>"))
    assert tekst == (
        "http://<wbr>x/<wbr>resultat<wbr>?a=<wbr>1<wbr>&amp;b=<wbr>&lt;2&gt;"
    )


def test_app_js_deler_eller_kopierer_lenken() -> None:
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert "navigator.share" in kode
    assert "navigator.clipboard" in kode
    assert "knapp.hidden = false;" in kode


@pytest.mark.parametrize(
    ("vert", "lokal"),
    [
        ("localhost", True),
        ("127.0.0.1", True),
        ("127.0.1.1", True),
        ("::1", True),
        ("[::1]", True),
        ("0.0.0.0", True),
        (None, True),
        ("192.168.1.10", False),
        ("testserver", False),
        ("fhi-helsedata.vercel.app", False),
    ],
)
def test_er_lokal(vert: str | None, lokal: bool) -> None:
    assert web.er_lokal(vert) is lokal


def test_toppuke_ved_lik_avrundet_andel_er_den_med_høyest_uavrundet() -> None:
    # 20,76 % og 20,84 % vises begge som «20,8 %». Toppuka er den siste.
    serie = _serie("2025/2026", (10000, 2076), (10000, 2084))
    assert serie.toppuke == serie.uker[1]


def test_meldingsfeltene_skjules_ikke_med_display_none() -> None:
    """Feltene med aria-live må stå i siden også når de er tomme, ellers leser
    ikke alle skjermlesere teksten når den kommer."""
    css = (STATIC / "style.css").read_text(encoding="utf-8")
    for klasse in (".valg-endret:empty", ".delestatus:empty"):
        blokk = css[css.index(klasse) : css.index("}", css.index(klasse))]
        assert "display: none" not in blokk


def test_knappen_vis_alle_ukene_styrer_radene(klient: TestClient, mappe: Path) -> None:
    html = _side(klient, mappe)
    assert 'aria-controls="tabell"' in html
    assert '<table id="tabell">' in html


def test_app_js_kopierer_også_på_http_og_ved_feil_i_delingen() -> None:
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert 'document.execCommand("copy")' in kode
    assert 'feil.name !== "AbortError"' in kode
