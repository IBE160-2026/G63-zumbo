"""Henter og lagrer FHIs API-svar for influensa i mal 2 (story 8.1, SM-4).

Kjøres én gang for hånd, aldri fra testene:

    uv run python scripts/hent_influensa_mal2.py

Kjør fra `backend/`. Skriptet henter dimensjonslisten for tabell 724 og bruker
siste publiserte uke derfra. Så henter det influensa, alle aldersgrupper, for
2025/2026 og 2026/2027, med den samme forespørselen som appen sender. Svarene
lagres i `tests/fixtures/fhi/` med hentetidspunktet, i samme format som cachen
(AD-4). Kallene går gjennom `fhi.py` (AD-3).

Filene i testsettet (story 7.2) er fra en eldre FHI-oppdatering og blir ikke
rørt. Stopper hvis `updated` ikke er lik i de to svarene, så begge sesongene er
fra samme oppdatering.
"""

import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from backend import fhi
from backend.domene import Utvalg

MAPPE = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "fhi"
SESONGER = ("2025/2026", "2026/2027")


def filnavn(sesong: str) -> str:
    return f"mal2-influensa-{sesong.replace('/', '-')}-alle.json"


DIMENSJONSFIL = "mal2-724-dimensjoner.json"


def _nå() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _lagre(navn: str, svar: dict[str, Any], hentet: str) -> None:
    innhold = {"hentet": hentet, "svar": svar}
    tekst = json.dumps(innhold, ensure_ascii=False, indent=1) + "\n"
    (MAPPE / navn).write_text(tekst, encoding="utf-8")
    print(f"lagret {navn} (hentet {hentet}, updated {svar.get('updated')})")


def main() -> int:
    hentet = _nå()
    dimensjoner = fhi.hent_dimensjoner(724)
    siste = fhi.siste_publiserte_uke(dimensjoner)
    print(f"siste publiserte uke i tabell 724: {siste}")
    svar: dict[str, tuple[dict[str, Any], str]] = {}
    for sesong in SESONGER:
        tid = _nå()
        svar[sesong] = (fhi.hent(Utvalg(1, "influensa", sesong, "alle"), siste), tid)
    oppdatert = {s["updated"] for s, _ in svar.values()}
    if len(oppdatert) != 1:
        print(f"STOPP: ulik `updated` i svarene: {oppdatert}", file=sys.stderr)
        return 1
    _lagre(DIMENSJONSFIL, dimensjoner, hentet)
    for sesong, (s, tid) in svar.items():
        _lagre(filnavn(sesong), s, tid)
    return 0


if __name__ == "__main__":
    sys.exit(main())
