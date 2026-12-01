"""Tar skjermbilder av appen ved milepæler på main, for å vise utviklingen.

Kjøres for hånd fra `backend/`, aldri av pytest eller i CI:

    export UV_CACHE_DIR=../.worktrees/uv-cache
    export UV_PYTHON_INSTALL_DIR=../.worktrees/uv-python
    export UV_PYTHON_PREFERENCE=only-managed
    export PLAYWRIGHT_BROWSERS_PATH=../.worktrees/playwright
    uv sync
    uv run playwright install chromium
    uv run python scripts/skjermbilder_utvikling.py

Alt skriptet lager, ligger i `.worktrees/` i repoet, som git ignorerer:
worktreene, mellomlageret, nettleseren og uv sitt mellomlager. Variablene over
sørger for det samme for `uv` og Playwright. Playwright er låst til 1.60, den
siste versjonen med Chromium for macOS 13.

For hver milepæl sjekker skriptet ut merge-commiten i en egen git worktree i
`.worktrees/`, kjører `uv sync` der og starter appen på en egen port.
Mellomlageret fylles med lagrede API-svar fra `tests/fixtures/fhi/testsett-*`,
skrevet med milepælens egen `mellomlager`-kode, slik at appen ikke henter fra
FHI. Influensa 2026/2027 alle aldre (et kort på forsiden) finnes ikke blant de
lagrede svarene. Det hentes én gang fra FHI når skriptet starter, og brukes for
alle milepælene. Etterpå sjekker skriptet om mellomlageret er endret, altså om
appen likevel hentet noe fra FHI, og skriver det i `index.md`.

Ingen KI-nøkkel sendes med, så KI-forklaringen viser at den ikke er satt opp.
Gammel kode endres ikke. En milepæl som ikke starter, hoppes over, og grunnen
står i `index.md`. Alle worktrees fjernes til slutt.
"""

import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from playwright.sync_api import Error as PlaywrightFeil
from playwright.sync_api import sync_playwright

BACKEND = Path(__file__).resolve().parent.parent
REPO = BACKEND.parent
UT = REPO / "docs" / "skjermbilder" / "utvikling"
FIXTURES = BACKEND / "tests" / "fixtures" / "fhi"
WORKTREES = REPO / ".worktrees"
"""Ignorert av git. Worktrees og mellomlager legges her, ikke utenfor repoet."""
FIXTURE_REF = "ibe/7-2-7-3-testsett-mot-fasiten"
"""Branchen til PR #87, der de lagrede svarene ligger til den er merget."""
FØRSTE_PORT = 8110
MAKS_BYTE = 1_000_000


@dataclass(frozen=True)
class Milepæl:
    commit: str
    dato: str
    pr: int
    tittel: str
    endring: str


MILEPÆLER = (
    Milepæl(
        "e614ff8",
        "2026-11-24",
        55,
        "Første side (story 3.1)",
        "Appen får sin første side: et skjema for mal 1 med influensa som eneste "
        "virus, sesong og aldersgruppe. Tallene vises ikke ennå. Tabellen kom i "
        "#56.",
    ),
    Milepæl(
        "cb52d7c",
        "2026-11-24",
        61,
        "Design med FHIs farger (story 3.7)",
        "Ferdig stil med FHIs farger, skriftene Fraunces og Poppins, synlig "
        "fokus og mobiloppsett der tabellen ruller i egen boks.",
    ),
    Milepæl(
        "cddb87b",
        "2026-11-24",
        62,
        "Rosa varsel og graf koblet til tabellen",
        "Varselet blir rosa med FHIs Rød 3, og grafen og tabellen markerer samme uke.",
    ),
    Milepæl(
        "c3e4a13",
        "2026-11-24",
        63,
        "Lenke i Blå 1",
        "Lenken i varselet får FHIs Blå 1 og understreking.",
    ),
    Milepæl(
        "3c84073",
        "2026-11-24",
        68,
        "KI-forklaringen på siden (story 4.5)",
        "Siden får et forklaringsområde nederst som henter KI-forklaringen etter "
        "at siden er vist. Uten nøkkel sier den at det krever en KI-nøkkel.",
    ),
    Milepæl(
        "b9cf000",
        "2026-11-25",
        73,
        "Forsiden med viruskort (story 3.8, FR-27)",
        "Ny forside med ett kort per virus. Resultatet får sin egen side.",
    ),
    Milepæl(
        "01a9dd9",
        "2026-12-01",
        85,
        "Tester er personer per uke",
        "Begrepsforklaringen sier at tester er personer testet per uke, ikke prøver.",
    ),
    Milepæl(
        "298c90f",
        "2026-12-01",
        84,
        "Les mer hos FHI (story 3.9)",
        "Virussiden får boksen «Les mer hos FHI» med faste lenker.",
    ),
)
"""Merge-commitene på main i den rekkefølgen de ble merget (#85 før #84)."""

INFLUENSA = {"mal": "1", "virus": "influensa", "sesong": "2024/2025", "alder": "alle"}
SVAR = {
    ("influensa", "2024/2025", "alle"): "testsett-01-influensa-2024-2025-alle.json",
    ("rsv", "2026/2027", "alle"): "testsett-06-rsv-2026-2027-alle.json",
    ("sars-cov-2", "2026/2027", "alle"): "testsett-10-sars-cov-2-2026-2027-alle.json",
}
"""Lagrede API-svar som legges i mellomlageret. Influensa 2026/2027 hentes."""

DIMENSJONER = {t: f"testsett-{t}-dimensjoner.json" for t in (724, 729, 731)}

FYLL = """
import json, sys
from datetime import datetime
from pathlib import Path
from backend import mellomlager
from backend.domene import Utvalg
mappe = Path(sys.argv[1])
for linje in json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")):
    hentet = datetime.fromisoformat(linje["hentet"])
    if "tabell" in linje:
        mellomlager.lagre_dimensjoner(mappe, linje["tabell"], linje["svar"], hentet)
        continue
    try:
        utvalg = Utvalg(1, linje["virus"], linje["sesong"], linje["alder"])
        mellomlager.lagre_svar(mappe, utvalg, linje["svar"], hentet)
    except Exception as feil:
        print("hoppet over", linje["virus"], linje["sesong"], repr(feil))
"""
"""Kjøres med milepælens egen kode, så filnavn og format blir det den bruker."""


@dataclass
class Utfall:
    milepæl: Milepæl
    bilder: list[tuple[str, str]] = field(default_factory=list)
    merknader: list[str] = field(default_factory=list)
    hoppet_over: str | None = None


def _kjør(kommando: list[str], **kwargs: Any) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        kommando, check=True, text=True, capture_output=True, **kwargs
    )


def _les(navn: str) -> dict[str, Any]:
    """En lagret fil fra `tests/fixtures/fhi/`, eller fra branchen til PR #87
    så lenge den ikke er merget."""
    fil = FIXTURES / navn
    if fil.exists():
        return json.loads(fil.read_text(encoding="utf-8"))
    sti = f"{FIXTURE_REF}:backend/tests/fixtures/fhi/{navn}"
    return json.loads(_kjør(["git", "-C", str(REPO), "show", sti]).stdout)


def _ferskt(hentet: str, nå: datetime) -> str:
    """Hentetidspunktet fra fixturen hvis det er under 23 timer gammelt, ellers nå.

    Appen bruker lagrede tall i 24 timer. Er de eldre, ville den hentet fra FHI.
    """
    tid = datetime.fromisoformat(hentet)
    if nå - tid < timedelta(hours=23):
        return hentet
    return nå.isoformat(timespec="seconds")


def _data(nå: datetime) -> tuple[list[dict[str, Any]], list[str]]:
    """Linjene som legges i mellomlageret, og merknader til `index.md`."""
    merknader = []
    linjer: list[dict[str, Any]] = []
    gamle = False
    for tabell, navn in DIMENSJONER.items():
        fil = _les(navn)
        hentet = _ferskt(fil["hentet"], nå)
        gamle |= hentet != fil["hentet"]
        linjer.append({"tabell": tabell, "svar": fil["svar"], "hentet": hentet})
    for (virus, sesong, alder), navn in SVAR.items():
        fil = _les(navn)
        hentet = _ferskt(fil["hentet"], nå)
        gamle |= hentet != fil["hentet"]
        linjer.append(
            {"virus": virus, "sesong": sesong, "alder": alder}
            | {"svar": fil["svar"], "hentet": hentet}
        )
    if gamle:
        merknader.append(
            "De lagrede svarene var over 23 timer gamle, så hentetidspunktet ble "
            "satt til da skriptet kjørte. Tallene er de samme."
        )
    linjer.append(_influensa_2026_2027(nå))
    merknader.append(
        "Influensa 2026/2027 alle aldre (kortet på forsiden) finnes ikke blant de "
        f"lagrede svarene. Det ble hentet én gang fra FHI {nå:%d.%m.%Y kl. %H:%M} "
        "UTC og brukt for alle milepælene."
    )
    return linjer, merknader


def _influensa_2026_2027(nå: datetime) -> dict[str, Any]:
    from backend import fhi
    from backend.domene import Utvalg

    utvalg = Utvalg(1, "influensa", "2026/2027", "alle")
    siste = fhi.siste_publiserte_uke(_les(DIMENSJONER[724])["svar"])
    svar = fhi.hent(utvalg, siste)
    return {
        "virus": "influensa",
        "sesong": "2026/2027",
        "alder": "alle",
        "svar": svar,
        "hentet": nå.isoformat(timespec="seconds"),
    }


def _innhold(mappe: Path) -> dict[str, bytes]:
    return {str(f.relative_to(mappe)): f.read_bytes() for f in mappe.rglob("*.json")}


def _vent_på(url: str, prosess: subprocess.Popen[str], sekunder: float = 60) -> None:
    slutt = time.monotonic() + sekunder
    while time.monotonic() < slutt:
        if prosess.poll() is not None:
            raise RuntimeError(f"appen stoppet med kode {prosess.returncode}")
        try:
            with urllib.request.urlopen(url, timeout=2):
                return
        except OSError:
            time.sleep(0.5)
    raise RuntimeError(f"appen svarte ikke på {url} innen {sekunder:.0f} s")


def _ledig(port: int) -> bool:
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def _bilde(side: Any, url: str, fil: Path, bredde: int) -> None:
    side.set_viewport_size({"width": bredde, "height": 900})
    side.goto(url, wait_until="networkidle")
    side.wait_for_timeout(1500)  # Grafen og KI-forklaringen tegnes etter lasting.
    side.screenshot(path=str(fil), full_page=True)
    if fil.stat().st_size >= MAKS_BYTE:
        side.screenshot(path=str(fil), full_page=False)


def _milepæl(
    nr: int, m: Milepæl, data: Path, rot: Path, nettleser: Any, port: int
) -> Utfall:
    utfall = Utfall(m)
    tre = rot / f"{nr:02d}-pr{m.pr}"
    _kjør(["git", "-C", str(REPO), "worktree", "add", "--detach", str(tre), m.commit])
    backend = tre / "backend"
    try:
        _kjør(["uv", "sync", "--quiet"], cwd=backend)
    except subprocess.CalledProcessError as feil:
        utfall.hoppet_over = f"`uv sync` feilet: {feil.stderr.strip()[-300:]}"
        return utfall
    cache = rot / f"cache-{nr:02d}"
    miljø = {k: v for k, v in os.environ.items() if not k.startswith("ANTHROPIC")}
    miljø["CACHE_DIR"] = str(cache)
    fyll = _kjør(
        ["uv", "run", "python", "-c", FYLL, str(cache), str(data)],
        cwd=backend,
        env=miljø,
    )
    if fyll.stdout.strip():
        utfall.merknader.append(f"Mellomlageret: {fyll.stdout.strip()}")
    før = _innhold(cache)
    har_forside = (backend / "src/backend/templates/forside.html").exists()
    prosess = subprocess.Popen(
        ["uv", "run", "uvicorn", "backend.web:app", "--port", str(port)],
        cwd=backend,
        env=miljø,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
        text=True,
    )
    adresse = f"http://127.0.0.1:{port}"
    try:
        _vent_på(adresse + "/", prosess)
        query = urllib.parse.urlencode(INFLUENSA)
        sti = f"/resultat?{query}" if har_forside else f"/?{query}"
        side = nettleser.new_page()
        sider = [("influensa", sti, 1280), ("influensa", sti, 375)]
        if har_forside:
            sider.insert(0, ("forside", "/", 1280))
        for navn, sti_, bredde in sider:
            fil = UT / f"{nr:02d}-{m.dato}-pr{m.pr}-{navn}-{bredde}.png"
            _bilde(side, adresse + sti_, fil, bredde)
            utfall.bilder.append((f"{navn}, {bredde} px", fil.name))
        side.close()
        if not har_forside:
            utfall.merknader.append("Forsiden fra FR-27 fantes ikke ennå.")
    except (RuntimeError, OSError, PlaywrightFeil) as feil:
        utfall.hoppet_over = f"Appen startet ikke: {feil}"
        return utfall
    finally:
        prosess.terminate()
        try:
            prosess.wait(timeout=10)
        except subprocess.TimeoutExpired:
            prosess.kill()
    endret = sorted(n for n, b in _innhold(cache).items() if før.get(n) != b)
    if endret:
        utfall.merknader.append(
            "Appen hentet fra FHI: disse filene i mellomlageret ble endret: "
            + ", ".join(f"`{n}`" for n in endret)
        )
    else:
        utfall.merknader.append("Ingen henting fra FHI: mellomlageret var uendret.")
    return utfall


def _index(utfall: list[Utfall], merknader: list[str], nå: datetime) -> str:
    linjer = [
        "# Slik har appen utviklet seg",
        "",
        (
            f"Laget {nå:%d.%m.%Y} med `backend/scripts/skjermbilder_utvikling.py`. "
            "Hver milepæl er merge-commiten på main, startet i en egen git worktree "
            "med lagrede API-svar i mellomlageret. Sidene er forsiden (når den finnes) "
            "og influensa, sesongen 2024/2025, alle aldersgrupper, som har varsel "
            "(R5). Bredde 1280 px, og 375 px (mobil) for influensasiden. Ingen "
            "KI-nøkkel var satt."
        ),
        "",
        *[f"- {m}" for m in merknader],
        "",
        "| Nr | Dato | PR | Milepæl |",
        "| --- | --- | --- | --- |",
    ]
    for nr, u in enumerate(utfall, 1):
        m = u.milepæl
        linjer.append(f"| {nr} | {m.dato} | #{m.pr} | {m.tittel} |")
    for nr, u in enumerate(utfall, 1):
        m = u.milepæl
        linjer += [
            "",
            f"## {nr}. {m.tittel}",
            "",
            f"{m.dato}, PR #{m.pr}, commit `{m.commit}`. {m.endring}",
            "",
        ]
        if u.hoppet_over:
            linjer.append(f"**Hoppet over.** {u.hoppet_over}")
        linjer += [f"- {merknad}" for merknad in u.merknader]
        for tekst, fil in u.bilder:
            linjer += [
                "",
                f"**{tekst[0].upper()}{tekst[1:]}**",
                "",
                f"![{tekst}]({fil})",
            ]
    return "\n".join(linjer) + "\n"


def main() -> int:
    nå = datetime.now(UTC).replace(microsecond=0)
    UT.mkdir(parents=True, exist_ok=True)
    for gammel in UT.glob("*.png"):
        gammel.unlink()
    linjer, merknader = _data(nå)
    os.environ.setdefault("UV_CACHE_DIR", str(WORKTREES / "uv-cache"))
    os.environ.setdefault("UV_PYTHON_INSTALL_DIR", str(WORKTREES / "uv-python"))
    os.environ.setdefault("UV_PYTHON_PREFERENCE", "only-managed")
    os.environ.setdefault("PLAYWRIGHT_BROWSERS_PATH", str(WORKTREES / "playwright"))
    WORKTREES.mkdir(exist_ok=True)
    rot = Path(tempfile.mkdtemp(prefix="utvikling-", dir=WORKTREES))
    data = rot / "mellomlager.json"
    data.write_text(json.dumps(linjer, ensure_ascii=False), encoding="utf-8")
    utfall = []
    try:
        with sync_playwright() as p:
            nettleser = p.chromium.launch()
            port = FØRSTE_PORT
            for nr, m in enumerate(MILEPÆLER, 1):
                while not _ledig(port):
                    port += 1
                print(f"{nr}. PR #{m.pr} ({m.commit}) på port {port}", flush=True)
                u = _milepæl(nr, m, data, rot, nettleser, port)
                print("   ", u.hoppet_over or ", ".join(f for _, f in u.bilder))
                utfall.append(u)
                port += 1
            nettleser.close()
    finally:
        for tre in sorted(rot.glob("[0-9][0-9]-pr*")):
            subprocess.run(
                ["git", "-C", str(REPO), "worktree", "remove", "--force", str(tre)],
                check=False,
                capture_output=True,
            )
        subprocess.run(["git", "-C", str(REPO), "worktree", "prune"], check=False)
        shutil.rmtree(rot, ignore_errors=True)
    (UT / "index.md").write_text(_index(utfall, merknader, nå), encoding="utf-8")
    for fil in sorted(UT.glob("*.png")):
        if fil.stat().st_size >= MAKS_BYTE:
            print(f"ADVARSEL: {fil.name} er {fil.stat().st_size} byte", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
