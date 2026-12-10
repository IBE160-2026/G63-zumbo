"""Tester for mal 2: denne sesongen mot forrige (story 8.1 og 8.2, FR-23, FR-24).

Tallene kommer fra de lagrede API-svarene i testsettet (RSV 2025/2026 og
2026/2027, hentet 1.12.2026) og sammenlignes med Irenes fasit i
`fixtures/testsett/`. Sesonglisten kommer fra den lagrede dimensjonslisten.
FHI mockes med `respx`, cachen ligger i `tmp_path`, og klokka står like etter
hentingen, så de lagrede svarene er ferske. Claude er en falsk klient. Ingen
test når nettet.
"""

import json
import re
from collections.abc import Iterator
from datetime import datetime, timedelta
from html import unescape
from pathlib import Path
from typing import Any, Self
from urllib.parse import parse_qs, urlparse

import pytest
import respx
from anthropic.types import Message, TextBlock, Usage
from fastapi.testclient import TestClient

from backend import formatering, ki, mellomlager, web
from backend import sesong as sesong_
from backend.config import Innstillinger
from backend.domene import Dataserie, Regelutslag, Uke, Utvalg, kildehenvisning
from backend.tjeneste import INGEN_FORRIGE, Tjeneste, pågår

FIXTURES = Path(__file__).parent / "fixtures"
FHI_URL = "https://statistikk-data.fhi.no/api/open/v1/msis/Table/{}"
NB = " "


def _les(navn: str) -> dict[str, Any]:
    return json.loads((FIXTURES / navn).read_text(encoding="utf-8"))


def _tid(tekst: str) -> datetime:
    return datetime.fromisoformat(tekst)


RSV_FORRIGE = _les("fhi/testsett-05-rsv-2025-2026-alle.json")
RSV_DENNE = _les("fhi/testsett-06-rsv-2026-2027-alle.json")
FASIT_FORRIGE = _les("testsett/05-rsv-2025-2026-alle.json")
FASIT_DENNE = _les("testsett/06-rsv-2026-2027-alle.json")
HENTET = _tid(RSV_DENNE["hentet"])
NÅ = HENTET + timedelta(minutes=30)
STI = "/sammenlign?virus=rsv&alder=alle"


@pytest.fixture
def fhi_mock() -> Iterator[respx.MockRouter]:
    """Dimensjonslistene for alle tre tabeller. Ingen data hentes, fordi de
    lagrede svarene er ferske."""
    with respx.mock(assert_all_called=False) as router:
        for tabell in (724, 729, 731):
            router.get(FHI_URL.format(f"{tabell}/dimension")).respond(
                json=_les(f"fhi/testsett-{tabell}-dimensjoner.json")["svar"]
            )
        yield router


@pytest.fixture
def mappe(tmp_path: Path) -> Path:
    mappe = tmp_path / "cache"
    for sesong, lagret in (("2025/2026", RSV_FORRIGE), ("2026/2027", RSV_DENNE)):
        mellomlager.lagre_svar(
            mappe,
            Utvalg(1, "rsv", sesong, "alle"),
            lagret["svar"],
            _tid(lagret["hentet"]),
        )
    return mappe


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
            content=[TextBlock(type="text", text="RSV ligger lavt i begge sesongene.")],
            stop_reason="end_turn",
            stop_sequence=None,
            usage=Usage(input_tokens=1, output_tokens=1),
        )


def _klient(
    mappe: Path, nøkkel: str | None = None, claude: FalskClaude | None = None
) -> TestClient:
    innstillinger = Innstillinger(nøkkel, "claude-haiku-5-5", mappe)
    return TestClient(
        web.lag_app(lambda: innstillinger, klokke=lambda: NÅ, ny_ki_klient=claude)
    )


@pytest.fixture
def klient(mappe: Path, fhi_mock: respx.MockRouter) -> Iterator[TestClient]:
    with _klient(mappe) as testklient:
        yield testklient


def _tekst(html: str) -> str:
    uten = re.sub(r"<script.*?</script>", " ", html, flags=re.DOTALL)
    uten = uten.replace("<wbr>", "")
    tekst = unescape(re.sub(r"<[^>]+>", " ", uten)).replace(NB, " ")
    return re.sub(r"\s+", " ", tekst)


def _blokk(html: str, klasse: str) -> str:
    treff = re.search(
        rf'<(\w+) class="{klasse}"[^>]*>(.*?)</\1>', html, flags=re.DOTALL
    )
    assert treff, f"fant ikke .{klasse}"
    return treff[0]


def _rader(html: str) -> list[list[str]]:
    tbody = re.search(r"<tbody>(.*?)</tbody>", html, re.DOTALL)
    assert tbody, "fant ingen tabell"
    return [
        [
            _tekst(c).strip()
            for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", rad, re.DOTALL)
        ]
        for rad in re.findall(r"<tr[^>]*>(.*?)</tr>", tbody[1], re.DOTALL)
    ]


def _som_tabell(andel: float) -> str:
    """Fasitens andel (fire desimaler) slik tabellen viser den."""
    return formatering.andel(andel).replace(NB, " ")


def _serie(sesong: str, virus: str, *tall: tuple[int | None, int | None]) -> Dataserie:
    """En serie med de første ukene i sesongen, med uke 53 der sesongen har den."""
    uker = [
        Uke(år, nr, t, p)
        for (år, nr), (t, p) in zip(sesong_.uker(sesong), tall, strict=False)
    ]
    return Dataserie(Utvalg(1, virus, sesong, "alle"), tuple(uker))


# --- Siden og fanene (FR-1, FR-23) ---


def test_siden_har_fanene_og_hele_spørsmålet(klient: TestClient) -> None:
    html = klient.get(STI).text
    faner = _blokk(html, "faner")
    lenker = re.findall(r'<a href="([^"]+)"([^>]*)>([^<]+)</a>', faner)
    assert [(unescape(a), b, c) for a, b, c in lenker] == [
        ("/resultat?mal=1&virus=rsv&sesong=2026%2F2027&alder=alle", "", "Uke for uke"),
        ("/sammenlign?virus=rsv&alder=alle", ' aria-current="page"', "Mot i fjor"),
        ("/aldersgrupper?virus=rsv&sesong=2026%2F2027", "", "Aldersgrupper"),
    ]
    assert '<h2 class="sporsmal">Sammenlign RSV denne sesongen med forrige</h2>' in html
    # Ingen sesongvalg i mal 2, bare aldersgruppe.
    assert 'id="sesong"' not in html
    assert 'id="alder"' in html


def test_du_ser_nå(klient: TestClient) -> None:
    html = klient.get(STI).text
    assert (
        _tekst(_blokk(html, "du-ser-naa")).strip()
        == "Du ser nå: RSV, sesongen 2026/2027 mot 2025/2026, alle aldersgrupper"
    )


def test_aldersgruppen_følger_med_mellom_fanene() -> None:
    faner = web.faner(
        {"mal": "2", "virus": "rsv", "sesong": "2026/2027", "alder": "0-4"}
    )
    assert faner == [
        (
            "Uke for uke",
            "/resultat?mal=1&virus=rsv&sesong=2026%2F2027&alder=0-4",
            False,
        ),
        ("Mot i fjor", "/sammenlign?virus=rsv&alder=0-4", True),
        # Aldersgruppen følger ikke med til mal 3 (FR-1).
        ("Aldersgrupper", "/aldersgrupper?virus=rsv&sesong=2026%2F2027", False),
    ]


def test_gammel_adresse_med_mal_2_sendes_til_sammenlign(klient: TestClient) -> None:
    svar = klient.get(
        "/resultat?mal=2&virus=rsv&sesong=2026/2027&alder=alle", follow_redirects=False
    )
    assert svar.status_code == 303
    assert svar.headers["location"] == STI


def test_uten_virus_til_forsiden(klient: TestClient) -> None:
    svar = klient.get("/sammenlign", follow_redirects=False)
    assert svar.status_code == 303
    assert svar.headers["location"] == "/"


def test_ukjent_virus_gir_norsk_melding(klient: TestClient) -> None:
    html = klient.get("/sammenlign?virus=ukjent").text
    assert "Velg et virus: Influensa, RSV eller SARS-CoV-2." in html
    assert 'class="faner"' not in html


def test_forsiden_har_lenke_til_mal_2_under_hvert_kort(klient: TestClient) -> None:
    html = klient.get("/").text
    for virus in ("influensa", "rsv", "sars-cov-2"):
        assert (
            f'<a href="/sammenlign?virus={virus}&amp;alder=alle">Sammenlign med '
            "forrige sesong" in html
        )
    # Lenken står etter kortet, ikke inni det (ingen lenke i lenke).
    kort = re.findall(r'<a class="kort".*?</a>', html, re.DOTALL)
    assert all("/sammenlign" not in k for k in kort)


# --- Tabellen mot fasiten (FR-23, SM-1) ---


def test_tabellen_viser_begge_sesongene_side_om_side_som_fasiten(
    klient: TestClient,
) -> None:
    rader = _rader(klient.get(STI).text)
    forrige = {u["uke"]: u for u in FASIT_FORRIGE["uker"]}
    denne = {u["uke"]: u for u in FASIT_DENNE["uker"]}
    # Forrige sesong har 33 uker, denne sesongen 7 (uke 40–46).
    assert len(rader) == 33
    for rad in rader:
        nr = int(rad[0].removeprefix("uke "))
        år_forrige = 2025 if nr >= 40 else 2026
        f = forrige[f"{år_forrige}-w{nr:02d}"]
        assert rad[2].startswith(_som_tabell(f["andel"]))
        assert rad[4] == formatering.tall(f["testede"]).replace(NB, " ")
        assert rad[6] == formatering.tall(f["påvisninger"]).replace(NB, " ")
        d = denne.get(f"2026-w{nr:02d}") if nr >= 40 else None
        if d:
            assert rad[1].startswith(_som_tabell(d["andel"]))
            assert rad[3] == formatering.tall(d["testede"]).replace(NB, " ")
        else:
            assert rad[1] == rad[3] == rad[5] == "– finnes ikke i sesongen"


def test_rader_stiller_opp_samme_uke_og_uke_53_bare_for_sesongen_som_har_den() -> None:
    # 2026/2027 har uke 53, 2025/2026 har den ikke (FR-23, FR-3).
    denne = _serie("2026/2027", "rsv", *[(100, 1)] * 15)  # uke 40–53, uke 1
    forrige = _serie("2025/2026", "rsv", *[(100, 2)] * 14)  # uke 40–52, uke 1
    rader = web.rader(denne, forrige)
    assert [r.ukenummer for r in rader] == [*range(40, 54), 1]
    uke53 = next(r for r in rader if r.ukenummer == 53)
    assert uke53.denne is not None
    assert uke53.forrige is None
    uke1 = rader[-1]
    assert uke1.denne.år == 2027
    assert uke1.forrige.år == 2026


def test_uke_53_telles_ikke_som_manglende_i_den_andre_sesongen(
    mappe: Path, fhi_mock: respx.MockRouter
) -> None:
    # Forrige sesong (2025/2026) har ingen uke 53, så R3 slår ikke inn der (FR-24).
    with _klient(mappe) as k:
        html = k.get(STI).text
    assert 'class="varsel"' not in html


# --- Nøkkeltall og grafen (FR-9, FR-23, FR-30) ---


def test_nøkkeltall_for_begge_sesongene_og_forskjellen(klient: TestClient) -> None:
    blokk = _tekst(_blokk(klient.get(STI).text, "nokkeltall"))
    # Fasit 06: høyest 0,3161 % i uke 46. Fasit 05: høyest 16,7 % i uke 10.
    assert "Høyeste så langt (2026/2027) 0,3 % i uke 46" in blokk
    assert "Siste uke med tall (2026/2027) 0,3 % i uke 46" in blokk
    assert "Høyeste forrige sesong (2025/2026) 16,7 % i uke 10" in blokk
    forrige46 = next(u for u in FASIT_FORRIGE["uker"] if u["uke"] == "2025-w46")
    assert (
        f"Uke 46 mot forrige sesong {_forventet_forskjell(0.3161, forrige46['andel'])}"
        in blokk
    )


def _forventet_forskjell(denne: float, forrige: float) -> str:
    d = round(denne + 1e-9, 1)
    f = round(forrige + 1e-9, 1)
    tall = f"({_som_tabell(denne)} mot {_som_tabell(forrige)})"
    if abs(d - f) < 1e-9:
        return f"lik forrige sesong {tall}"
    retning = "høyere" if d > f else "lavere"
    return (
        f"{abs(d - f):.1f}".replace(".", ",")
        + f" prosentpoeng {retning} enn "
        + (f"forrige sesong {tall}")
    )


@pytest.mark.parametrize(
    ("denne", "forrige", "forventet"),
    [
        ((1000, 53), (1000, 32), f"2,1{NB}prosentpoeng høyere enn forrige sesong "),
        ((1000, 28), (1000, 32), f"0,4{NB}prosentpoeng lavere enn forrige sesong "),
        ((1000, 32), (100, 3.2), "lik forrige sesong "),
    ],
)
def test_forskjell(
    denne: tuple[int, int], forrige: tuple[int, float], forventet: str
) -> None:
    if forrige == (100, 3.2):
        forrige = (1000, 32)
    tekst = formatering.forskjell(Uke(2026, 46, *denne), Uke(2025, 46, *forrige))
    assert tekst.startswith(forventet)
    # Begge andelene i parentes, denne sesongen først.
    andel_d = formatering.andel(denne[1] * 100 / denne[0])
    andel_f = formatering.andel(forrige[1] * 100 / forrige[0])
    assert tekst.endswith(f"({andel_d} mot {andel_f})")


def test_forskjell_uten_andel() -> None:
    assert (
        formatering.forskjell(Uke(2026, 46, None, None), Uke(2025, 46, 100, 1))
        == "kan ikke regnes ut"
    )


def test_grafdata_har_to_serier_med_hel_og_stiplet_linje(klient: TestClient) -> None:
    html = klient.get(STI).text
    blokk = re.search(
        r'<script type="application/json" id="sammenligningsdata">(.*?)</script>',
        html,
        re.DOTALL,
    )
    assert blokk
    data = json.loads(blokk[1])
    assert len(data["uker"]) == 33
    denne, forrige = data["serier"]
    assert (denne["navn"], denne["stiplet"]) == ("2026/2027", False)
    assert (forrige["navn"], forrige["stiplet"]) == ("2025/2026", True)
    # Denne sesongen har tall i uke 40–46, og ingen punkt etter.
    assert all(a is not None for a in denne["andel"][:7])
    assert all(a is None for a in denne["andel"][7:])
    assert denne["topp_tekst"] == f"Høyeste så langt: 0,3{NB}%"
    assert forrige["topp_tekst"] == f"Høyeste forrige sesong: 16,7{NB}%"
    assert data["uker"][forrige["topp"]] == "uke 10"
    # Samme tall i grafen og tabellen.
    rader = _rader(html)
    for i, rad in enumerate(rader):
        assert forrige["andel_tekst"][i].replace(NB, " ") in rad[2]


def test_app_js_tegner_to_linjer_med_etiketter() -> None:
    kode = (Path(web.__file__).parent / "static" / "app.js").read_text(encoding="utf-8")
    assert 'getElementById("sammenligningsdata")' in kode
    assert "borderDash: serie.stiplet ? [6, 4] : []" in kode
    assert 'farge("--graf-forrige")' in kode
    assert "skriv(serie.navn" in kode


# --- Varsel per sesong (FR-24, FR-29) ---


def test_varselet_sier_hvilken_sesong_det_gjelder(
    tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    mappe = tmp_path / "cache"
    r4 = _les("konstruert/724-r4-2-uker-med-data.json")
    forrige = _les("fhi/724-influensa-2025-2026-alle-nonstl.json")
    mellomlager.lagre_svar(
        mappe, Utvalg(1, "influensa", "2026/2027", "alle"), r4["svar"], HENTET
    )
    mellomlager.lagre_svar(
        mappe, Utvalg(1, "influensa", "2025/2026", "alle"), forrige["svar"], HENTET
    )
    with _klient(mappe) as k:
        html = k.get("/sammenlign?virus=influensa").text
    punkter = [
        _tekst(p).strip()
        for p in re.findall(r"<li>(.*?)</li>", _blokk(html, "varsel"), re.DOTALL)
    ]
    assert punkter
    assert all(p.startswith("Sesongen 2026/2027: ") for p in punkter)
    assert any("uker med tall" in p for p in punkter)


# --- Tjenesten (FR-23) ---


def test_bare_én_sesong_gir_melding(tmp_path: Path) -> None:
    innstillinger = Innstillinger(None, "modell", tmp_path / "cache")
    tjeneste = Tjeneste(innstillinger)
    tjeneste.sesonger = lambda nå: ("2026/2027",)  # type: ignore[method-assign]
    tjeneste.svar = lambda utvalg, nå, tving=False: web.Resultat(utvalg)  # type: ignore[method-assign]
    sml = tjeneste.sammenligning("rsv", "alle", NÅ)
    assert sml.forrige is None
    assert sml.melding == INGEN_FORRIGE


def test_pågår() -> None:
    assert pågår(_serie("2026/2027", "rsv", *[(100, 1)] * 7))
    assert not pågår(_serie("2025/2026", "rsv", *[(100, 1)] * 33))


# --- KI-forklaringen for mal 2 (FR-23, Irenes beslutning 7.12.2026) ---


def test_prompten_for_mal_1_er_uendret_og_mal_2_har_egen_fil() -> None:
    mal1 = ki.PROMPT.read_text(encoding="utf-8")
    mal2 = ki.PROMPT_MAL2.read_text(encoding="utf-8")
    assert "Regler for sammenligningen" not in mal1
    for regel in (
        "Sammenlign samme uke i sesongen, ikke samme dato.",
        (
            "Si hvilken sesong som ligger høyest nå, og om toppen kom tidligere "
            "eller senere."
        ),
        "Ikke kall forskjellen en trend når sesongen som pågår har få uker.",
        "Si hvilken sesong et varsel gjelder.",
    ):
        assert regel in mal2
    # Alle reglene fra mal 1 står også i prompten for mal 2.
    regler1 = mal1.split("## Regler")[1].split("## Dataene")[0].strip().splitlines()
    for linje in regler1:
        assert linje in mal2


def _prompt(denne: Dataserie, forrige: Dataserie, pågår_: bool = True) -> str:
    return ki.lag_prompt_sammenligning(
        ((denne, ()), (forrige, ())),
        (kildehenvisning(724, HENTET), kildehenvisning(724, HENTET)),
        pågår=pågår_,
        minste_uker=3,
    )


@pytest.mark.parametrize(
    ("virus", "tall", "forventet"),
    [
        # Influensa: ingen uke med 10 % eller mer → ingen retning.
        ("influensa", [(100, 9), (100, 5)], "har ikke vært 10 % eller mer"),
        # Influensa: én uke med 10 % → retning er lov.
        ("influensa", [(100, 10), (100, 5)], "Du kan beskrive om andelen"),
        # Influensa: usikre uker teller ikke (Irenes beslutning 8.12.2026).
        # 5 tester og 1 positiv er 20 %, men uka er usikker.
        ("influensa", [(5, 1), (100, 5)], "har ikke vært 10 % eller mer"),
        # 31 positive av 29 tester er usikker, selv om andelen er over 10 %.
        ("influensa", [(29, 31), (100, 5)], "har ikke vært 10 % eller mer"),
        # Grensen sjekkes mot den avrundede andelen: 9,96 % vises som 10,0 %.
        ("influensa", [(10000, 996), (100, 5)], "Du kan beskrive om andelen"),
        # 9,94 % vises som 9,9 %, under grensen.
        ("influensa", [(10000, 994), (100, 5)], "har ikke vært 10 % eller mer"),
        # 30 tester er ikke usikker: 3 av 30 er 10,0 %.
        ("influensa", [(30, 3), (100, 5)], "Du kan beskrive om andelen"),
        # RSV og SARS-CoV-2: færre enn 3 uker med tall → ingen retning.
        ("rsv", [(100, 40), (100, 50)], "har bare 2 uker med tall"),
        ("sars-cov-2", [(100, 40)], "har bare 1 uke med tall"),
        ("rsv", [(100, 1), (100, 1), (100, 1)], "Du kan beskrive om andelen"),
        # Manglende uker telles ikke, som i R4.
        ("sars-cov-2", [(100, 1), (None, None), (100, 1)], "har bare 2 uker med tall"),
    ],
)
def test_regelen_om_retning_står_i_prompten_for_riktig_virus(
    virus: str, tall: list[tuple[int | None, int | None]], forventet: str
) -> None:
    denne = _serie("2026/2027", virus, *tall)
    forrige = _serie("2025/2026", virus, *[(100, 5)] * 33)
    prompt = _prompt(denne, forrige)
    regel = prompt.split("## Regel om retning")[1].split("## Dataene")[0]
    assert forventet in regel
    # Regelen for det andre virusslaget står ikke der.
    if virus == "influensa":
        assert "uker med tall" not in regel
    else:
        assert "10 %" not in regel


def test_ingen_grense_når_sesongen_er_avsluttet() -> None:
    denne = _serie("2026/2027", "influensa", (100, 1))
    forrige = _serie("2025/2026", "influensa", (100, 1))
    regel = _prompt(denne, forrige, pågår_=False).split("## Regel om retning")[1]
    assert "Du kan beskrive om andelen" in regel


def test_prompten_har_begge_sesongene_og_varselet_med_sesong() -> None:
    denne = _serie("2026/2027", "rsv", (5472, 7))
    forrige = _serie("2025/2026", "rsv", (6487, 13))
    utslag = Regelutslag("R4", "Utvalget har bare 1 uke med tall.")
    prompt = ki.lag_prompt_sammenligning(
        ((denne, (utslag,)), (forrige, ())),
        (kildehenvisning(729, HENTET), kildehenvisning(729, HENTET)),
        pågår=True,
        minste_uker=3,
    )
    assert "denne sesongen (2026/2027) sammenlignet med forrige sesong (2025/2026)" in (
        prompt
    )
    assert "Sesongen 2026/2027:\nuke 40: 5 472" in prompt.replace(NB, " ")
    assert "Sesongen 2025/2026:\nuke 40: 6 487" in prompt.replace(NB, " ")
    assert "- Sesongen 2026/2027: Utvalget har bare 1 uke med tall." in prompt
    assert "{" not in prompt


def test_nøkkelen_for_mal_2_er_ulik_mal_1() -> None:
    denne = _serie("2026/2027", "rsv", (100, 1))
    forrige = _serie("2025/2026", "rsv", (100, 1))
    sesonger = ((denne, ()), (forrige, ()))
    kilder = (kildehenvisning(729, HENTET), kildehenvisning(729, HENTET))
    prompt = ki.lag_prompt_sammenligning(sesonger, kilder, pågår=True, minste_uker=3)
    nøkkel = ki.nøkkel_sammenligning(sesonger, prompt, "m")
    assert nøkkel != ki.nøkkel(denne, (), "m")
    assert nøkkel == ki.nøkkel_sammenligning(sesonger, prompt, "m")
    # En annen regel om retning gir en annen prompt og derfor en ny nøkkel.
    annen = ki.lag_prompt_sammenligning(sesonger, kilder, pågår=True, minste_uker=1)
    assert annen != prompt
    assert ki.nøkkel_sammenligning(sesonger, annen, "m") != nøkkel


def test_forklaringen_for_mal_2_bruker_begge_sesongene(
    mappe: Path, fhi_mock: respx.MockRouter
) -> None:
    claude = FalskClaude()
    with _klient(mappe, "falsk-nøkkel", claude) as k:
        html = k.get(STI).text
        adresse = re.search(r'data-adresse="([^"]+)"', html)[1]
        svar = k.get(unescape(adresse))
    assert parse_qs(urlparse(unescape(adresse)).query)["mal"] == ["2"]
    assert svar.status_code == 200
    assert "RSV ligger lavt i begge sesongene." in svar.text
    assert len(claude.prompter) == 1
    prompt = claude.prompter[0]
    assert "Regler for sammenligningen" in prompt
    assert "Sesongen 2026/2027:" in prompt
    assert "Sesongen 2025/2026:" in prompt
    # RSV 2026/2027 har 7 uker med tall, så retningen kan beskrives.
    assert "Du kan beskrive om andelen i sesongen 2026/2027" in prompt


def test_forklaringen_uten_nøkkel(klient: TestClient) -> None:
    svar = klient.get("/forklaring?mal=2&virus=rsv&sesong=2026/2027&alder=alle")
    assert svar.status_code == 200
    assert "KI-nøkkel" in svar.text


# --- Hent nyeste tall nå (FR-25) ---


def test_hent_nyeste_for_mal_2_sender_tilbake_til_sammenlign(
    mappe: Path, fhi_mock: respx.MockRouter
) -> None:
    fhi_mock.post(FHI_URL.format("729/data")).respond(json=RSV_DENNE["svar"])
    with _klient(mappe) as k:
        svar = k.post(
            "/hent-nyeste",
            data={"mal": "2", "virus": "rsv", "sesong": "2026/2027", "alder": "alle"},
            follow_redirects=False,
        )
    assert svar.status_code == 303
    assert svar.headers["location"].startswith(STI)


# --- Smal skjerm (FR-11, FR-23) ---


def test_den_korte_tabellen_slutter_ved_siste_uke_med_tall(klient: TestClient) -> None:
    html = klient.get(STI).text
    # RSV 2026/2027 har tall til og med uke 46, som er rad 6.
    assert '<table id="tabell" data-slutt="6">' in html
    assert (
        'data-tekst="Tabellen viser {antall} av {alle} uker, til og med siste uke '
        'med tall i sesongen 2026/2027."' in html
    )
    kode = (Path(web.__file__).parent / "static" / "app.js").read_text(encoding="utf-8")
    assert "tabell.dataset.slutt" in kode
    assert "rad.hidden = !alle && (i < start || i > slutt);" in kode


def test_tabellboksen_holder_skjermlesertekstene_inne() -> None:
    """Uten `position: relative` gjorde skjermlesertekstene i kolonnene til
    høyre siden 902 px bred i 375 px (sett i Chromium 7.12.2026)."""
    css = (Path(web.__file__).parent / "static" / "style.css").read_text(
        encoding="utf-8"
    )
    blokk = css[css.index(".tabellboks {") : css.index("}", css.index(".tabellboks {"))]
    assert "position: relative;" in blokk


def test_app_js_legger_ikke_etiketter_oppå_hverandre() -> None:
    kode = (Path(web.__file__).parent / "static" / "app.js").read_text(encoding="utf-8")
    assert "const kolliderer = (a) =>" in kode
    assert "if (!inni(b) || kolliderer(b)) {" in kode


def test_app_js_legger_ikke_etiketter_oppå_linjene() -> None:
    """Etikettene i mal 2 velger en plass som ikke treffer linjene, og får
    mindre skrift når de ellers er bredere enn grafen (Irenes beslutning
    8.12.2026)."""
    kode = (Path(web.__file__).parent / "static" / "app.js").read_text(encoding="utf-8")
    assert "const linjetreff = (a) =>" in kode
    assert "const poeng = linjetreff(b) * 40 + avstand;" in kode
    assert "passendeSkrift(ctx, tekst_, omraade.width, skrift.size, familie)" in kode


# --- Rettinger etter kodegjennomgangen ---


def test_kilden_for_begge_sesongene(klient: TestClient) -> None:
    tekst = _tekst(klient.get(STI).text)
    assert "Sesongen 2026/2027: Kilde: MSIS-labdatabase" in tekst
    assert "Sesongen 2025/2026: Kilde: MSIS-labdatabase" in tekst


def test_hent_nyeste_vises_når_en_sesong_mangler_tall(
    tmp_path: Path, fhi_mock: respx.MockRouter
) -> None:
    # Bare denne sesongen er lagret, og FHI svarer ikke for forrige.
    mappe = tmp_path / "cache"
    mellomlager.lagre_svar(
        mappe, Utvalg(1, "rsv", "2026/2027", "alle"), RSV_DENNE["svar"], HENTET
    )
    fhi_mock.post(FHI_URL.format("729/data")).respond(status_code=503)
    with _klient(mappe) as k:
        html = k.get(STI).text
    assert "Sesongen 2025/2026:" in _tekst(_blokk(html, "melding"))
    assert 'action="/hent-nyeste"' in html
    assert 'name="mal" value="2"' in html


def test_resultat_med_mal_2_uten_virus_viser_feilmeldingen(klient: TestClient) -> None:
    svar = klient.get("/resultat?mal=2&sesong=2026/2027&alder=alle")
    assert svar.status_code == 200
    assert "Velg et virus" in svar.text


def test_hent_nyeste_tvinger_bare_denne_sesongen(tmp_path: Path) -> None:
    kall: list[tuple[str, bool]] = []
    tjeneste = Tjeneste(Innstillinger(None, "modell", tmp_path / "cache"))
    tjeneste.sesonger = lambda nå: ("2025/2026", "2026/2027")  # type: ignore[method-assign]

    def svar(utvalg: Utvalg, nå: datetime, tving: bool = False) -> web.Resultat:
        kall.append((utvalg.sesong, tving))
        return web.Resultat(utvalg)

    tjeneste.svar = svar  # type: ignore[method-assign]
    tjeneste.sammenligning("rsv", "alle", NÅ, tving=True)
    assert kall == [("2026/2027", True), ("2025/2026", False)]


def test_forklaringen_kaster_ikke_når_prompten_feiler(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def feil(*_: Any, **__: Any) -> str:
        raise KeyError("ny plassholder")

    monkeypatch.setattr(ki, "lag_prompt", feil)
    monkeypatch.setattr(ki, "lag_prompt_sammenligning", feil)
    tjeneste = Tjeneste(Innstillinger("nøkkel", "modell", tmp_path / "cache"))
    serie = _serie("2026/2027", "rsv", (100, 1))
    resultat = web.Resultat(
        serie.utvalg, serie=serie, kilde=kildehenvisning(729, HENTET)
    )
    assert isinstance(tjeneste.forklaring(resultat, NÅ), ki.KiFeil)
    sml = web.Sammenligning("rsv", "alle", resultat, resultat)
    assert isinstance(tjeneste.forklaring_sammenligning(sml, NÅ), ki.KiFeil)


def test_app_js_teller_radene_som_vises() -> None:
    kode = (Path(web.__file__).parent / "static" / "app.js").read_text(encoding="utf-8")
    assert '.replace("{antall}", slutt - start + 1)' in kode
