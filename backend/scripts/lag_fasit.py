# /// script
# requires-python = ">=3.12"
# dependencies = ["openpyxl"]
# ///
"""Skriver Irenes fasit fra regnearkene i `fasit-inn/` som JSON (story 7.1–7.2).

Kjøres for hånd fra `backend/`, aldri fra testene:

    uv run --script scripts/lag_fasit.py

Skriptet leser bare FHIs tall i radene over rad 30 og regner ingenting om. Det
legger sammen radene etter reglene i `skjema.md` (influensa = A + B, RSV alle
aldre = A + B + Ukjent, RSV 80+ og SARS-CoV-2 er én rad) og stopper hvis
summene ikke er de samme som i Irenes utregning fra rad 30 eller i `skjema.md`.
`openpyxl` er bare en avhengighet for dette skriptet, ikke for appen.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

import openpyxl

BACKEND = Path(__file__).resolve().parent.parent
FASIT_INN = BACKEND.parent / "fasit-inn"
MAPPE = BACKEND / "tests" / "fixtures" / "testsett"
SISTE_UKE = (2026, 46)
KILDE = (
    "Hentet manuelt fra statistikk.fhi.no 1.12.2026 (Statistikk per "
    "sykdomstilfelle, Non-Sentinel). FHI sist oppdatert 26.11.2026."
)

# nr: (virus, sesong, aldersgruppe, regneark, radene som legges sammen, regel)
UTVALG = {
    1: ("influensa", "2024/2025", "alle", "influensa-alle.xlsx",
        ("Influensa A", "Influensa B"), "Influensa = A + B"),
    2: ("influensa", "2025/2026", "alle", "influensa-alle.xlsx",
        ("Influensa A", "Influensa B"), "Influensa = A + B"),
    3: ("influensa", "2025/2026", "0-4", "influensa-0-4-aar.xlsx",
        ("Influensa A", "Influensa B"), "Influensa = A + B"),
    4: ("rsv", "2024/2025", "alle", "rsv-alle.xlsx",
        ("A", "B", "Ukjent"), "RSV alle aldre = A + B + Ukjent"),
    5: ("rsv", "2025/2026", "alle", "rsv-alle.xlsx",
        ("A", "B", "Ukjent"), "RSV alle aldre = A + B + Ukjent"),
    6: ("rsv", "2026/2027", "alle", "rsv-alle.xlsx",
        ("A", "B", "Ukjent"), "RSV alle aldre = A + B + Ukjent"),
    7: ("rsv", "2026/2027", "80+", "rsv-80-aar.xlsx",
        ("RS-virus (A+B)",), "RSV 80+ er allerede én rad, «RS-virus (A+B)»"),
    8: ("sars-cov-2", "2024/2025", "alle", "sars-cov-2-alle.xlsx",
        (None,), "SARS-CoV-2 er én rad"),
    9: ("sars-cov-2", "2025/2026", "alle", "sars-cov-2-alle.xlsx",
        (None,), "SARS-CoV-2 er én rad"),
    10: ("sars-cov-2", "2026/2027", "alle", "sars-cov-2-alle.xlsx",
         (None,), "SARS-CoV-2 er én rad"),
}  # fmt: skip


def sesongens_uker(sesong: str) -> list[str]:
    """Uke 40 til uke 20, men ikke etter siste uke i fasiten."""
    år = int(sesong[:4])
    siste_i_året = 53 if date(år, 12, 28).isocalendar()[1] == 53 else 52
    uker = [(år, u) for u in range(40, siste_i_året + 1)]
    uker += [(år + 1, u) for u in range(1, 21)]
    return [f"{å}-w{u:02d}" for å, u in uker if (å, u) <= SISTE_UKE]


def les_ark(fil: str) -> dict[str | None, dict[str, dict[str, float]]]:
    """{rad: {måltall: {uke: tall}}} fra FHIs tall over rad 30."""
    ark = openpyxl.load_workbook(FASIT_INN / fil, data_only=True).worksheets[0]
    rader = list(ark.iter_rows(min_row=1, max_row=29, values_only=True))
    topp = next(r for r in rader if any(_er_uke(v) for v in r))
    kolonner = {i: v for i, v in enumerate(topp) if _er_uke(v)}
    første = min(kolonner)
    tall: dict[str | None, dict[str, dict[str, float]]] = {}
    navn: str | None = None
    for rad in rader:
        måltall = rad[første - 1]
        if måltall not in ("Påvisninger", "Testede", "Andel (%)"):
            continue
        if første == 3 and rad[1] is not None:
            navn = rad[1]
        tall.setdefault(navn, {})[måltall] = {
            uke: rad[i] for i, uke in kolonner.items()
        }
    return tall


def _er_uke(verdi: object) -> bool:
    return isinstance(verdi, str) and re.fullmatch(r"\d{4}-w\d{2}", verdi) is not None


def utregning(fil: str, sesong: str, alder: str) -> dict[str, object]:
    """Irenes utregning fra rad 30 for utvalget: {radnavn: verdi}."""
    ark = openpyxl.load_workbook(FASIT_INN / fil, data_only=True).worksheets[0]
    rader = list(ark.iter_rows(min_row=30, values_only=True))
    overskrifter = rader[0]
    etikett = sesong if alder == "alle" else f"{sesong} {alder}"
    kol = next(
        i
        for i, v in enumerate(overskrifter)
        if isinstance(v, str)
        and etikett in v
        and (alder != "alle" or "alle aldre" in v)
    )
    return {r[0]: r[kol] for r in rader[1:] if r[0]}


def forventet_fra_skjema() -> dict[int, tuple[list[str], int, int]]:
    tekst = (FASIT_INN / "skjema.md").read_text(encoding="utf-8")
    svar = {}
    for linje in tekst.splitlines():
        celler = [c.strip() for c in linje.strip("|").split("|")]
        if len(celler) == 8 and celler[0].isdigit():
            tall = re.search(r"([\d ]+) påvisninger, ([\d ]+) testede", celler[5])
            assert tall, linje
            varsel = [] if celler[7] == "Ingen" else celler[7].split(", ")
            svar[int(celler[0])] = (
                varsel,
                int(tall[1].replace(" ", "")),
                int(tall[2].replace(" ", "")),
            )
    return svar


def lag(nr: int, skjema: dict[int, tuple[list[str], int, int]]) -> dict[str, object]:
    virus, sesong, alder, fil, radnavn, regel = UTVALG[nr]
    ark = les_ark(fil)
    uker = []
    for uke in sesongens_uker(sesong):
        påvisninger = sum(int(ark[n]["Påvisninger"][uke]) for n in radnavn)
        testede = {int(ark[n]["Testede"][uke]) for n in radnavn}
        assert len(testede) == 1, f"utvalg {nr} {uke}: ulike testede {testede}"
        testet = testede.pop()
        fhi_andel = sum(float(ark[n]["Andel (%)"][uke]) for n in radnavn)
        andel = round(påvisninger / testet * 100, 4)
        # FHIs andel per rad er avrundet til to desimaler.
        assert abs(andel - fhi_andel) <= 0.005 * len(radnavn) + 1e-9, (nr, uke)
        uker.append(
            {"uke": uke, "påvisninger": påvisninger, "testede": testet, "andel": andel}
        )
    sum_påvisninger = sum(u["påvisninger"] for u in uker)
    sum_testede = sum(u["testede"] for u in uker)
    varsel, skjema_påvisninger, skjema_testede = skjema[nr]
    utr = utregning(fil, sesong, alder)
    assert (sum_påvisninger, sum_testede) == (skjema_påvisninger, skjema_testede), nr
    assert (utr["Sum påvisninger (R1)"], utr["Sum testede"]) == (
        sum_påvisninger,
        sum_testede,
    ), (nr, utr)
    assert utr["Uker i sesongen"] == len(uker), nr
    regneark_varsel = [str(k).split(":")[0] for k, v in utr.items() if v == "VARSEL"]
    assert regneark_varsel == varsel, (nr, regneark_varsel, varsel)
    return {
        "nr": nr,
        "virus": virus,
        "sesong": sesong,
        "aldersgruppe": alder,
        "kilde": KILDE,
        "hentet": "2026-12-01",
        "fhi_sist_oppdatert": "2026-11-26",
        "regneark": f"fasit-inn/{fil}",
        "regel_for_tallene": regel,
        "andel": "Påvisninger delt på testede, ganget med 100, med fire desimaler.",
        "uker": uker,
        "sum": {"uker": len(uker), "påvisninger": sum_påvisninger,
                "testede": sum_testede},
        "forventet_varsel": varsel,
    }  # fmt: skip


def filnavn(nr: int) -> str:
    virus, sesong, alder, *_ = UTVALG[nr]
    alder = alder.replace("+", "pluss")
    return f"{nr:02d}-{virus}-{sesong.replace('/', '-')}-{alder}.json"


def main() -> int:
    MAPPE.mkdir(exist_ok=True)
    skjema = forventet_fra_skjema()
    assert set(skjema) == set(UTVALG)
    for nr in UTVALG:
        innhold = lag(nr, skjema)
        tekst = json.dumps(innhold, ensure_ascii=False, indent=1) + "\n"
        (MAPPE / filnavn(nr)).write_text(tekst, encoding="utf-8")
        print(
            f"lagret {filnavn(nr)}: {innhold['sum']}, varsel {innhold['forventet_varsel']}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
