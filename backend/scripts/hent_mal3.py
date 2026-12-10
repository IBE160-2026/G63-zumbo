"""Henter og lagrer FHIs API-svar for mal 3 (story 8.4).

Kjøres én gang for hånd, aldri fra testene:

    uv run python scripts/hent_mal3.py

Kjør fra `backend/`. For hver av tabell 724, 729 og 731 henter skriptet
dimensjonslisten og bruker siste publiserte uke derfra. Så henter det de seks
aldersgruppene for sesongen 2026/2027, med den samme forespørselen som appen
sender. Svarene lagres i `tests/fixtures/fhi/` med hentetidspunktet, i samme
format som cachen (AD-4). Kallene går gjennom `fhi.py` (AD-3).

Stopper uten å lagre noe hvis svarene for en tabell har ulik `updated`, så
alle gruppene for et virus er fra samme FHI-oppdatering. Hver tabell har sin
egen `updated` (3.12.2026: 724 kl. 11:36:13, 729 kl. 11:36:24 og 731 kl.
11:36:33 UTC).
"""

import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from backend import fhi
from backend.domene import ALDERSGRUPPER, VIRUS, Utvalg

MAPPE = Path(__file__).resolve().parent.parent / "tests" / "fixtures" / "fhi"
SESONG = "2026/2027"
GRUPPER = tuple(a for a in ALDERSGRUPPER if a != "alle")


def filnavn(virus: str, alder: str) -> str:
    alder = alder.replace("+", "pluss")
    return f"mal3-{virus}-{SESONG.replace('/', '-')}-{alder}.json"


def dimensjonsfil(tabell: int) -> str:
    return f"mal3-{tabell}-dimensjoner.json"


def _nå() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def main() -> int:
    lagres: list[tuple[str, dict[str, Any], str]] = []
    per_tabell: dict[int, set[str]] = {}
    for virus in VIRUS:
        tabell = Utvalg(1, virus, SESONG, "alle").tabell
        hentet = _nå()
        dimensjoner = fhi.hent_dimensjoner(tabell)
        siste = fhi.siste_publiserte_uke(dimensjoner)
        print(f"tabell {tabell}: siste publiserte uke {siste}")
        lagres.append((dimensjonsfil(tabell), dimensjoner, hentet))
        for alder in GRUPPER:
            tid = _nå()
            svar = fhi.hent(Utvalg(1, virus, SESONG, alder), siste)
            lagres.append((filnavn(virus, alder), svar, tid))
            per_tabell.setdefault(tabell, set()).add(svar["updated"])
    for tabell, oppdatert in per_tabell.items():
        print(f"tabell {tabell}: updated {sorted(oppdatert)}")
        if len(oppdatert) != 1:
            print(
                "STOPP: ulik `updated` i én tabell. Ingenting er lagret.",
                file=sys.stderr,
            )
            return 1
    for navn, svar, tid in lagres:
        tekst = json.dumps({"hentet": tid, "svar": svar}, ensure_ascii=False, indent=1)
        (MAPPE / navn).write_text(tekst + "\n", encoding="utf-8")
        print(f"lagret {navn} (hentet {tid})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
