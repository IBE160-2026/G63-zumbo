"""Tester for stilen og de faste tekstene på siden (story 3.7).

Kontrasten regnes ut fra CSS-variablene i `style.css` etter WCAG 2.1 (NFR-4).
Andre tester sjekker fokusmarkering (NFR-5), mobil (NFR-11), at alle skjemafelt
har `<label>`, skriftene og tekstene Irene valgte 24.11.2026, og FR-26.
"""

import json
import re
from collections.abc import Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest
import respx
from fastapi.testclient import TestClient

from backend import mellomlager, web
from backend.config import Innstillinger
from backend.domene import Utvalg

FIXTURES = Path(__file__).parent / "fixtures"
DATA_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/724/data"
DIMENSJON_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/724/dimension"
STATIC = Path(web.__file__).parent / "static"
TEMPLATES = Path(web.__file__).parent / "templates"
CSS = (STATIC / "style.css").read_text(encoding="utf-8")
APP_JS = (STATIC / "app.js").read_text(encoding="utf-8")
NÅ = datetime(2026, 11, 24, 12, 0, tzinfo=UTC)
HENTET = datetime(2026, 11, 24, 10, 5, tzinfo=UTC)
UTVALG = Utvalg(1, "influensa", "2025/2026", "alle")
STI = "/resultat?mal=1&virus=influensa&sesong=2025/2026&alder=alle"
DATA = "fhi/724-influensa-2025-2026-alle-nonstl.json"

AVSENDER = (
    "Laget av en student ved Høgskolen i Molde, med tall fra FHI. "
    "Dette er ikke en tjeneste fra FHI."
)
JUSTERING = "Tallene for den siste uka kan bli justert når flere prøvesvar kommer inn."
CHATBOT_TITTEL = "Hvorfor ikke bare spørre en chatbot?"
CHATBOT_TEKST = (
    "En chatbot kan finne på tall eller bruke gamle tall, og den sier sjelden "
    "hvor tallene kommer fra. Denne appen henter tallene direkte fra "
    "Folkehelseinstituttet, viser når de ble hentet, og sier fra når det er for "
    "lite data til å konkludere. KI brukes bare til å forklare tallene med enkle "
    "ord, aldri til å lage dem."
)


def _svar(navn: str) -> dict[str, Any]:
    return json.loads((FIXTURES / navn).read_text(encoding="utf-8"))["svar"]


# --- Fargene og kontrasten (NFR-4) ---


def _rot() -> str:
    treff = re.search(r":root\s*\{(.*?)\}", CSS, re.DOTALL)
    assert treff, "style.css mangler :root"
    return treff[1]


def variabler() -> dict[str, str]:
    """Alle CSS-variabler i :root, med `var(--x)` slått opp."""
    rå = dict(re.findall(r"(--[a-z-]+)\s*:\s*([^;]+);", _rot()))
    verdier: dict[str, str] = {}
    for navn, verdi in rå.items():
        while m := re.fullmatch(r"var\((--[a-z-]+)\)", verdi.strip()):
            verdi = rå[m[1]]
        verdier[navn] = verdi.strip()
    return verdier


def luminans(farge: str) -> float:
    """Relativ luminans etter WCAG 2.1."""
    assert re.fullmatch(r"#[0-9A-Fa-f]{6}", farge), farge
    kanaler = [int(farge[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (
        k / 12.92 if k <= 0.04045 else ((k + 0.055) / 1.055) ** 2.4 for k in kanaler
    )
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def kontrast(a: str, b: str) -> float:
    lys, mørk = sorted((luminans(a), luminans(b)), reverse=True)
    return (lys + 0.05) / (mørk + 0.05)


@pytest.mark.parametrize(
    ("forgrunn", "bakgrunn", "forventet"),
    [
        ("--tekst", "--bakgrunn", 15.91),
        ("--hovedfarge", "--bakgrunn", 5.63),
        ("--varselfarge", "--bakgrunn", 4.50),
        ("--tekst", "--varselbakgrunn", 11.44),
        ("--varsellenke", "--varselbakgrunn", 7.58),
        ("--varselfarge", "--varselbakgrunn", 3.24),
        ("--hovedfarge", "--varselbakgrunn", 4.05),
    ],
)
def test_kontrastberegningen(forgrunn: str, bakgrunn: str, forventet: float) -> None:
    """`kontrast` gir riktig verdi for fargene i appens `style.css`.

    De forventede verdiene er regnet ut på forhånd med formelen i WCAG 2.1,
    uavhengig av `kontrast`, for fargene slik de står i stilen 2.12.2026.
    Testen feiler hvis en farge i stilen endres, eller hvis `luminans` eller
    `kontrast` regner feil. `test_kontrasten_holder_grensene` sjekker bare at
    grensen holder, og ville ikke merket en feil som gir for høy kontrast.
    """
    v = variabler()
    assert kontrast(v[forgrunn], v[bakgrunn]) == pytest.approx(forventet, abs=0.01)


def test_fargene_er_fhis_palett() -> None:
    v = variabler()
    assert v["--hovedfarge"].upper() == "#386E84"
    assert v["--varselfarge"].upper() == "#D14641"
    assert v["--bakgrunn"].upper() == "#FFFFFF"
    assert v["--tekst"].upper() == "#222222"
    assert v["--varselbakgrunn"].upper() == "#FBD1CD"  # Rød 3
    assert v["--varsellenke"].upper() == "#393C61"  # Blå 1


@pytest.mark.parametrize(
    ("forgrunn", "bakgrunn", "grense"),
    [
        ("--tekst", "--bakgrunn", 4.5),  # vanlig tekst
        ("--hovedfarge", "--bakgrunn", 4.5),  # lenker og fokusmarkering
        ("--knappetekst", "--hovedfarge", 4.5),  # tekst på knappen
        ("--varselfarge", "--bakgrunn", 4.5),  # ikonet og rammen i varselet
        ("--graf-tekst", "--graf-bakgrunn", 4.5),  # akser og etiketter i grafen
        ("--graf-linje", "--graf-bakgrunn", 3.0),  # linje og punkter i grafen
        ("--graf-topp", "--graf-bakgrunn", 3.0),  # toppuka i grafen (FR-9)
        ("--tekst", "--varselbakgrunn", 4.5),  # tekst i varselet
        ("--varsellenke", "--varselbakgrunn", 4.5),  # lenken i varselet
        ("--varselfarge", "--varselbakgrunn", 3.0),  # ikonet i varselet
    ],
)
def test_kontrasten_holder_grensene(
    forgrunn: str, bakgrunn: str, grense: float
) -> None:
    v = variabler()
    assert kontrast(v[forgrunn], v[bakgrunn]) >= grense


def test_farger_står_bare_som_variabler_i_root() -> None:
    """Alle farger i stilen kommer fra variablene, så testene over dekker dem."""
    utenfor = CSS.replace(_rot(), "")
    assert not re.findall(r"#[0-9A-Fa-f]{3,8}\b|rgba?\(|hsla?\(", utenfor)


def test_app_js_leser_graffargene_og_skriften_fra_variablene() -> None:
    lest = re.findall(r'farge\("(--[a-z-]+)"\)', APP_JS)
    assert {"--graf-linje", "--graf-bakgrunn", "--graf-tekst", "--graf-topp"} <= set(
        lest
    )
    v = variabler()
    for navn in lest:
        assert navn in v, navn


# --- Fokusmarkering (NFR-5) og mobil (NFR-11) ---


def test_synlig_fokusmarkering_på_alt_som_kan_nås_med_tab() -> None:
    uten_kommentarer = re.sub(r"/\*.*?\*/", "", CSS, flags=re.DOTALL)
    regel = re.search(r"([^{}]*:focus-visible[^{}]*)\{([^}]*)\}", uten_kommentarer)
    assert regel
    velgere = {v.strip() for v in regel[1].split(",")}
    for element in ("a", "button", "select", "summary", "[tabindex]"):
        assert f"{element}:focus-visible" in velgere
    assert re.search(r"outline:\s*3px solid var\(--hovedfarge\)", regel[2])
    assert "outline: none" not in CSS
    assert "outline: 0" not in CSS


def _blokk(velger: str) -> str:
    treff = re.search(rf"(?m)^{re.escape(velger)}\s*\{{([^}}]*)\}}", CSS)
    assert treff, velger
    return treff[1]


def test_smal_skjerm_uten_vannrett_rulling() -> None:
    assert "overflow-x: auto" in _blokk(".tabellboks")
    assert "max-width: 100%" in CSS.split("select,\nbutton {")[1].split("}")[0]
    assert "box-sizing: border-box" in CSS


def test_lange_ord_deles_med_bindestrek_ikke_midt_i() -> None:
    """Irenes beslutning 3.12.2026 (funn 4a, løsning A): orddeling etter
    norske regler, ikke `overflow-wrap: break-word`, som delte ord som
    «luftveisvir-us» med 200 % tekst."""
    body = _blokk("body")
    assert "hyphens: auto" in body
    assert "-webkit-hyphens: auto" in body
    assert "overflow-wrap" not in CSS
    assert "word-break" not in CSS
    base = (TEMPLATES / "base.html").read_text(encoding="utf-8")
    assert '<html lang="nb">' in base


def test_hint_når_tabellen_kan_rulles_sidelengs() -> None:
    """Irenes beslutning 3.12.2026 (funn 4b, løsning A). Hintet er skjult i
    malen, og app.js viser det bare når tabellen er bredere enn boksen."""
    mal = (TEMPLATES / "resultat.html").read_text(encoding="utf-8")
    hint = re.search(r'<p class="rullehint" hidden>(.*?)</p>', mal)
    assert hint
    assert hint[1].startswith("Rull sidelengs i tabellen for å se alle kolonnene")
    assert mal.index('class="rullehint"') < mal.index('class="tabellboks"')
    kode = (STATIC / "app.js").read_text(encoding="utf-8")
    assert 'document.querySelector(".rullehint")' in kode
    assert "hint.hidden = boks.scrollWidth - boks.clientWidth <= 1;" in kode
    assert "font-size: 0.9rem" in _blokk(".rullehint")


# --- Skriftene ---


def test_skriftene_ligger_lokalt_med_lisens() -> None:
    filer = re.findall(r'url\("fonts/([^"]+)"\)', CSS)
    assert sorted(filer) == ["fraunces.woff2", "poppins-400.woff2", "poppins-600.woff2"]
    for fil in filer:
        assert (STATIC / "fonts" / fil).read_bytes()[:4] == b"wOF2"
    for lisens in ("OFL-fraunces.txt", "OFL-poppins.txt"):
        tekst = (STATIC / "fonts" / lisens).read_text(encoding="utf-8")
        assert "SIL Open Font License, Version 1.1" in tekst
    alt = CSS + "".join(p.read_text(encoding="utf-8") for p in TEMPLATES.iterdir())
    assert "googleapis" not in alt
    assert "gstatic" not in alt


def test_overskrifter_i_fraunces_og_tekst_i_poppins() -> None:
    overskrift = _blokk("h1,\nh2")
    assert "var(--skrift-overskrift)" in overskrift
    assert 'font-variation-settings: "SOFT" 100, "WONK" 0' in overskrift
    assert "font-weight: 700" in overskrift
    assert "var(--skrift-tekst)" in _blokk("body")
    v = variabler()
    assert v["--skrift-overskrift"].startswith('"Fraunces"')
    assert v["--skrift-tekst"].startswith('"Poppins"')


# --- Siden ---


@pytest.fixture
def klient(tmp_path: Path) -> Iterator[TestClient]:
    mappe = tmp_path / "cache"
    mellomlager.lagre_svar(mappe, UTVALG, _svar(DATA), HENTET)
    with respx.mock(assert_all_called=False) as router:
        router.get(DIMENSJON_URL).respond(json=_svar("fhi/724-dimensjoner.json"))
        router.post(DATA_URL).respond(json=_svar(DATA))
        innstillinger = Innstillinger(None, "modell", mappe)
        app = web.lag_app(lambda: innstillinger, klokke=lambda: NÅ)
        with TestClient(app) as testklient:
            yield testklient


@pytest.mark.parametrize("sti", [STI, "/resultat?virus=influensa&alder=ukjent"])
def test_alle_skjemafelt_har_label(klient: TestClient, sti: str) -> None:
    # Skjulte felt (mal, virus og skjemaet for «Hent nyeste tall nå») vises
    # ikke og trenger ingen label. Bare sesong og aldersgruppe er synlige.
    html = re.sub(r'<input\b[^>]*\btype="hidden"[^>]*>', "", klient.get(sti).text)
    felt = re.findall(r"<(?:select|input|textarea)\b[^>]*\bid=\"([^\"]+)\"", html)
    alle_felt = re.findall(r"<(?:select|input|textarea)\b", html)
    assert len(felt) == len(alle_felt) == 2
    etiketter = re.findall(r'<label for="([^"]+)">[^<]+</label>', html)
    assert sorted(felt) == sorted(etiketter)


def test_skriftfilene_serveres(klient: TestClient) -> None:
    svar = klient.get("/static/fonts/fraunces.woff2")
    assert svar.status_code == 200
    assert svar.content[:4] == b"wOF2"


def _tekst(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html))


def test_avsenderlinjen_og_ingen_logo(klient: TestClient) -> None:
    for sti in ("/", STI):
        html = klient.get(sti).text
        bunn = re.search(r'<footer class="avsender">(.*?)</footer>', html, re.DOTALL)
        assert bunn and _tekst(bunn[1]).strip() == AVSENDER
        assert "<img" not in html


def test_justering_står_rett_under_hentetidspunktet(klient: TestClient) -> None:
    html = klient.get(STI).text
    kilde = html.index('<p class="kilde">')
    justering = html.index(f'<p class="justering">{JUSTERING}</p>')
    assert "Hentet 24.11.2026 kl. 11:05." in html[kilde:justering]
    assert html[kilde:justering].count("<p") == 1


def test_justering_vises_ikke_uten_tall(klient: TestClient) -> None:
    assert JUSTERING not in klient.get("/resultat?alder=ukjent").text


def test_varselets_overskrift_er_uendret() -> None:
    mal = (TEMPLATES / "resultat.html").read_text(encoding="utf-8")
    assert "</span> For tynt datagrunnlag</h2>" in mal


def test_chatbotteksten_står_nederst_på_forsiden(klient: TestClient) -> None:
    """FR-26 (Irenes beslutning 24.11.2026), på forsiden fra 25.11.2026 (FR-27)."""
    html = klient.get("/").text
    del_ = re.search(r'<section class="om-appen"(.*?)</section>', html, re.DOTALL)
    assert del_
    assert f'<h2 id="chatbottittel">{CHATBOT_TITTEL}</h2>' in del_[1]
    assert f"<p>{CHATBOT_TEKST}</p>" in del_[1]
    # Siste del av innholdet, under viruskortene og over avsenderlinjen.
    assert html.index('<ul class="viruskort">') < html.index(
        '<section class="om-appen"'
    )
    etter = html[html.index('<section class="om-appen"') :]
    assert "<section" not in etter[1:]
    assert etter.index("</main>") < etter.index('<footer class="avsender">')


def test_chatbotteksten_står_ikke_på_resultatsiden(klient: TestClient) -> None:
    html = klient.get(STI).text
    assert CHATBOT_TITTEL not in html
    assert 'class="om-appen"' not in html


def test_kortene_står_i_rutenett_og_er_én_lenke() -> None:
    """Tre kolonner på brede skjermer, én ved 360 piksler (FR-27, NFR-11).

    `minmax(14rem, 1fr)` gir tre kolonner i `max-width: 60rem` og bare én
    kolonne når siden er 360 piksler bred (328 piksler innhold). Med
    `min(14rem, 100%)` er et kort aldri bredere enn skjermen, også med 200 %
    tekst, der 14rem er 448 piksler (Irenes beslutning 3.12.2026, funn 4a).
    """
    rutenett = _blokk(".viruskort")
    assert "display: grid" in rutenett
    assert "repeat(auto-fit, minmax(min(14rem, 100%), 1fr))" in rutenett
    kort = _blokk(".kort")
    assert "display: block" in kort
    assert "border: 2px solid var(--hovedfarge)" in kort


def test_varselet_er_rosa_med_ramme_og_ikon_i_rød_1() -> None:
    """Irenes beslutning 24.11.2026 (FR-19)."""
    varsel = _blokk(".varsel")
    assert "background: var(--varselbakgrunn)" in varsel
    assert "border: 2px solid var(--varselfarge)" in varsel
    assert "color: var(--varselfarge)" in _blokk(".varselikon")
    # Hovedfargen har for lav kontrast mot rosa, så lenken har Blå 1
    # (Irenes beslutning 24.11.2026) og er understreket.
    v = variabler()
    assert kontrast(v["--hovedfarge"], v["--varselbakgrunn"]) < 4.5
    lenke = _blokk(".varsel a")
    assert "color: var(--varsellenke)" in lenke
    assert "text-decoration: underline" in lenke


def test_markert_rad_er_ikke_bare_farge() -> None:
    markert = _blokk("tbody tr.markert th,\ntbody tr.markert td")
    assert "font-weight: 600" in markert
    assert "border-top: 2px solid" in markert
    assert "border-bottom: 2px solid" in markert
