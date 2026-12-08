"""Tall, uker og kilder slik siden viser dem (arkitektur §4).

All formatering for visning står her, og bare her. `web` bruker funksjonene som
Jinja2-filtre, og `ki` bruker de samme funksjonene når prompten fylles ut, slik
at KI-en får de samme tallene som tabellen (Irenes beslutning på #23).

Modulen er ren: den importerer bare `domene` og standardbiblioteket.
"""

from collections.abc import Sequence
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal
from zoneinfo import ZoneInfo

from backend.domene import (
    ALDERSGRUPPER,
    ANTALL_UKER_I_PERIODEN,
    MALER,
    VIRUS,
    Gruppetall,
    Kildehenvisning,
    Uke,
    Utvalg,
)

NORSK_TID = ZoneInfo("Europe/Oslo")
"""Hentetidspunktet vises i norsk tid (AD-5). Lagret tid er UTC."""

HARDT_MELLOMROM = "\u00a0"
"""Mellomrom som ikke brytes, i tall og foran «%» (arkitektur §4)."""


def tall(verdi: int | None) -> str:
    """«1 210» med mellomrom som tusenskille. `None` er en skjult verdi (FR-11)."""
    if verdi is None:
        return "skjult"
    return f"{verdi:,}".replace(",", HARDT_MELLOMROM)


def avrundet(verdi: float) -> Decimal:
    """Andelen med én desimal, avrundet halvt opp. Brukes av både tabellen og
    grafen, så de viser samme tall."""
    return Decimal(repr(verdi)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)


def andel(verdi: float | None) -> str:
    """«20,8 %» med én desimal, avrundet halvt opp. `None` blir «mangler»."""
    if verdi is None:
        return "mangler"
    return f"{avrundet(verdi)}".replace(".", ",") + HARDT_MELLOMROM + "%"


def andelstekst(verdi: Uke) -> str:
    """Andelen i en uke slik tabellen viser den.

    «mangler» bare når et tall er skjult eller mangler (FR-11). En uke med
    0 tester har kjente tall, men andelen kan ikke regnes ut (Irenes beslutning
    24.11.2026). Er antall tester 0 og antall positive skjult, er et tall skjult,
    og uka viser «mangler».
    """
    if verdi.andel is not None or verdi.manglende:
        return andel(verdi.andel)
    return "kan ikke regnes ut"


def uke(verdi: Uke) -> str:
    """«uke 50»."""
    return f"uke {verdi.ukenummer}"


def utvalgstekst(verdi: Utvalg) -> str:
    """«Influensa, sesongen 2025/2026, alle aldersgrupper» (FR-9)."""
    alder = ALDERSGRUPPER[verdi.aldersgruppe].etikett
    return f"{VIRUS[verdi.virus].navn}, sesongen {verdi.sesong}, {alder[0].lower()}{alder[1:]}"


def tidspunkt(verdi: datetime) -> str:
    """«20.11.2026 kl. 14:05» i norsk tid (AD-5)."""
    return verdi.astimezone(NORSK_TID).strftime("%d.%m.%Y kl. %H:%M")


def kildetekst(kilde: Kildehenvisning) -> str:
    """Kildehenvisningen slik den står under grafen (FR-12).

    «Kilde: … Tabell 724 «RESPIaggr Influensa antall og andel». Hentet
    20.11.2026 kl. 14:05.» Den samme teksten brukes ved KI-forklaringen (FR-20).
    """
    return (
        f"{kilde.kildetekst} Tabell {kilde.tabell} «{kilde.tabellnavn}». "
        f"Hentet {tidspunkt(kilde.hentet)}."
    )


def endring(fra: Uke, til: Uke) -> str:
    """Endringen i andel fra uka `fra` til uka `til`, med begge andelene i
    parentes som i mal 2: «opp 2,1 prosentpoeng (5,3 % mot 3,2 %)», «ned 0,4
    prosentpoeng (2,8 % mot 3,2 %)» eller «uendret (3,2 % mot 3,2 %)» (FR-30,
    Irenes beslutning 8.12.2026). Den første andelen er alltid uka `til`.

    Regnes av de avrundede andelene, så tallet stemmer med tabellen. Teksten er
    nøytral og sier ikke om endringen er stor (PRD kapittel 8). Mangler en av
    ukene andel, er svaret «kan ikke regnes ut».
    """
    if fra.andel is None or til.andel is None:
        return "kan ikke regnes ut"
    tall_ = f"({andel(til.andel)} mot {andel(fra.andel)})"
    forskjell = avrundet(til.andel) - avrundet(fra.andel)
    if forskjell == 0:
        return f"uendret {tall_}"
    retning = "opp" if forskjell > 0 else "ned"
    tall = f"{abs(forskjell)}".replace(".", ",")
    return f"{retning} {tall}{HARDT_MELLOMROM}prosentpoeng {tall_}"


def spørsmål(verdi: Utvalg) -> str:
    """Hele spørsmålet for malen, for eksempel «Vis andel positive tester for
    influensa i sesongen 2025/2026» (FR-1).

    Virusnavnet får liten forbokstav inne i setningen, men forkortelser som
    «RSV» og «SARS-CoV-2» skrives som de er.
    """
    navn = VIRUS[verdi.virus].navn
    if navn[1:].islower():
        navn = navn[0].lower() + navn[1:]
    return MALER[verdi.mal].spørsmål.format(virus=navn, sesong=verdi.sesong)


def forskjell(denne: Uke, forrige: Uke) -> str:
    """Forskjellen mellom sesongene i samme uke i sesongen, med begge andelene i
    parentes (FR-23, Irenes beslutning 7.12.2026): «2,1 prosentpoeng høyere enn
    forrige sesong (5,3 % mot 3,2 %)», «… lavere …» eller «lik forrige sesong
    (3,2 % mot 3,2 %)». Den første andelen er denne sesongen.

    Regnes av de avrundede andelene, så tallene stemmer med tabellen. Teksten er
    nøytral (PRD kapittel 8). Mangler en av ukene andel, er svaret «kan ikke
    regnes ut».
    """
    if denne.andel is None or forrige.andel is None:
        return "kan ikke regnes ut"
    tall_ = f"({andel(denne.andel)} mot {andel(forrige.andel)})"
    differanse = avrundet(denne.andel) - avrundet(forrige.andel)
    if differanse == 0:
        return f"lik forrige sesong {tall_}"
    retning = "høyere" if differanse > 0 else "lavere"
    verdi = f"{abs(differanse)}".replace(".", ",")
    return f"{verdi}{HARDT_MELLOMROM}prosentpoeng {retning} enn forrige sesong {tall_}"


def periodetekst(uker: Sequence[tuple[int, int]]) -> str:
    """Perioden i mal 3 som «uke 45–48», eller «uke 48» for én uke (FR-33).
    Over nyttår står ukenumrene som de er, for eksempel «uke 51–2»."""
    if not uker:
        return ""
    if len(uker) == 1:
        return f"uke {uker[0][1]}"
    return f"uke {uker[0][1]}–{uker[-1][1]}"


def periode(uker: Sequence[tuple[int, int]]) -> str:
    """Perioden med antall uker når den er kortere enn 4, for eksempel «uke
    40–41 (2 uker med tall så langt)» (FR-33)."""
    tekst = periodetekst(uker)
    if 0 < len(uker) < ANTALL_UKER_I_PERIODEN:
        antall = "1 uke" if len(uker) == 1 else f"{len(uker)} uker"
        tekst += f" ({antall} med tall så langt)"
    return tekst


def gruppelinje(gruppe: Gruppetall) -> str:
    """Én linje per aldersgruppe i prompten for mal 3, med de samme tallene som
    tabellen: «0–4 år: 1 234 tester i sum, 56 positive i sum, 4,5 %» (FR-33).
    En usikker gruppe får «(usikker)» til slutt."""
    navn = ALDERSGRUPPER[gruppe.aldersgruppe].etikett
    linje = (
        f"{navn}: {tall(gruppe.tester)} tester i sum, "
        f"{tall(gruppe.positive)} positive i sum, {andel(gruppe.andel)}"
    )
    return linje + (" (usikker)" if gruppe.usikker else "")
