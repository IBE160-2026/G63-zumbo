"""Henter og lagrer FHIs API-svar for de 10 utvalgene i testsettet (story 7.2).

Kjøres én gang for hånd, aldri fra testene:

    uv run python scripts/hent_testsett.py 6 7 10
    uv run python scripts/hent_testsett.py 1 2 3 4 5 8 9

Kjør fra `backend/`. Uten tall hentes alle 10. For hver tabell henter skriptet
først dimensjonslisten og stopper hvis siste uke i API-et ikke er `SISTE_UKE`,
den siste uka i Irenes fasit. Da lagres ingenting mer, men filer for tabeller
som alt er hentet i samme kjøring, blir liggende. Hvert svar lagres i
`tests/fixtures/fhi/` med hentetidspunktet, i samme format som cachen (AD-4).
Kallene går gjennom `fhi.py` (AD-3).
"""

import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from backend import fhi
from backend.domene import Utvalg

MAPPE = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "fhi"
SISTE_UKE = (2026, 46)
"""Siste uke i fasiten (FHI sist oppdatert 26.11.2026)."""

UTVALG: dict[int, tuple[str, str, str]] = {
    1: ("influensa", "2024/2025", "alle"),
    2: ("influensa", "2025/2026", "alle"),
    3: ("influensa", "2025/2026", "0-4"),
    4: ("rsv", "2024/2025", "alle"),
    5: ("rsv", "2025/2026", "alle"),
    6: ("rsv", "2026/2027", "alle"),
    7: ("rsv", "2026/2027", "80+"),
    8: ("sars-cov-2", "2024/2025", "alle"),
    9: ("sars-cov-2", "2025/2026", "alle"),
    10: ("sars-cov-2", "2026/2027", "alle"),
}
"""Utvalgene i samme rekkefølge som i `fasit-inn/skjema.md`."""


def filnavn(nr: int) -> str:
    virus, sesong, alder = UTVALG[nr]
    alder = alder.replace("+", "pluss")
    return f"testsett-{nr:02d}-{virus}-{sesong.replace('/', '-')}-{alder}.json"


def dimensjonsfil(tabell: int) -> str:
    return f"testsett-{tabell}-dimensjoner.json"


def _nå() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _lagre(navn: str, svar: dict[str, Any], hentet: str) -> None:
    innhold = {"hentet": hentet, "svar": svar}
    tekst = json.dumps(innhold, ensure_ascii=False, indent=1) + "\n"
    (MAPPE / navn).write_text(tekst, encoding="utf-8")
    print(f"lagret {navn} (hentet {hentet})")


def main(numre: list[int]) -> int:
    dimensjoner: dict[int, tuple[dict[str, Any], str]] = {}
    for nr in numre:
        virus, sesong, alder = UTVALG[nr]
        utvalg = Utvalg(1, virus, sesong, alder)
        if utvalg.tabell not in dimensjoner:
            hentet = _nå()
            svar = fhi.hent_dimensjoner(utvalg.tabell)
            siste = fhi.siste_publiserte_uke(svar)
            if siste != SISTE_UKE:
                print(
                    f"STOPP: siste uke i tabell {utvalg.tabell} er {siste}, "
                    f"ikke {SISTE_UKE}. Ingenting mer er lagret.",
                    file=sys.stderr,
                )
                return 1
            dimensjoner[utvalg.tabell] = (svar, hentet)
            _lagre(dimensjonsfil(utvalg.tabell), svar, hentet)
        hentet = _nå()
        svar = fhi.hent(utvalg, SISTE_UKE)
        _lagre(filnavn(nr), svar, hentet)
    return 0


if __name__ == "__main__":
    numre = [int(a) for a in sys.argv[1:]] or list(UTVALG)
    sys.exit(main(numre))
