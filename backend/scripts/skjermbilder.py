"""Tar skjermbilder av appen slik den er nå, med lagrede data (variant A).

Kjøres for hånd fra `backend/`, aldri av pytest eller i CI:

    export UV_CACHE_DIR=../.worktrees/uv-cache
    export UV_PYTHON_INSTALL_DIR=../.worktrees/uv-python
    export UV_PYTHON_PREFERENCE=only-managed
    export PLAYWRIGHT_BROWSERS_PATH=../.worktrees/playwright
    uv sync
    uv run playwright install chromium
    uv run python scripts/skjermbilder.py

Oppsettet er det samme som i `skjermbilder_utvikling.py`: alt skriptet lager
utenfor `docs/`, ligger i `.worktrees/`, som git ignorerer.

Appen startes fra denne checkouten på en egen port, med mellomlageret i
`.worktrees/` fylt med lagrede API-svar fra `tests/fixtures/fhi/testsett-*`.
Appen får en proxy som ikke finnes (`127.0.0.1:9`), så den kan ikke hente noe
fra FHI. Det som ikke finnes blant de lagrede svarene, vises slik appen viser
det når FHI ikke svarer. Ingen KI-nøkkel sendes med.

Bildene er forsiden og tre virussider i 375, 768 og 1280 px, ett bilde med
tastaturfokus på sesongvalget og ett med 200 % tekst. For hvert bilde sjekker
skriptet med JavaScript om siden ruller vannrett, om tekst går utenfor skjermen,
om knapper og lenker er mindre enn 24 × 24 px (WCAG 2.2, 2.5.8) og om de
overlapper hverandre. Funnene står under bildene i `index.md`.

Bildene lagres i `docs/skjermbilder/<dato>/`.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
from skjermbilder_utvikling import MAKS_BYTE, _ferskt, _ledig, _vent_på

from backend import mellomlager
from backend.domene import Utvalg

BACKEND = Path(__file__).resolve().parent.parent
REPO = BACKEND.parent
FIXTURES = BACKEND / "tests" / "fixtures" / "fhi"
WORKTREES = REPO / ".worktrees"
FØRSTE_PORT = 8130
BREDDER = (375, 768, 1280)

SIDER = (
    ("forside", "Forsiden", None),
    (
        "influensa",
        "Influensa, 2024/2025, alle aldersgrupper (med varsel)",
        ("influensa", "2024/2025", "alle", "testsett-01-influensa-2024-2025-alle.json"),
    ),
    (
        "rsv",
        "RSV, 2026/2027, alle aldersgrupper",
        ("rsv", "2026/2027", "alle", "testsett-06-rsv-2026-2027-alle.json"),
    ),
    (
        "sars-cov-2",
        "SARS-CoV-2, 2026/2027, alle aldersgrupper",
        (
            "sars-cov-2",
            "2026/2027",
            "alle",
            "testsett-10-sars-cov-2-2026-2027-alle.json",
        ),
    ),
)
SETT_I_BILDET = {
    "forside-375.png": [
        (
            "Influensa-kortet sier «Tallene kan ikke vises akkurat nå». Det er ikke en "
            "feil i oppsettet på mobil: influensa 2026/2027 finnes ikke blant de lagrede "
            "svarene, og appen fikk ikke hente fra FHI."
        ),
    ],
    "influensa-375.png": [
        (
            "Tabellen er bredere enn skjermen, og kolonnen «Andel positive» og slutten "
            "av teksten over tabellen er skjult til man ruller sidelengs i tabellen. "
            "Tabellen ruller i sin egen boks, slik den er laget, men ingenting viser at "
            "det finnes mer til høyre."
        ),
        "Ukene under grafen er skrevet på skrå, og bare hver tredje uke har etikett.",
    ],
    "fokus-sesong-375.png": [
        "Fokusrammen rundt sesongvalget er tydelig.",
        (
            "Aksetittelen til venstre i grafen er kuttet: det står «ndel positive (%)» "
            "i stedet for «Andel positive (%)». På bildet av hele siden (influensa, "
            "375 px) er den hel, så det kan skyldes at grafen ikke var ferdig tegnet."
        ),
    ],
    "tekst-200-forside-375.png": [
        (
            "Ord deles midt i: «luftveisvir-us» i overskriften og "
            "«Folkehelseinstitutte-t» i teksten."
        ),
        (
            "Tekstspalten er smalere enn kortene, så teksten over og under kortene "
            "bruker bare en del av bredden."
        ),
    ],
    "tekst-200-influensa-375.png": [
        (
            "Ord deles midt i, blant annet «datagrunnl-ag» i varselet, "
            "«sammenlig-nes» og «luftveisinfeksjo-ner» i «Les mer hos FHI»."
        ),
        "Valget «Alle aldersgrupper» er kuttet til «Alle aldersgrupp».",
        (
            "Teksten i grafen (akser og uker) blir ikke større, og er svært liten "
            "ved siden av resten av teksten."
        ),
        "Bare kolonnene «Uke» og «Tester» synes i tabellen uten å rulle.",
    ],
}
"""Det Claude Code så ved å se på bildene 2. desember 2026, i tillegg til det
skriptet måler. Gjelder bildene fra den kjøringen. Kjøres skriptet på nytt, må
merknadene sjekkes mot de nye bildene."""

DIMENSJONER = {t: f"testsett-{t}-dimensjoner.json" for t in (724, 729, 731)}

SJEKK = """
() => {
  const b = window.innerWidth;
  const funn = [];
  const doc = document.documentElement;
  if (doc.scrollWidth > b + 1) {
    funn.push(`Siden ruller vannrett: den er ${doc.scrollWidth} px bred i et vindu på ${b} px.`);
  }
  const iRulleboks = (el) => {
    for (let p = el.parentElement; p; p = p.parentElement) {
      const o = getComputedStyle(p).overflowX;
      if (o === 'auto' || o === 'scroll' || o === 'hidden') return true;
    }
    return false;
  };
  const navn = (el) => {
    const t = (el.innerText || el.getAttribute('aria-label') || el.id || el.tagName).trim();
    return `${el.tagName.toLowerCase()} «${t.replace(/\\s+/g, ' ').slice(0, 50)}»`;
  };
  const synlig = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none';
  };
  const utenfor = new Set();
  for (const el of document.querySelectorAll('body *')) {
    if (!synlig(el) || iRulleboks(el)) continue;
    const harTekst = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!harTekst) continue;
    const r = el.getBoundingClientRect();
    if (r.right > b + 1 || r.left < -1) utenfor.add(navn(el));
  }
  for (const n of utenfor) funn.push(`Tekst går utenfor skjermen: ${n}.`);
  const klikkbare = [...document.querySelectorAll('a, button, select, input, summary, [tabindex]')]
    .filter(synlig);
  for (const el of klikkbare) {
    const r = el.getBoundingClientRect();
    const iTekst = el.tagName === 'A' && getComputedStyle(el).display === 'inline'
      && el.closest('p, li, td, figcaption');
    if (!iTekst && (r.width < 24 || r.height < 24)) {
      funn.push(`For lite å trykke på: ${navn(el)} er ${Math.round(r.width)} × ${Math.round(r.height)} px (minst 24 × 24).`);
    }
  }
  for (let i = 0; i < klikkbare.length; i++) {
    for (let j = i + 1; j < klikkbare.length; j++) {
      const a = klikkbare[i], c = klikkbare[j];
      if (a.contains(c) || c.contains(a)) continue;
      const r = a.getBoundingClientRect(), s = c.getBoundingClientRect();
      const x = Math.min(r.right, s.right) - Math.max(r.left, s.left);
      const y = Math.min(r.bottom, s.bottom) - Math.max(r.top, s.top);
      if (x > 2 && y > 2) funn.push(`Overlapper: ${navn(a)} og ${navn(c)}.`);
    }
  }
  return funn;
}
"""
"""Finner det som ofte ser feil ut på mobil. Tekst og lenker inne i en boks som
ruller for seg (som tabellen), telles ikke som utenfor skjermen. Lenker inne i
en setning er unntatt fra kravet om 24 × 24 px, som i WCAG 2.5.8."""


@dataclass
class Bilde:
    tittel: str
    fil: str
    funn: list[str] = field(default_factory=list)


def _les(navn: str) -> dict[str, Any]:
    return json.loads((FIXTURES / navn).read_text(encoding="utf-8"))


def _fyll(cache: Path, nå: datetime) -> list[str]:
    """Legger de lagrede svarene i mellomlageret og gir merknader til `index.md`."""
    gamle = False
    for tabell, navn in DIMENSJONER.items():
        fil = _les(navn)
        hentet = _ferskt(fil["hentet"], nå)
        gamle |= hentet != fil["hentet"]
        mellomlager.lagre_dimensjoner(
            cache, tabell, fil["svar"], datetime.fromisoformat(hentet)
        )
    for _, _, utvalg in SIDER:
        if utvalg is None:
            continue
        virus, sesong, alder, navn = utvalg
        fil = _les(navn)
        hentet = _ferskt(fil["hentet"], nå)
        gamle |= hentet != fil["hentet"]
        mellomlager.lagre_svar(
            cache,
            Utvalg(1, virus, sesong, alder),
            fil["svar"],
            datetime.fromisoformat(hentet),
        )
    merknader = []
    if gamle:
        merknader.append(
            "De lagrede svarene var over 23 timer gamle, så hentetidspunktet ble "
            "satt til da skriptet kjørte. Tallene er de samme."
        )
    return merknader


def _adresse(utvalg: tuple[str, str, str, str] | None) -> str:
    if utvalg is None:
        return "/"
    virus, sesong, alder, _ = utvalg
    query = {"mal": "1", "virus": virus, "sesong": sesong, "alder": alder}
    return "/resultat?" + urllib.parse.urlencode(query)


def _ta(side: Any, fil: Path, hel: bool = True) -> list[str]:
    funn = side.evaluate(SJEKK)
    side.screenshot(path=str(fil), full_page=hel)
    if fil.stat().st_size >= MAKS_BYTE:
        side.screenshot(path=str(fil), full_page=False)
        funn.append("Bildet ble for stort, så bare øverste del er tatt med.")
    return funn


def _åpne(side: Any, url: str, bredde: int) -> None:
    side.set_viewport_size({"width": bredde, "height": 900})
    side.goto(url, wait_until="networkidle")
    side.wait_for_timeout(1500)  # Grafen og KI-forklaringen tegnes etter lasting.


def _bilder(nettleser: Any, adresse: str, ut: Path) -> list[Bilde]:
    bilder = []
    side = nettleser.new_page()
    for navn, tittel, utvalg in SIDER:
        for bredde in BREDDER:
            fil = ut / f"{navn}-{bredde}.png"
            _åpne(side, adresse + _adresse(utvalg), bredde)
            bilder.append(Bilde(f"{tittel}, {bredde} px", fil.name, _ta(side, fil)))
    # Tastaturfokus: Tab fra toppen til sesongvalget har fokus.
    _, tittel, utvalg = SIDER[1]
    _åpne(side, adresse + _adresse(utvalg), 375)
    for _ in range(30):
        side.keyboard.press("Tab")
        if side.evaluate("document.activeElement && document.activeElement.id") == (
            "sesong"
        ):
            break
    else:
        raise RuntimeError("fant ikke sesongvalget med Tab")
    fil = ut / "fokus-sesong-375.png"
    funn = _ta(side, fil, hel=False)
    bilder.append(
        Bilde(f"{tittel}, 375 px, tastaturfokus på sesongvalget", fil.name, funn)
    )
    # 200 % tekst: rotens skriftstørrelse dobles, slik nettleserens tekststørrelse
    # gjør. Alle skriftstørrelser i stilarket er i rem.
    for navn, tittel, utvalg in (SIDER[0], SIDER[1]):
        _åpne(side, adresse + _adresse(utvalg), 375)
        side.add_style_tag(content="html { font-size: 200% !important; }")
        side.wait_for_timeout(500)
        fil = ut / f"tekst-200-{navn}-375.png"
        bilder.append(Bilde(f"{tittel}, 375 px, 200 % tekst", fil.name, _ta(side, fil)))
    side.close()
    return bilder


def _index(bilder: list[Bilde], merknader: list[str], nå: datetime) -> str:
    linjer = [
        f"# Skjermbilder av appen {nå:%d.%m.%Y}",
        "",
        (
            f"Laget {nå:%d.%m.%Y kl. %H:%M} med `backend/scripts/skjermbilder.py` "
            "fra main. Appen brukte lagrede API-svar fra "
            "`backend/tests/fixtures/fhi/testsett-*` og kunne ikke hente fra FHI. "
            "Ingen KI-nøkkel var satt. Under hvert bilde står det skriptet fant: "
            "vannrett rulling, tekst utenfor skjermen, knapper og lenker under "
            "24 × 24 px og knapper og lenker som overlapper. Lenker inne i en "
            "setning og innhold i en boks som ruller for seg (tabellen) er unntatt."
        ),
        "",
        *[f"- {m}" for m in merknader],
    ]
    for b in bilder:
        linjer += ["", f"## {b.tittel}", "", f"![{b.tittel}]({b.fil})", ""]
        if b.funn:
            linjer += ["Skriptet fant:", ""]
            linjer += [f"- {f}" for f in dict.fromkeys(b.funn)]
        else:
            linjer.append("Skriptet fant ingenting.")
        if b.fil in SETT_I_BILDET:
            linjer += ["", "Sett i bildet:", ""]
            linjer += [f"- {m}" for m in SETT_I_BILDET[b.fil]]
    return "\n".join(linjer) + "\n"


def main() -> int:
    nå = datetime.now(ZoneInfo("Europe/Oslo")).replace(microsecond=0)
    ut = REPO / "docs" / "skjermbilder" / f"{nå:%Y-%m-%d}"
    ut.mkdir(parents=True, exist_ok=True)
    for gammel in ut.glob("*.png"):
        gammel.unlink()
    os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(WORKTREES / "playwright"))
    WORKTREES.mkdir(exist_ok=True)
    rot = Path(tempfile.mkdtemp(prefix="skjermbilder-", dir=WORKTREES))
    cache = rot / "cache"
    merknader = _fyll(cache, nå)
    miljø = {k: v for k, v in os.environ.items() if not k.startswith("ANTHROPIC")}
    miljø |= {
        "CACHE_DIR": str(cache),
        "HTTPS_PROXY": "http://127.0.0.1:9",
        "HTTP_PROXY": "http://127.0.0.1:9",
        "ALL_PROXY": "http://127.0.0.1:9",
    }
    port = FØRSTE_PORT
    while not _ledig(port):
        port += 1
    prosess = subprocess.Popen(
        ["uv", "run", "uvicorn", "backend.web:app", "--port", str(port)],
        cwd=BACKEND,
        env=miljø,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        text=True,
    )
    adresse = f"http://127.0.0.1:{port}"
    try:
        _vent_på(adresse + "/", prosess)
        with sync_playwright() as p:
            nettleser = p.chromium.launch()
            bilder = _bilder(nettleser, adresse, ut)
            nettleser.close()
    finally:
        prosess.terminate()
        try:
            prosess.wait(timeout=10)
        except subprocess.TimeoutExpired:
            prosess.kill()
        shutil.rmtree(rot, ignore_errors=True)
    (ut / "index.md").write_text(_index(bilder, merknader, nå), encoding="utf-8")
    for b in bilder:
        print(b.fil, len(b.funn), "funn")
    return 0


if __name__ == "__main__":
    sys.exit(main())
