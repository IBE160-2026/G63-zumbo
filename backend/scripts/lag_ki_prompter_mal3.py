"""Lager promptene for de lagrede KI-forklaringene for mal 3 (story 8.4, SM-4).

Kjøres for hånd fra `backend/`:

    uv run python scripts/lag_ki_prompter_mal3.py

Prompten bygges med appens egen kode fra de lagrede API-svarene for mal 3
(`fixtures/fhi/mal3-*`, FHIs oppdatering 3.12.2026): `fhi.tolk`,
`domene.periode`, `domene.gruppetall`, `kontrollregler.vurder_aldersgrupper`,
`kildehenvisning` og `ki.lag_prompt_aldersfordeling`, de samme funksjonene
`Tjeneste` bruker. Ingen nøkkel, ingen kall til FHI og ingen kall til
Anthropics API.

Svaret skrives av Claude Code via abonnementet, som i story 7.4 og for mal 2
(Irenes beslutning 8.12.2026). Skriptet lager fila med prompten og beholder et
svar som alt er skrevet. Er prompten endret, må svaret skrives på nytt.
"""

import json
import sys
from datetime import datetime
from pathlib import Path

from backend import fhi, ki, kontrollregler
from backend.domene import Utvalg, gruppetall, kildehenvisning, periode
from backend.tjeneste import GRUPPER

BACKEND = Path(__file__).resolve().parent.parent
FIXTURES = BACKEND / "tests" / "fixtures"
MAPPE = FIXTURES / "ki" / "mal3"
MODELL = "Claude Opus 5.5 (claude-opus-5-5)"
DATO = "10. desember 2026"
"""Ny runde etter Irenes vurdering i `docs/sm4-vurdering.md` (første runde: 8. desember)."""
IKKE_SKREVET = "(Svaret er ikke skrevet ennå.)"
GYLDIGHET = (
    "Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,\n"
    "  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes\n"
    "  beslutning 12. desember 2026)"
)
SESONG = "2026/2027"

UTVALG = {1: "influensa", 2: "rsv"}
"""Utvalgene for mal 3, sesongen 2026/2027: influensa (ingen regel slår inn) og
RSV (R1 slår inn for fem grupper)."""


def _fil(virus: str, alder: str) -> Path:
    alder = alder.replace("+", "pluss")
    return FIXTURES / "fhi" / f"mal3-{virus}-2026-2027-{alder}.json"


def prompt(nr: int) -> str:
    """Prompten appen lager for utvalg `nr` i dag."""
    virus = UTVALG[nr]
    serier, hentet = [], []
    for alder in GRUPPER:
        lagret = json.loads(_fil(virus, alder).read_text(encoding="utf-8"))
        serier.append(fhi.tolk(lagret["svar"], Utvalg(1, virus, SESONG, alder)))
        hentet.append(datetime.fromisoformat(lagret["hentet"]))
    uker = periode(serier)
    grupper = tuple(gruppetall(s, uker) for s in serier)
    utslag = kontrollregler.vurder_aldersgrupper(grupper)
    # Kilden med det eldste hentetidspunktet, som `Aldersfordeling.kilde`.
    kilde = kildehenvisning(serier[0].utvalg.tabell, min(hentet))
    return ki.lag_prompt_aldersfordeling(grupper, utslag, uker, kilde)


def fil(nr: int) -> Path:
    return MAPPE / f"{nr:02d}-{UTVALG[nr]}-2026-2027-aldersgrupper.md"


def main() -> int:
    MAPPE.mkdir(parents=True, exist_ok=True)
    for nr, virus in UTVALG.items():
        sti = fil(nr)
        svar = IKKE_SKREVET
        if sti.exists():
            gammel = sti.read_text(encoding="utf-8")
            if f"~~~~markdown\n{prompt(nr)}\n~~~~" in gammel:
                svar = gammel.rsplit("## Svar\n\n", 1)[1].strip()
        sti.write_text(
            f"# Mal 3, utvalg {nr}: {virus}, 2026/2027, aldersgruppene\n\n"
            f"- Modell: {MODELL} i Claude Code, via abonnementet\n"
            f"- Gyldighet: {GYLDIGHET}.\n"
            f"- Dato: {DATO}\n"
            "- Prompten er laget med `scripts/lag_ki_prompter_mal3.py`.\n\n"
            f"## Prompt\n\n~~~~markdown\n{prompt(nr)}\n~~~~\n\n## Svar\n\n{svar}\n",
            encoding="utf-8",
        )
        print(sti.relative_to(BACKEND), "svar skrevet" if svar != IKKE_SKREVET else "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
