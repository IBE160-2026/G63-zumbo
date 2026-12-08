"""KI-forklaringen fra Claude, med tre utfall (FR-20, FR-22, NFR-1, AD-6).

Den eneste modulen som importerer `anthropic`. `forklar` gir alltid ett av tre
utfall og kaster aldri videre:

- `Forklaring(tekst)`: Claude svarte med en forklaring.
- `ManglerNøkkel`: ingen KI-nøkkel er satt. Da kalles ikke Claude.
- `KiFeil`: Claude svarte ikke, eller svaret kunne ikke brukes.

Teksten brukeren ser for `ManglerNøkkel` og `KiFeil` står i malene (FR-22).
Prompten i `prompts/forklaring.md` får bare utvalget, ukene, regelutslagene og
kildehenvisningen. Tallene for hver uke er de samme som i tabellen (Irenes
beslutning på #23), men skjulte tall og andeler som mangler, er skrevet
tydeligere for KI-en (Irenes beslutning før merge av PR #66).
"""

import hashlib
import json
import logging
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any

import anthropic

from backend.config import Innstillinger
from backend.domene import (
    ALDERSGRUPPER,
    VIRUS,
    Dataserie,
    Gruppetall,
    Kildehenvisning,
    Regelutslag,
    Uke,
)
from backend.formatering import (
    andelstekst,
    avrundet,
    gruppelinje,
    kildetekst,
    periode,
    tall,
    uke,
    utvalgstekst,
)

logger = logging.getLogger(__name__)

PROMPT = Path(__file__).parent / "prompts" / "forklaring.md"
PROMPT_MAL2 = Path(__file__).parent / "prompts" / "forklaring-mal2.md"
PROMPT_MAL3 = Path(__file__).parent / "prompts" / "forklaring-mal3.md"
"""Prompten for mal 3 (FR-33). Egen fil med reglene fra mal 1 og tre regler for
aldersgruppene (Irenes beslutning 8.12.2026)."""
"""Prompten for mal 2 (FR-23). Egen fil, så prompten for mal 1 er uendret
(Irenes beslutning 7.12.2026)."""

INFLUENSA_UTBRUDD = 10
"""FHIs utbruddsgrense for influensa: 10 % positive av testede (FR-23)."""

RETNING_INFLUENSA = (
    "Andelen positive for influensa i sesongen {sesong} har ikke vært 10 % eller "
    "mer i noen uke ennå. Usikre uker er ikke tatt med. Ikke skriv at andelen i "
    "denne sesongen går opp eller ned. Beskriv bare tallene."
)
RETNING_FÅ_UKER = (
    "Sesongen {sesong} har bare {uker} med tall. Ikke skriv noe om retning i "
    "denne sesongen, for eksempel at andelen går opp eller ned, før sesongen har "
    "minst {minst} uker med tall. Beskriv bare tallene."
)
RETNING_FRI = "Du kan beskrive om andelen i sesongen {sesong} går opp eller ned."
"""Tekstene til regelen om retning i prompten for mal 2 (FR-23, Irenes beslutning
7.12.2026). Koden velger én av dem i `retningsregel`."""

MAKS_TOKENS = 4096
"""Forklaringen er høyst 120 ord. Resten gir plass til tenkingen, som er på som
standard i `claude-haiku-5-5`. Når grensen nås, blir utfallet `KiFeil`."""

INNSATS = "low"
"""`effort` for Claude. En kort forklaring av noen tall trenger lite tenking."""

TIDSGRENSE = 15.0
"""Sekunder per forsøk. Med ett nytt forsøk kan kallet ta drøyt 30 sekunder i
alt. Siden venter likevel ikke på KI-en, for forklaringen hentes for seg
(NFR-2, AD-9)."""

FORSØK_PÅ_NYTT = 1
"""Antall nye forsøk SDK-en gjør ved nettverksfeil, 429 og 5xx."""

UKEFORMAT = 1
"""Versjonen av måten ukene skrives for KI-en (`ukelinje`). Den er med i
nøkkelen, så øk tallet når formatet endres. Da lages det ny forklaring
automatisk, og `.cache/ki/` trenger ikke slettes for hånd."""


@dataclass(frozen=True)
class Forklaring:
    """Forklaringen Claude skrev."""

    tekst: str


@dataclass(frozen=True)
class ManglerNøkkel:
    """Ingen KI-nøkkel er satt, så Claude ble ikke kalt (FR-22, NFR-1)."""


@dataclass(frozen=True)
class KiFeil:
    """Claude svarte ikke, eller svaret kunne ikke brukes (FR-22)."""


Utfall = Forklaring | ManglerNøkkel | KiFeil


def ukelinje(verdi: Uke) -> str:
    """Én uke slik KI-en får den.

    Tallene er de samme som i tabellen («1 210», «20,8 %»), men ordene er
    tydeligere når et tall er skjult eller andelen ikke finnes (Irenes beslutning
    før merge av PR #66):

    - «uke 50: 1 210 tester, 252 positive, 20,8 %»
    - «uke 3: skjult antall tester, 5 positive, andel mangler»
    - «uke 41: 0 tester, 0 positive, andel kan ikke regnes ut»
    """
    tester = (
        "skjult antall tester"
        if verdi.tester is None
        else f"{tall(verdi.tester)} tester"
    )
    positive = (
        "skjult antall positive"
        if verdi.positive is None
        else f"{tall(verdi.positive)} positive"
    )
    andel = andelstekst(verdi)
    if verdi.andel is None:
        andel = f"andel {andel}"
    return f"{uke(verdi)}: {tester}, {positive}, {andel}"


@cache
def _mal() -> str:
    return PROMPT.read_text(encoding="utf-8")


@cache
def _mal2() -> str:
    return PROMPT_MAL2.read_text(encoding="utf-8")


@cache
def _mal3() -> str:
    return PROMPT_MAL3.read_text(encoding="utf-8")


def retningsregel(denne: Dataserie, pågår: bool, minste_uker: int) -> str:
    """Regelen om retning for sesongen som pågår i mal 2 (FR-23, Irenes
    beslutning 7.12.2026).

    - Influensa: ingen retning så lenge ingen uke har hatt 10 % eller mer (FHIs
      utbruddsgrense, ECDC om trender på basisnivå). Usikre uker teller ikke,
      og andelen sjekkes avrundet til én desimal, slik tabellen viser den
      (Irenes beslutning 8.12.2026).
    - RSV og SARS-CoV-2: ingen retning før sesongen har minst 3 uker med tall,
      samme grense og samme telling som R4 (uker som ikke er manglende).

    Er sesongen avsluttet (`pågår` er usann), gjelder ingen av grensene.
    `minste_uker` er grensen i R4, som `tjeneste` sender med, så `ki` ikke
    importerer `kontrollregler` (arkitektur §2).
    """
    sesongnavn = denne.utvalg.sesong
    if not pågår:
        return RETNING_FRI.format(sesong=sesongnavn)
    if denne.utvalg.virus == "influensa":
        høyest = max(
            (
                avrundet(u.andel)
                for u in denne.uker
                if u.andel is not None and not u.usikker
            ),
            default=0,
        )
        if høyest < INFLUENSA_UTBRUDD:
            return RETNING_INFLUENSA.format(sesong=sesongnavn)
        return RETNING_FRI.format(sesong=sesongnavn)
    med_tall = sum(1 for u in denne.uker if not u.manglende)
    if med_tall < minste_uker:
        uker = "1 uke" if med_tall == 1 else f"{med_tall} uker"
        return RETNING_FÅ_UKER.format(sesong=sesongnavn, uker=uker, minst=minste_uker)
    return RETNING_FRI.format(sesong=sesongnavn)


def lag_prompt(
    serie: Dataserie, regelutslag: Iterable[Regelutslag], kilde: Kildehenvisning
) -> str:
    """Fyller ut prompten med utvalget, ukene, regelutslagene og kilden.

    Hver uke står på én linje, med de samme tallene som tabellen (`ukelinje`). Hvert regelutslag står
    på én linje med setningen fra varselet. Uten regelutslag står det ingenting
    der, slik prompten sier.
    """
    return _mal().format(
        utvalg=utvalgstekst(serie.utvalg),
        uker="\n".join(ukelinje(u) for u in serie.uker),
        regelutslag="\n".join(f"- {r.tekst}" for r in regelutslag),
        kildehenvisning=kildetekst(kilde),
    )


def lag_prompt_sammenligning(
    sesonger: Sequence[tuple[Dataserie, Sequence[Regelutslag]]],
    kilder: Sequence[Kildehenvisning | None],
    pågår: bool,
    minste_uker: int,
) -> str:
    """Fyller ut prompten for mal 2: denne sesongen og forrige (FR-23, Irenes
    beslutning 7.12.2026).

    Prompten i `prompts/forklaring-mal2.md` har reglene fra mal 1 og fire regler
    for sammenligningen. Ukene står i én blokk per sesong med samme linjer som i
    mal 1, hvert regelutslag sier hvilken sesong det gjelder (FR-24), og regelen
    om retning er valgt av `retningsregel`.
    """
    if len(sesonger) != 2:
        raise ValueError("mal 2 trenger nøyaktig to sesonger")
    (denne, _), (forrige, _) = sesonger
    u = denne.utvalg
    alder = ALDERSGRUPPER[u.aldersgruppe].etikett
    utvalg = (
        f"{VIRUS[u.virus].navn}, {alder[0].lower()}{alder[1:]}: denne sesongen "
        f"({denne.utvalg.sesong}) sammenlignet med forrige sesong "
        f"({forrige.utvalg.sesong}), uke for uke fra uke 40"
    )
    uker = "\n\n".join(
        f"Sesongen {serie.utvalg.sesong}:\n"
        + "\n".join(ukelinje(x) for x in serie.uker)
        for serie, _ in sesonger
    )
    regelutslag = "\n".join(
        f"- Sesongen {serie.utvalg.sesong}: {r.tekst}"
        for serie, utslag in sesonger
        for r in utslag
    )
    return _mal2().format(
        retningsregel=retningsregel(denne, pågår, minste_uker),
        utvalg=utvalg,
        uker=uker,
        regelutslag=regelutslag,
        # Kilden for hver sesong, med hver sin hentetid.
        kildehenvisning="\n".join(
            f"Sesongen {serie.utvalg.sesong}: {kildetekst(kilde)}"
            for (serie, _), kilde in zip(sesonger, kilder, strict=True)
            if kilde is not None
        ),
    )


def nøkkel_sammenligning(
    sesonger: Sequence[tuple[Dataserie, Sequence[Regelutslag]]],
    prompt: str,
    modell: str,
) -> str:
    """Nøkkelen til en lagret forklaring for mal 2 (AD-7). Som `nøkkel`, men med
    begge sesongene, `mal: 2` og hele den utfylte prompten, så også regelen om
    retning og tekstene rundt tallene er med. Hentetidspunktet står i prompten
    for mal 2, så en ny henting gir ny forklaring."""
    innhold = {
        "mal": 2,
        "sesonger": [_innhold(s, r) for s, r in sesonger],
        "prompt": prompt,
        "ukeformat": UKEFORMAT,
        "modell": modell,
    }
    kanonisk = json.dumps(
        innhold, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    )
    return hashlib.sha256(kanonisk.encode("utf-8")).hexdigest()


def lag_prompt_aldersfordeling(
    grupper: Sequence[Gruppetall],
    regelutslag: Sequence[tuple[str, Regelutslag]],
    uker: Sequence[tuple[int, int]],
    kilde: Kildehenvisning,
) -> str:
    """Fyller ut prompten for mal 3: andelen for hver aldersgruppe i perioden
    (FR-33, Irenes beslutning 8.12.2026).

    Hver gruppe står på én linje med de samme tallene som tabellen
    (`gruppelinje`), og hvert regelutslag begynner med gruppa (FR-34).
    """
    if not grupper:
        raise ValueError("mal 3 trenger minst én aldersgruppe")
    u = grupper[0].serie.utvalg
    utvalg = (
        f"{VIRUS[u.virus].navn}, sesongen {u.sesong}: andel positive for hver "
        f"aldersgruppe, samlet for {periode(uker)}"
    )
    return _mal3().format(
        utvalg=utvalg,
        grupper="\n".join(gruppelinje(g) for g in grupper),
        regelutslag="\n".join(
            f"- {ALDERSGRUPPER[gruppe].etikett}: {r.tekst}" for gruppe, r in regelutslag
        ),
        kildehenvisning=kildetekst(kilde),
    )


def nøkkel_aldersfordeling(
    grupper: Sequence[Gruppetall], prompt: str, modell: str
) -> str:
    """Nøkkelen til en lagret forklaring for mal 3 (AD-7). Som for mal 2: med
    ukene i perioden for hver gruppe, `mal: 3` og hele den utfylte prompten."""
    innhold = {
        "mal": 3,
        "grupper": [_innhold(g.serie, ()) for g in grupper],
        "prompt": prompt,
        "ukeformat": UKEFORMAT,
        "modell": modell,
    }
    kanonisk = json.dumps(
        innhold, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    )
    return hashlib.sha256(kanonisk.encode("utf-8")).hexdigest()


def _innhold(serie: Dataserie, regelutslag: Iterable[Regelutslag]) -> dict[str, Any]:
    """Utvalget, ukene og regelutslagene for én sesong i nøkkelen (AD-7)."""
    u = serie.utvalg
    return {
        "utvalg": {
            "mal": u.mal,
            "virus": u.virus,
            "sesong": u.sesong,
            "aldersgruppe": u.aldersgruppe,
        },
        "uker": [[x.år, x.ukenummer, x.tester, x.positive] for x in serie.uker],
        "regelutslag": [[r.regel, r.tekst] for r in regelutslag],
    }


def nøkkel(serie: Dataserie, regelutslag: Iterable[Regelutslag], modell: str) -> str:
    """Nøkkelen til en lagret forklaring (AD-7).

    SHA-256 av kanonisk JSON (`sort_keys=True`) med utvalget, de tolkede ukene,
    regelutslagene, innholdet i promptfila, versjonen av ukeformatet
    (`UKEFORMAT`) og modellnavnet. Hentetidspunktet er ikke med, så de samme
    tallene gir samme nøkkel også etter en ny henting. Prompten ber KI-en ikke
    nevne hentetidspunktet, så en gjenbrukt forklaring viser ikke et gammelt
    tidspunkt. Endrede tall, en endret prompt, et nytt ukeformat eller en annen
    modell gir ny nøkkel.
    """
    u = serie.utvalg
    innhold = {
        "utvalg": {
            "mal": u.mal,
            "virus": u.virus,
            "sesong": u.sesong,
            "aldersgruppe": u.aldersgruppe,
        },
        "uker": [[x.år, x.ukenummer, x.tester, x.positive] for x in serie.uker],
        "regelutslag": [[r.regel, r.tekst] for r in regelutslag],
        "prompt": _mal(),
        "ukeformat": UKEFORMAT,
        "modell": modell,
    }
    kanonisk = json.dumps(
        innhold, sort_keys=True, ensure_ascii=False, separators=(",", ":")
    )
    return hashlib.sha256(kanonisk.encode("utf-8")).hexdigest()


def _tekst(svar: Any) -> str | None:
    """Teksten i svaret, eller `None` når svaret ikke er en hel forklaring."""
    if getattr(svar, "stop_reason", None) != "end_turn":
        return None
    deler = [
        blokk.text
        for blokk in getattr(svar, "content", None) or []
        if getattr(blokk, "type", None) == "text"
    ]
    tekst = "".join(deler).strip()
    return tekst or None


def forklar(
    serie: Dataserie,
    regelutslag: Iterable[Regelutslag],
    kilde: Kildehenvisning,
    innstillinger: Innstillinger,
    ny_klient: Callable[..., Any] | None = None,
) -> Utfall:
    """Ber Claude forklare tallene for ett utvalg (AD-6).

    Uten nøkkel kalles ikke Claude, og utfallet er `ManglerNøkkel`. Ellers lages
    klienten med eksplisitt `api_key=`, slik at SDK-en aldri leter etter nøkler
    andre steder, og modellen er `innstillinger.anthropic_model`. Alle feil, også
    uventede, blir `KiFeil`, og bare feiltypen logges, aldri nøkkelen.

    `ny_klient` er `anthropic.Anthropic` når den er `None`. Testene sender inn
    en falsk klient og kaller aldri Claude på ekte (AD-10).
    """
    if not innstillinger.anthropic_api_key:
        return ManglerNøkkel()
    try:
        prompt = lag_prompt(serie, regelutslag, kilde)
    except Exception as feil:  # noqa: BLE001 – forklar skal aldri kaste (AD-6)
        logger.info("KI-forklaringen feilet: %s", type(feil).__name__)
        return KiFeil()
    return forklar_prompt(prompt, innstillinger, ny_klient)


def forklar_prompt(
    prompt: str,
    innstillinger: Innstillinger,
    ny_klient: Callable[..., Any] | None = None,
) -> Utfall:
    """Sender en ferdig utfylt prompt til Claude. Brukes av `forklar` (mal 1)
    og av forklaringen for mal 2. Virker ellers som `forklar`, og kaster ikke."""
    nøkkel = innstillinger.anthropic_api_key
    if not nøkkel:
        return ManglerNøkkel()
    try:
        # `with` lukker forbindelsene til klienten etter hvert kall.
        with (ny_klient or anthropic.Anthropic)(
            api_key=nøkkel, timeout=TIDSGRENSE, max_retries=FORSØK_PÅ_NYTT
        ) as klient:
            svar = klient.messages.create(
                model=innstillinger.anthropic_model,
                max_tokens=MAKS_TOKENS,
                output_config={"effort": INNSATS},
                messages=[{"role": "user", "content": prompt}],
            )
        tekst = _tekst(svar)
    except anthropic.APIStatusError as feil:
        logger.info(
            "KI-forklaringen feilet: %s (%s)", type(feil).__name__, feil.status_code
        )
        return KiFeil()
    except Exception as feil:  # noqa: BLE001 – forklar skal aldri kaste (AD-6)
        logger.info("KI-forklaringen feilet: %s", type(feil).__name__)
        return KiFeil()
    if tekst is None:
        logger.info(
            "KI-forklaringen kunne ikke brukes: stop_reason=%s",
            getattr(svar, "stop_reason", None),
        )
        return KiFeil()
    return Forklaring(tekst)
