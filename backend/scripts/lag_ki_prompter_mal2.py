"""Lager promptene for de lagrede KI-forklaringene for mal 2 (story 8.1, SM-4).

Kjøres for hånd fra `backend/`:

    uv run python scripts/lag_ki_prompter_mal2.py

Prompten bygges med appens egen kode fra de lagrede API-svarene i testsettet:
`fhi.tolk`, `kontrollregler.vurder`, `kildehenvisning`, `tjeneste.pågår` og
`ki.lag_prompt_sammenligning`, de samme funksjonene `Tjeneste` bruker. Ingen
nøkkel, ingen kall til FHI og ingen kall til Anthropics API.

Svaret skrives av Claude Code via abonnementet, som i story 7.4 (Irenes
beslutning 7.12.2026). Skriptet lager fila med prompten og beholder et svar som
alt er skrevet. Er prompten endret, må svaret skrives på nytt.
"""

import json
import sys
from datetime import datetime
from pathlib import Path

from backend import fhi, ki, kontrollregler
from backend.domene import Dataserie, Regelutslag, Utvalg, kildehenvisning
from backend.tjeneste import pågår

BACKEND = Path(__file__).resolve().parent.parent
FIXTURES = BACKEND / "tests" / "fixtures"
MAPPE = FIXTURES / "ki" / "mal2"
MODELL = "Claude Opus 5.5 (claude-opus-5-5)"
DATO = {1: "10. desember 2026", 2: "10. desember 2026", 3: "10. desember 2026"}
"""Ny runde etter Irenes vurdering i `docs/sm4-vurdering.md` (første runde: 7. og 8. desember)."""
IKKE_SKREVET = "(Svaret er ikke skrevet ennå.)"
GYLDIGHET = (
    "Laget i samtale, ikke gyldig. Svaret ble skrevet i samme samtale som Irenes vurdering,\n"
    "  så det er ikke en ren kjøring av prompten. Se `docs/sm4-ny-runde.md` (Irenes\n"
    "  beslutning 12. desember 2026)"
)

UTVALG = {
    1: (
        "rsv",
        "testsett-06-rsv-2026-2027-alle.json",
        "testsett-05-rsv-2025-2026-alle.json",
    ),
    2: (
        "sars-cov-2",
        "testsett-10-sars-cov-2-2026-2027-alle.json",
        "testsett-09-sars-cov-2-2025-2026-alle.json",
    ),
    3: (
        "influensa",
        "mal2-influensa-2026-2027-alle.json",
        "mal2-influensa-2025-2026-alle.json",
    ),
}
"""Utvalgene for mal 2, alle aldersgrupper: virus, denne sesongen og forrige.
RSV og SARS-CoV-2 bruker svarene i testsettet (FHI oppdatert 26.11.2026).
Influensa er hentet 8.12.2026 med `scripts/hent_influensa_mal2.py` (FHI
oppdatert 3.12.2026), fordi testsettet ikke har influensa 2026/2027."""


def _sesong(
    virus: str, fil: str, sesong: str
) -> tuple[Dataserie, tuple[Regelutslag, ...], datetime]:
    lagret = json.loads((FIXTURES / "fhi" / fil).read_text(encoding="utf-8"))
    serie = fhi.tolk(lagret["svar"], Utvalg(1, virus, sesong, "alle"))
    return (
        serie,
        tuple(kontrollregler.vurder(serie)),
        datetime.fromisoformat(lagret["hentet"]),
    )


def prompt(nr: int) -> str:
    """Prompten appen lager for utvalg `nr` i dag."""
    virus, denne_fil, forrige_fil = UTVALG[nr]
    denne, utslag_d, hentet_d = _sesong(virus, denne_fil, "2026/2027")
    forrige, utslag_f, hentet_f = _sesong(virus, forrige_fil, "2025/2026")
    return ki.lag_prompt_sammenligning(
        ((denne, utslag_d), (forrige, utslag_f)),
        (
            kildehenvisning(denne.utvalg.tabell, hentet_d),
            kildehenvisning(forrige.utvalg.tabell, hentet_f),
        ),
        pågår=pågår(denne),
        minste_uker=kontrollregler.MINSTE_ANTALL_UKER,
    )


def fil(nr: int) -> Path:
    return MAPPE / f"{nr:02d}-{UTVALG[nr][0]}-2026-2027-mot-2025-2026-alle.md"


def main() -> int:
    MAPPE.mkdir(parents=True, exist_ok=True)
    for nr, (virus, _, _) in UTVALG.items():
        sti = fil(nr)
        svar = IKKE_SKREVET
        if sti.exists():
            gammel = sti.read_text(encoding="utf-8")
            if f"~~~~markdown\n{prompt(nr)}\n~~~~" in gammel:
                svar = gammel.rsplit("## Svar\n\n", 1)[1].strip()
        sti.write_text(
            f"# Mal 2, utvalg {nr}: {virus}, 2026/2027 mot 2025/2026, alle\n\n"
            f"- Modell: {MODELL} i Claude Code, via abonnementet\n"
            f"- Gyldighet: {GYLDIGHET}.\n"
            f"- Dato: {DATO[nr]}\n"
            "- Prompten er laget med `scripts/lag_ki_prompter_mal2.py`.\n\n"
            f"## Prompt\n\n~~~~markdown\n{prompt(nr)}\n~~~~\n\n## Svar\n\n{svar}\n",
            encoding="utf-8",
        )
        print(sti.relative_to(BACKEND), "svar skrevet" if svar != IKKE_SKREVET else "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
