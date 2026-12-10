"""Nettsiden: FastAPI-appen og rutene (AD-8, AD-9, AD-11).

Start lokalt fra `backend/` med `uv run uvicorn backend.web:app --reload`.

`web` gjør bare HTTP og HTML. Brukerens valg sjekkes i
`domene.Utvalg.fra_parametre`, og tallene kommer fra `tjeneste`. Innstillingene
leses én gang, ved oppstart, og aldri ved import, slik at testene ikke laster
`.env` (AD-6, AD-10).

`GET /` er forsiden med ett kort per virus, og `GET /resultat` er resultatsiden
for ett utvalg (FR-27, AD-9). Gamle adresser med valg (`/?mal=…`) sendes videre
til `/resultat` med `301`.

KI-forklaringen hentes for seg med `GET /forklaring`, etter at siden er vist,
så `GET /resultat` venter aldri på KI-en (FR-20, NFR-2, AD-9). Forsiden henter
aldri KI-forklaringer. Knappen «Hent nyeste tall nå» sender `POST /hent-nyeste`,
som henter uten mellomlager og svarer med `303` til `GET /resultat` for samme
utvalg (FR-25, AD-9).
"""

import ipaddress
import logging
import re
from collections.abc import AsyncIterator, Callable
from contextlib import asynccontextmanager
from dataclasses import dataclass, replace
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import TYPE_CHECKING, Annotated, Any
from urllib.parse import urlencode

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from markupsafe import Markup, escape

from backend import config
from backend.begreper import BEGREPER, TYNT_DATAGRUNNLAG
from backend.config import Innstillinger
from backend.domene import (
    ALDERSGRUPPER,
    FHI_LENKER,
    MALER,
    STANDARD_ALDERSGRUPPE,
    VIRUS,
    Dataserie,
    Gruppetall,
    UgyldigUtvalg,
    Uke,
    Utvalg,
    høyest,
    lavest,
)
from backend.formatering import (
    andel,
    andelstekst,
    avrundet,
    endring,
    forskjell,
    kildetekst,
    periode,
    periodetekst,
    spørsmål,
    tall,
    tidspunkt,
    uke,
    utvalgstekst,
)
from backend.tjeneste import (
    FHI_NEDE_LAGRET,
    GRUPPER,
    Aldersfordeling,
    Forklaring,
    ManglerNøkkel,
    Resultat,
    Sammenligning,
    Tjeneste,
    pågår,
)

if TYPE_CHECKING:
    # Bare for typen til testklienten. `web` kaller aldri `fhi` (AD-1).
    from backend import fhi

logger = logging.getLogger(__name__)

MAPPE = Path(__file__).parent
PARAMETRE = ("mal", "virus", "sesong", "alder")
"""Query-parametrene for et utvalg (AD-9)."""

NYESTE = "nyeste_feilet"
"""Query-parameteret `POST /hent-nyeste` legger til når FHI ikke svarte. Verdien
er tidspunktet for forsøket i sekunder (Unix-tid), så `GET /resultat` kan si at
de viste tallene er de sist lagrede (FR-8, FR-25)."""

NYESTE_GJELDER = timedelta(minutes=5)
"""Så lenge merket gjelder. Lastes adressen inn på nytt senere, eller er tallene
hentet etter forsøket, vises ingen melding om at FHI ikke svarte."""


def _mislykket_forsøk(verdi: str | None, nå: datetime) -> datetime | None:
    """Tidspunktet for et mislykket «Hent nyeste tall nå» når det er nylig,
    ellers `None` (også for en verdi som ikke er et tall)."""
    try:
        forsøk = datetime.fromtimestamp(int(verdi or ""), UTC)
    except (ValueError, OverflowError, OSError):
        return None
    if timedelta(0) <= nå - forsøk <= NYESTE_GJELDER:
        return forsøk
    return None


# --- Jinja2-filtre: formateringen står i `formatering` (arkitektur §4) ---


@dataclass(frozen=True)
class Nøkkeltall:
    """Tallene over grafen (FR-30, Irenes beslutning 7.12.2026).

    `topp` er uka med høyest andel, også når den er usikker (R6 sier da fra i
    varselet). `forrige` og `fire_før` er ukene endringen regnes fra. De er
    `None` når serien ikke går så langt tilbake.
    """

    høyeste: str
    """«Høyeste» for en avsluttet sesong, «Høyeste så langt» for sesongen som pågår."""
    topp: Uke
    siste: Uke
    forrige: Uke | None
    fire_før: Uke | None


def nøkkeltall(serie: Dataserie) -> Nøkkeltall | None:
    """Nøkkeltallene for serien, eller `None` når ingen uke har andel (FR-30)."""
    topp, siste = serie.toppuke, serie.siste_med_andel
    if topp is None or siste is None:
        return None
    return Nøkkeltall(
        høyeste="Høyeste så langt" if pågår(serie) else "Høyeste",
        topp=topp,
        siste=siste,
        forrige=serie.uker_før(siste, 1),
        fire_før=serie.uker_før(siste, 4),
    )


def grafdata(serie: Dataserie) -> dict[str, Any]:
    """Tallene grafen tegner, fra samme `Dataserie` som tabellen (AD-8).

    Uker uten andel (manglende uker og uker med 0 tester) har `null`, så linjen
    får brudd (FR-9). `andel_tekst`, `tester_tekst` og `positive_tekst` er
    tallene slik tabellen viser dem, til verktøytipset. `usikker` sier hvilke punkter som får åpen sirkel (FR-10).
    `topp` er indeksen til toppuka, og `topp_tekst` etiketten ved punktet (FR-9).
    """
    tall_ = nøkkeltall(serie)
    return {
        "topp": serie.uker.index(tall_.topp) if tall_ else None,
        "topp_tekst": (
            f"{tall_.høyeste}: {andel(tall_.topp.andel)}" if tall_ else None
        ),
        "uker": [uke(u) for u in serie.uker],
        "andel": [
            None if u.andel is None else float(avrundet(u.andel)) for u in serie.uker
        ],
        "andel_tekst": [andelstekst(u) for u in serie.uker],
        "tester_tekst": [tall(u.tester) for u in serie.uker],
        "positive_tekst": [tall(u.positive) for u in serie.uker],
        "usikker": [u.usikker for u in serie.uker],
    }


def avsnitt(tekst: str) -> list[str]:
    """Teksten delt i avsnitt på tomme linjer, uten tomme avsnitt."""
    return [a.strip() for a in re.split(r"\n\s*\n", tekst) if a.strip()]


def utvalgsparametre(utvalg: Utvalg) -> dict[str, str]:
    """Query-parametrene for `utvalg`, de samme som skjemaet sender (AD-9)."""
    return {
        "mal": str(utvalg.mal),
        "virus": utvalg.virus,
        "sesong": utvalg.sesong,
        "alder": utvalg.aldersgruppe,
    }


def forklaringsadresse(utvalg: Utvalg) -> str:
    """`/forklaring` med de samme parametrene som siden for `utvalg` (AD-9)."""
    return "/forklaring?" + urlencode(utvalgsparametre(utvalg))


def resultatadresse(utvalg: Utvalg) -> str:
    """`/resultat` med parametrene for `utvalg` (FR-27, AD-9)."""
    return "/resultat?" + urlencode(utvalgsparametre(utvalg))


def siste_uke_med_andel(serie: Dataserie | None) -> Uke | None:
    """Den siste uka i serien som har en andel, eller `None` når ingen har det."""
    return serie.siste_med_andel if serie is not None else None


KORTNAVN = {"sars-cov-2": "Koronavirus (SARS-CoV-2)"}
"""Navn på forsiden som avviker fra `Virus.navn`. Brukerne kjenner ordet korona,
så kortet sier det. Resten av appen bruker «SARS-CoV-2»."""


@dataclass(frozen=True)
class Viruskort:
    """Det ett kort på forsiden viser (FR-27).

    `andel` og `uke` er ferdige tekster («20,8 %», «uke 50») for den siste uka
    med andel, eller `None` når tallene ikke kan vises. `hentet` har en verdi
    bare når tallene er de sist lagrede fordi FHI ikke svarte (FR-8).
    """

    navn: str
    adresse: str
    sammenlign: str = ""
    """Lenken «Sammenlign med forrige sesong» under kortet (FR-23)."""
    aldersgrupper: str = ""
    """Lenken «Se aldersgruppene» under kortet (FR-27, FR-33)."""
    andel: str | None = None
    uke: str | None = None
    usikker: bool = False
    hentet: str | None = None


def viruskort(utvalg: Utvalg, resultat: Resultat | None) -> Viruskort:
    """Kortet for `utvalg` laget av svaret fra `tjeneste.svar` (FR-27).

    Uten svar, uten tall eller uten noen uke med andel viser kortet bare navnet
    og lenken. Formateringen er den samme som på resultatsiden (`formatering`).
    """
    navn = KORTNAVN.get(utvalg.virus, VIRUS[utvalg.virus].navn)
    adresse = resultatadresse(utvalg)
    sammenlign = sammenligningsadresse(utvalg.virus, utvalg.aldersgruppe)
    grupper = aldersgruppeadresse(utvalg.virus, utvalg.sesong)
    siste = siste_uke_med_andel(resultat.serie if resultat else None)
    if resultat is None or siste is None:
        return Viruskort(navn, adresse, sammenlign, grupper)
    hentet = None
    if resultat.sist_lagrede and resultat.kilde is not None:
        hentet = tidspunkt(resultat.kilde.hentet)
    return Viruskort(
        navn,
        adresse,
        sammenlign,
        grupper,
        andel=andel(siste.andel),
        uke=uke(siste),
        usikker=siste.usikker,
        hentet=hentet,
    )


def har_andel(serie: Dataserie) -> bool:
    """Sann når minst én uke har en andel, så grafen har noe å tegne."""
    return any(u.andel is not None for u in serie.uker)


def alternativtekst(serie: Dataserie) -> str:
    """Alternativtekst for grafen med utvalg og hovedtrekk (NFR-6).

    Teksten beskriver det grafen viser: åpne sirkler bare for usikre uker med
    andel, og brudd i linjen for uker uten andel.
    """
    tekst = (
        f"Linjegraf over andel positive tester uke for uke. "
        f"{utvalgstekst(serie.utvalg)}."
    )
    med_andel = [u for u in serie.uker if u.andel is not None]
    if not med_andel:
        return tekst + " Ingen uker har en andel som kan vises."
    tekst += f" Grafen viser {uke(serie.uker[0])} til {uke(serie.uker[-1])}."
    høyest = max(med_andel, key=lambda u: u.andel)
    siste = med_andel[-1]
    tekst += f" Andelen var høyest i {uke(høyest)} med {andel(høyest.andel)}."
    if siste is not høyest:
        tekst += (
            f" I {uke(siste)}, den siste uka med tall, var den {andel(siste.andel)}."
        )
    åpne = sum(u.usikker for u in med_andel)
    if åpne:
        om = "uke er usikker" if åpne == 1 else "uker er usikre"
        tekst += f" {åpne} {om} og markert med åpen sirkel."
    uten = len(serie.uker) - len(med_andel)
    if uten:
        om = "uke har" if uten == 1 else "uker har"
        tekst += f" {uten} {om} ingen andel og gir brudd i linjen."
    return tekst


_SETNINGSSLUTT = re.compile(r"\.\s+(?=[A-ZÆØÅ])")


def første_setning(tekst: str) -> tuple[str, str]:
    """Deler en regeltekst i første setning og resten, så varselet kan utheve
    første setning (Irenes beslutning 3.12.2026, funn 2 løsning B).

    En setning slutter med punktum, mellomrom og stor bokstav, så «1. mars»
    deles ikke. En setning som begynner med et tall, regnes derfor ikke som ny
    setning. Ingen av regeltekstene i R1–R6 gjør det. Teksten selv endres ikke,
    og KI-prompten bruker den hele.
    """
    deler = _SETNINGSSLUTT.split(tekst, maxsplit=1)
    if len(deler) == 1:
        return tekst, ""
    return deler[0] + ".", deler[1]


# --- Mal 2: denne sesongen mot forrige (FR-23, FR-24) ---


@dataclass(frozen=True)
class Rad:
    """Én uke i sesongen i mal 2. `denne` eller `forrige` er `None` når uka
    ikke finnes i den sesongen, for eksempel uke 53 (FR-23)."""

    ukenummer: int
    denne: Uke | None
    forrige: Uke | None


def _plass_i_sesongen(ukenummer: int) -> tuple[int, int]:
    """Rekkefølgen i en sesong: uke 40–53 først, så uke 1–39."""
    return (0 if ukenummer >= 40 else 1, ukenummer)


def rader(denne: Dataserie, forrige: Dataserie) -> list[Rad]:
    """Ukene i begge sesongene stilt opp etter uke i sesongen, fra uke 40, så
    samme uke ligger på samme rad (FR-23). Uke 53 får en rad bare når én av
    sesongene har den, og den andre sesongen har ingen uke der."""
    d = {u.ukenummer: u for u in denne.uker}
    f = {u.ukenummer: u for u in forrige.uker}
    numre = sorted(set(d) | set(f), key=_plass_i_sesongen)
    return [Rad(nr, d.get(nr), f.get(nr)) for nr in numre]


@dataclass(frozen=True)
class Nøkkeltall2:
    """Nøkkeltallene for mal 2 (FR-23, FR-30)."""

    høyeste: str
    """«Høyeste» eller «Høyeste så langt» for denne sesongen."""
    topp: Uke
    siste: Uke
    topp_forrige: Uke | None
    samme_uke_forrige: Uke | None
    """Uka i forrige sesong med samme ukenummer som `siste`."""


def nøkkeltall2(denne: Dataserie, forrige: Dataserie) -> Nøkkeltall2 | None:
    """Nøkkeltallene for mal 2, eller `None` når denne sesongen ikke har noen
    uke med andel."""
    topp, siste = denne.toppuke, denne.siste_med_andel
    if topp is None or siste is None:
        return None
    samme = next((u for u in forrige.uker if u.ukenummer == siste.ukenummer), None)
    return Nøkkeltall2(
        høyeste="Høyeste så langt" if pågår(denne) else "Høyeste",
        topp=topp,
        siste=siste,
        topp_forrige=forrige.toppuke,
        samme_uke_forrige=samme,
    )


def _serie_til_graf(
    serie: Dataserie, rader_: list[Rad], denne: bool, etikett: str
) -> dict[str, Any]:
    uker = [rad.denne if denne else rad.forrige for rad in rader_]
    topp = serie.toppuke
    return {
        "navn": serie.utvalg.sesong,
        "andel": [
            None if u is None or u.andel is None else float(avrundet(u.andel))
            for u in uker
        ],
        "andel_tekst": [andelstekst(u) if u else "finnes ikke" for u in uker],
        "tester_tekst": [tall(u.tester) if u else "finnes ikke" for u in uker],
        "positive_tekst": [tall(u.positive) if u else "finnes ikke" for u in uker],
        "usikker": [bool(u and u.usikker) for u in uker],
        "topp": next((i for i, u in enumerate(uker) if u is topp), None)
        if topp
        else None,
        "topp_tekst": f"{etikett}: {andel(topp.andel)}" if topp else None,
        "stiplet": not denne,
    }


def grafdata2(denne: Dataserie, forrige: Dataserie) -> dict[str, Any]:
    """Tallene grafen for mal 2 tegner, fra de samme radene som tabellen
    (FR-23, AD-8). Denne sesongen har hel linje, forrige stiplet."""
    rader_ = rader(denne, forrige)
    høyeste = "Høyeste så langt" if pågår(denne) else "Høyeste"
    return {
        "uker": [f"uke {rad.ukenummer}" for rad in rader_],
        "serier": [
            _serie_til_graf(denne, rader_, True, høyeste),
            _serie_til_graf(forrige, rader_, False, "Høyeste forrige sesong"),
        ],
    }


def alternativtekst2(denne: Dataserie, forrige: Dataserie) -> str:
    """Alternativtekst for grafen i mal 2 (NFR-6)."""
    u = denne.utvalg
    alder = ALDERSGRUPPER[u.aldersgruppe].etikett
    tekst = (
        f"Linjegraf over andel positive uke for uke for {VIRUS[u.virus].navn}, "
        f"{alder[0].lower()}{alder[1:]}. Sesongen {u.sesong} har hel linje, og "
        f"sesongen {forrige.utvalg.sesong} har stiplet linje."
    )
    for serie in (denne, forrige):
        topp = serie.toppuke
        if topp is not None:
            tekst += (
                f" I sesongen {serie.utvalg.sesong} var andelen høyest i "
                f"{uke(topp)} med {andel(topp.andel)}."
            )
    return tekst


def med_brytepunkter(adresse: str) -> Markup:
    """Adressen med `<wbr>` etter `/` og `=` og foran `?` og `&`, så en lang
    lenke kan brytes på smal skjerm, også med 200 % tekst, uten
    `overflow-wrap` (FR-31, funn 4a). Ikke mellom de to skråstrekene i
    «http://». `<wbr>` kopieres ikke med når brukeren kopierer teksten."""
    deler = re.split(r"(?<=[/=])(?!/)|(?=[?&])", adresse)
    return Markup("<wbr>").join(escape(d) for d in deler)


maler = Jinja2Templates(directory=MAPPE / "templates")
maler.env.filters.update(
    tall=tall,
    andel=andel,
    andelstekst=andelstekst,
    uke=uke,
    tidspunkt=tidspunkt,
    kildetekst=kildetekst,
    utvalgstekst=utvalgstekst,
    grafdata=grafdata,
    har_andel=har_andel,
    første_setning=første_setning,
    forskjell=forskjell,
    nøkkeltall=nøkkeltall,
    endring=endring,
    spørsmål=spørsmål,
    med_brytepunkter=med_brytepunkter,
    alternativtekst=alternativtekst,
    avsnitt=avsnitt,
    forklaringsadresse=forklaringsadresse,
)


FANER = {1: "Uke for uke", 2: "Mot i fjor", 3: "Aldersgrupper"}
"""Korte navn på malene i fanene på resultatsiden (FR-1, Irenes beslutning
7.12.2026)."""


# --- Mal 3: aldersgruppene (FR-33, FR-34) ---


def aldersgruppeadresse(virus: str, sesong: str) -> str:
    """`/aldersgrupper` for mal 3 med virus og sesong (FR-33)."""
    return "/aldersgrupper?" + urlencode({"virus": virus, "sesong": sesong})


@dataclass(frozen=True)
class Nøkkeltall3:
    """Nøkkeltallene over grafen i mal 3 (FR-33): perioden og gruppene med
    høyest og lavest andel."""

    periode: str
    høyest: Gruppetall | None
    lavest: Gruppetall | None


def nøkkeltall3(fordeling: Aldersfordeling) -> Nøkkeltall3 | None:
    """Nøkkeltallene, eller `None` når ingen gruppe har andel (FR-33)."""
    topp = høyest(fordeling.grupper)
    if topp is None:
        return None
    return Nøkkeltall3(periode(fordeling.periode), topp, lavest(fordeling.grupper))


def gruppenavn(gruppe: Gruppetall) -> str:
    """«80+ år» for gruppa."""
    return ALDERSGRUPPER[gruppe.aldersgruppe].etikett


def grafdata3(fordeling: Aldersfordeling) -> dict[str, Any]:
    """Søylene i grafen for mal 3, i JSON-blokken `#aldersdata` (FR-33).

    Andelen er avrundet som i tabellen, og `andelstekst` er ferdig formatert,
    så søylene og tabellen viser det samme. `kort` er navnet uten «år», til
    aksen på smal skjerm.
    """
    grupper = fordeling.grupper
    return {
        "grupper": [gruppenavn(g) for g in grupper],
        "kort": [gruppenavn(g).removesuffix(" år") for g in grupper],
        "andel": [
            float(avrundet(g.andel)) if g.andel is not None else None for g in grupper
        ],
        "andelstekst": [andel(g.andel) for g in grupper],
        "tester": [tall(g.tester) for g in grupper],
        "positive": [tall(g.positive) for g in grupper],
        "usikker": [g.usikker for g in grupper],
        "topp": next((i for i, g in enumerate(grupper) if g is høyest(grupper)), None),
    }


def alternativtekst3(fordeling: Aldersfordeling) -> str:
    """Tekst for skjermleser og uten JavaScript: andelen for hver gruppe i
    perioden (FR-9, FR-33)."""
    navn = VIRUS[fordeling.virus].navn
    if navn[1:].islower():
        navn = navn[0].lower() + navn[1:]
    deler = [
        f"{gruppenavn(g)} {andel(g.andel)}" + (" (usikker)" if g.usikker else "")
        for g in fordeling.grupper
    ]
    return (
        f"Søylediagram over andel positive for {navn} i hver aldersgruppe, "
        f"{periodetekst(fordeling.periode)}: " + ", ".join(deler) + "."
    )


def er_lokal(vert: str | None) -> bool:
    """Sann når adressen bare virker på maskinen appen kjører på: localhost,
    127.x.x.x, ::1 og 0.0.0.0 (FR-31)."""
    if not vert or vert == "localhost":
        return True
    try:
        adresse = ipaddress.ip_address(vert.strip("[]"))
    except ValueError:
        return False
    return adresse.is_loopback or adresse.is_unspecified


def sammenligningsadresse(virus: str, alder: str) -> str:
    """`/sammenlign` for mal 2 med virus og aldersgruppe (FR-23)."""
    return "/sammenlign?" + urlencode({"virus": virus, "alder": alder})


def faner(valgt: dict[str, str]) -> list[tuple[str, str, bool]]:
    """(navn, adresse, valgt) for hver fane (FR-1).

    Virus og aldersgruppe følger med til den andre fanen. Til «Uke for uke»
    følger også sesongen med. «Mot i fjor» har ingen sesong (FR-23). Til
    «Aldersgrupper» følger virus og sesong med, men ikke aldersgruppen (FR-1,
    FR-33). Fra mal 3 er aldersgruppen «alle».
    """
    adresser = {
        1: "/resultat?"
        + urlencode(
            {
                "mal": "1",
                "virus": valgt["virus"],
                "sesong": valgt["sesong"],
                "alder": valgt["alder"],
            }
        ),
        2: sammenligningsadresse(valgt["virus"], valgt["alder"]),
        3: aldersgruppeadresse(valgt["virus"], valgt["sesong"]),
    }
    return [(navn, adresser[nr], str(nr) == valgt["mal"]) for nr, navn in FANER.items()]


def _har_valg(request: Request, navn: tuple[str, ...]) -> bool:
    """Sann når minst ett av query-parametrene i `navn` har en verdi som ikke
    bare er mellomrom."""
    return any(request.query_params.get(n, "").strip() for n in navn)


def _valgt(verdi: str, valg: list[str], standard: str | None = None) -> str:
    """Verdien som skal være valgt i en liste: brukerens valg når det finnes i
    listen, ellers `standard`, ellers det første valget.

    Slik viser skjemaet aldri et annet valg enn det som står der, også etter et
    ugyldig valg.
    """
    if verdi in valg:
        return verdi
    return standard if standard is not None else (valg[0] if valg else "")


def _siste_rad_med_tall(rader_: list[Rad]) -> int:
    """Indeksen til siste rad der denne sesongen har en andel, eller siste rad
    når ingen har det. Den korte tabellen på smal skjerm slutter der (FR-11)."""
    med_tall = [
        i for i, rad in enumerate(rader_) if rad.denne and rad.denne.andel is not None
    ]
    return med_tall[-1] if med_tall else len(rader_) - 1


def _merk_sist_lagrede(resultat: Resultat, forsøk: datetime) -> Resultat:
    """Merker tallene som de sist lagrede når «Hent nyeste tall nå» nettopp ikke
    fikk svar fra FHI, og tallene er eldre enn forsøket (FR-8, FR-25)."""
    if (
        resultat.serie is not None
        and resultat.kilde is not None
        and resultat.kilde.hentet < forsøk
        and not resultat.sist_lagrede
    ):
        return replace(resultat, sist_lagrede=True, melding=FHI_NEDE_LAGRET)
    return resultat


def lag_app(
    les_innstillinger: Callable[[], Innstillinger] = config.les_innstillinger,
    klient: "fhi.Klient | None" = None,
    klokke: Callable[[], datetime] = lambda: datetime.now(UTC),
    ny_ki_klient: Callable[..., Any] | None = None,
) -> FastAPI:
    """Lager appen. Testene sender inn egne innstillinger, en `klient`, en
    fast `klokke` og en falsk Claude (`ny_ki_klient`), så de aldri kaller
    Claude på ekte (AD-10).

    `les_innstillinger` kalles én gang, når appen starter (AD-6).
    """

    @asynccontextmanager
    async def levetid(app: FastAPI) -> AsyncIterator[None]:
        app.state.tjeneste = Tjeneste(
            les_innstillinger(), klient=klient, ny_ki_klient=ny_ki_klient
        )
        yield

    app = FastAPI(lifespan=levetid, docs_url=None, redoc_url=None, openapi_url=None)
    app.mount("/static", StaticFiles(directory=MAPPE / "static"), name="static")

    @app.get("/", response_class=HTMLResponse)
    def forside(request: Request) -> Response:
        """Forsiden med ett kort per virus (FR-26, FR-27).

        Hvert kort viser den siste uka med andel for sesongen som pågår og alle
        aldre, fra `tjeneste.svar` og samme mellomlager som resultatsiden. Feiler
        ett kort uventet, logges feilen, og kortet sier at tallene ikke kan vises.
        Gamle adresser med valg sendes videre til `/resultat` med `301`.
        """
        if _har_valg(request, (*PARAMETRE, NYESTE)):
            return RedirectResponse("/resultat?" + request.url.query, status_code=301)
        tjeneste: Tjeneste = request.app.state.tjeneste
        nå = klokke()
        # `sesonger` har egen reserve når FHI er nede (AD-3), så listen er aldri tom.
        sesong = tjeneste.sesonger(nå)[-1]
        kort = []
        for nøkkel in VIRUS:
            utvalg = Utvalg(1, nøkkel, sesong, STANDARD_ALDERSGRUPPE)
            try:
                kort.append(viruskort(utvalg, tjeneste.svar(utvalg, nå)))
            except Exception:
                logger.exception("Kortet for %s kunne ikke lages", nøkkel)
                kort.append(viruskort(utvalg, None))
        return maler.TemplateResponse(request, "forside.html", {"kort": kort})

    @app.get("/resultat", response_class=HTMLResponse)
    def resultatside(request: Request) -> Response:
        """Resultatsiden for ett utvalg (FR-1–FR-27, AD-9).

        Uten valg sendes brukeren til forsiden med `303`. Valgene sjekkes bare
        i `Utvalg.fra_parametre`.
        """
        if not _har_valg(request, PARAMETRE):
            return RedirectResponse("/", status_code=303)
        if (
            request.query_params.get("mal") == "2"
            and request.query_params.get("virus", "").strip()
        ):
            # Mal 2 har sin egen side (FR-23, AD-9). Uten virus viser
            # resultatsiden feilmeldingen som før (FR-5).
            adresse = sammenligningsadresse(
                request.query_params.get("virus", ""),
                request.query_params.get("alder", "") or STANDARD_ALDERSGRUPPE,
            )
            if request.query_params.get(NYESTE):
                adresse += "&" + urlencode({NYESTE: request.query_params[NYESTE]})
            return RedirectResponse(adresse, status_code=303)
        if (
            request.query_params.get("mal") == "3"
            and request.query_params.get("virus", "").strip()
        ):
            # Mal 3 har sin egen side (FR-33, AD-9).
            adresse = aldersgruppeadresse(
                request.query_params.get("virus", ""),
                request.query_params.get("sesong", ""),
            )
            if request.query_params.get(NYESTE):
                adresse += "&" + urlencode({NYESTE: request.query_params[NYESTE]})
            return RedirectResponse(adresse, status_code=303)
        tjeneste: Tjeneste = request.app.state.tjeneste
        nå = klokke()
        sesonger = tjeneste.sesonger(nå)
        parametre = {navn: request.query_params.get(navn, "") for navn in PARAMETRE}
        feilmelding: str | None = None
        resultat: Resultat | None = None
        # Verdiene sjekkes bare i `fra_parametre` (AD-9).
        try:
            utvalg = Utvalg.fra_parametre(parametre, sesonger)
        except UgyldigUtvalg as feil:
            feilmelding = str(feil)
        else:
            resultat = tjeneste.svar(utvalg, nå)
            forsøk = _mislykket_forsøk(request.query_params.get(NYESTE), nå)
            if (
                forsøk is not None
                and resultat.serie is not None
                and resultat.kilde is not None
                and resultat.kilde.hentet < forsøk
                and not resultat.sist_lagrede
            ):
                # «Hent nyeste tall nå» fikk nettopp ikke svar fra FHI, og
                # tallene som vises, er eldre enn forsøket (FR-8, FR-25).
                resultat = replace(resultat, sist_lagrede=True, melding=FHI_NEDE_LAGRET)

        alder_valg = [(g.nøkkel, g.etikett) for g in ALDERSGRUPPER.values()]
        # Viruset står i overskriften og følger med som skjult felt. Er viruset
        # ukjent, vises bare feilmeldingen og lenken til forsiden.
        virus = VIRUS.get(parametre["virus"])
        valgt = {
            "mal": _valgt(parametre["mal"], [str(m) for m in MALER]),
            "virus": virus.nøkkel if virus else "",
            "sesong": _valgt(parametre["sesong"], list(reversed(sesonger))),
            "alder": _valgt(
                parametre["alder"], list(ALDERSGRUPPER), STANDARD_ALDERSGRUPPE
            ),
        }
        return maler.TemplateResponse(
            request,
            "resultat.html",
            {
                "virusnavn": virus.navn if virus else None,
                # Boksen «Les mer hos FHI» (FR-28): de felles lenkene og siden
                # om viruset i Smittevernhåndboka, rett fra domenemodellen.
                "fhi_lenker": (
                    [*FHI_LENKER.felles, virus.smittevernhåndbok] if virus else []
                ),
                "sesonger": sesonger,
                "aldersgrupper": alder_valg,
                "valgt": valgt,
                "feilmelding": feilmelding,
                "resultat": resultat,
                "faner": faner(valgt) if virus else [],
                # Lenken til siden, for å åpne den på telefonen (FR-31).
                "delelenke": (
                    str(request.base_url).rstrip("/") + resultatadresse(resultat.utvalg)
                    if resultat and resultat.serie is not None
                    else None
                ),
                "lokal": er_lokal(request.url.hostname),
                "begreper": BEGREPER,
                "tynt_datagrunnlag": next(
                    b.html_id for b in BEGREPER if b.nøkkel == TYNT_DATAGRUNNLAG
                ),
            },
        )

    @app.post("/hent-nyeste")
    def hent_nyeste(
        request: Request,
        mal: Annotated[str, Form()] = "",
        virus: Annotated[str, Form()] = "",
        sesong: Annotated[str, Form()] = "",
        alder: Annotated[str, Form()] = "",
    ) -> RedirectResponse:
        """Henter tallene for utvalget fra FHI uten mellomlager (FR-25, AD-9).

        Svarer alltid med `303` til `GET /resultat` for samme utvalg, så en
        oppdatering av siden ikke sender skjemaet på nytt. Når FHI ikke svarte,
        får adressen `nyeste_feilet` med tidspunktet for forsøket. Et ugyldig
        utvalg sendes videre uten henting, og `GET /resultat` viser da
        feilmeldingen (FR-5). Er alle feltene tomme, sender `GET /resultat`
        videre til forsiden.
        """
        tjeneste: Tjeneste = request.app.state.tjeneste
        nå = klokke()
        parametre = {"mal": mal, "virus": virus, "sesong": sesong, "alder": alder}
        try:
            utvalg = Utvalg.fra_parametre(parametre, tjeneste.sesonger(nå))
        except UgyldigUtvalg:
            return RedirectResponse(
                "/resultat?" + urlencode(parametre), status_code=303
            )
        if utvalg.mal == 2:
            sml = tjeneste.sammenligning(
                utvalg.virus, utvalg.aldersgruppe, nå, tving=True
            )
            adresse = sammenligningsadresse(utvalg.virus, utvalg.aldersgruppe)
            resultater = [sml.denne, sml.forrige]
            if any(r is not None and r.sist_lagrede for r in resultater):
                adresse += "&" + urlencode({NYESTE: str(int(nå.timestamp()))})
            return RedirectResponse(adresse, status_code=303)
        if utvalg.mal == 3:
            fordeling = tjeneste.aldersfordeling(
                utvalg.virus, utvalg.sesong, nå, tving=True
            )
            adresse = aldersgruppeadresse(utvalg.virus, utvalg.sesong)
            if any(r.sist_lagrede for r in fordeling.resultater):
                adresse += "&" + urlencode({NYESTE: str(int(nå.timestamp()))})
            return RedirectResponse(adresse, status_code=303)
        resultat = tjeneste.svar(utvalg, nå, tving=True)
        adresse = utvalgsparametre(utvalg)
        if resultat.sist_lagrede:
            adresse[NYESTE] = str(int(nå.timestamp()))
        return RedirectResponse("/resultat?" + urlencode(adresse), status_code=303)

    @app.get("/sammenlign", response_class=HTMLResponse)
    def sammenlignside(request: Request) -> Response:
        """Siden for mal 2: denne sesongen mot forrige (FR-23, FR-24, AD-9).

        Uten virus sendes brukeren til forsiden med `303`. Virus og
        aldersgruppe sjekkes i `Utvalg.fra_parametre`, med mal 2 og sesongen
        som pågår. Hver sesong hentes som et utvalg i mal 1 (`tjeneste`).
        """
        virus_ = request.query_params.get("virus", "").strip()
        if not virus_:
            return RedirectResponse("/", status_code=303)
        tjeneste: Tjeneste = request.app.state.tjeneste
        nå = klokke()
        sesonger = tjeneste.sesonger(nå)
        alder = request.query_params.get("alder", "") or STANDARD_ALDERSGRUPPE
        parametre = {
            "mal": "2",
            "virus": virus_,
            "sesong": sesonger[-1],
            "alder": alder,
        }
        feilmelding: str | None = None
        sml: Sammenligning | None = None
        try:
            utvalg = Utvalg.fra_parametre(parametre, sesonger)
        except UgyldigUtvalg as feil:
            feilmelding = str(feil)
        else:
            sml = tjeneste.sammenligning(utvalg.virus, utvalg.aldersgruppe, nå)
            forsøk = _mislykket_forsøk(request.query_params.get(NYESTE), nå)
            if forsøk is not None:
                sml = replace(
                    sml,
                    denne=_merk_sist_lagrede(sml.denne, forsøk),
                    forrige=(
                        _merk_sist_lagrede(sml.forrige, forsøk) if sml.forrige else None
                    ),
                )
        virus = VIRUS.get(virus_)
        valgt = {
            "mal": "2",
            "virus": virus.nøkkel if virus else "",
            "sesong": sesonger[-1],
            "alder": _valgt(alder, list(ALDERSGRUPPER), STANDARD_ALDERSGRUPPE),
        }
        denne = sml.denne if sml else None
        forrige = sml.forrige if sml else None
        har_tall = (
            denne is not None
            and forrige is not None
            and denne.serie is not None
            and forrige.serie is not None
        )
        return maler.TemplateResponse(
            request,
            "sammenlign.html",
            {
                "virusnavn": virus.navn if virus else None,
                "fhi_lenker": (
                    [*FHI_LENKER.felles, virus.smittevernhåndbok] if virus else []
                ),
                "aldersgrupper": [
                    (g.nøkkel, g.etikett) for g in ALDERSGRUPPER.values()
                ],
                "valgt": valgt,
                "faner": faner(valgt) if virus else [],
                "sporsmal": (
                    spørsmål(Utvalg(2, valgt["virus"], valgt["sesong"], valgt["alder"]))
                    if virus
                    else None
                ),
                "feilmelding": feilmelding,
                "du_ser_naa": (
                    f"{virus.navn}, sesongen {denne.utvalg.sesong} mot "
                    f"{forrige.utvalg.sesong}, "
                    f"{ALDERSGRUPPER[valgt['alder']].etikett.lower()}"
                    if har_tall and virus
                    else None
                ),
                "sml": sml,
                "har_tall": har_tall,
                "rader": rader(denne.serie, forrige.serie) if har_tall else [],
                "slutt": (
                    _siste_rad_med_tall(rader(denne.serie, forrige.serie))
                    if har_tall
                    else 0
                ),
                "tall": nøkkeltall2(denne.serie, forrige.serie) if har_tall else None,
                "grafdata": grafdata2(denne.serie, forrige.serie) if har_tall else None,
                "alternativ": (
                    alternativtekst2(denne.serie, forrige.serie) if har_tall else None
                ),
                "delelenke": (
                    str(request.base_url).rstrip("/")
                    + sammenligningsadresse(valgt["virus"], valgt["alder"])
                    if har_tall
                    else None
                ),
                "lokal": er_lokal(request.url.hostname),
                "forklaringsadresse": "/forklaring?" + urlencode(parametre)
                if har_tall
                else None,
                "begreper": BEGREPER,
                "tynt_datagrunnlag": next(
                    b.html_id for b in BEGREPER if b.nøkkel == TYNT_DATAGRUNNLAG
                ),
            },
        )

    @app.get("/aldersgrupper", response_class=HTMLResponse)
    def aldersgruppeside(request: Request) -> Response:
        """Siden for mal 3: andelen for hver aldersgruppe i perioden (FR-33,
        FR-34, AD-9).

        Uten virus sendes brukeren til forsiden med `303`. Virus og sesong
        sjekkes i `Utvalg.fra_parametre`, med mal 3 og alle aldersgrupper. Hver
        gruppe hentes som et utvalg i mal 1 (`tjeneste`).
        """
        virus_ = request.query_params.get("virus", "").strip()
        if not virus_:
            return RedirectResponse("/", status_code=303)
        tjeneste: Tjeneste = request.app.state.tjeneste
        nå = klokke()
        sesonger = tjeneste.sesonger(nå)
        sesong_ = request.query_params.get("sesong", "") or sesonger[-1]
        parametre = {
            "mal": "3",
            "virus": virus_,
            "sesong": sesong_,
            "alder": STANDARD_ALDERSGRUPPE,
        }
        feilmelding: str | None = None
        fordeling: Aldersfordeling | None = None
        try:
            utvalg = Utvalg.fra_parametre(parametre, sesonger)
        except UgyldigUtvalg as feil:
            feilmelding = str(feil)
        else:
            fordeling = tjeneste.aldersfordeling(utvalg.virus, utvalg.sesong, nå)
            forsøk = _mislykket_forsøk(request.query_params.get(NYESTE), nå)
            if forsøk is not None:
                fordeling = replace(
                    fordeling,
                    resultater=tuple(
                        _merk_sist_lagrede(r, forsøk) for r in fordeling.resultater
                    ),
                )
        virus = VIRUS.get(virus_)
        valgt = {
            "mal": "3",
            "virus": virus.nøkkel if virus else "",
            "sesong": _valgt(sesong_, list(reversed(sesonger))),
            "alder": STANDARD_ALDERSGRUPPE,
        }
        har_tall = fordeling is not None and bool(fordeling.grupper)
        # Samme melding fra flere grupper vises bare én gang, for eksempel når
        # FHI ikke svarer (FR-8).
        meldinger = (
            list(dict.fromkeys(r.melding for r in fordeling.resultater if r.melding))
            if fordeling
            else []
        )
        sist_lagret = (
            min(
                (
                    r.kilde.hentet
                    for r in fordeling.resultater
                    if r.sist_lagrede and r.kilde
                ),
                default=None,
            )
            if fordeling
            else None
        )
        uten_tall = (
            [
                ALDERSGRUPPER[r.utvalg.aldersgruppe].etikett
                for r in fordeling.resultater
                if r.serie is None
            ]
            if fordeling
            else []
        )
        return maler.TemplateResponse(
            request,
            "aldersgrupper.html",
            {
                "virusnavn": virus.navn if virus else None,
                "fhi_lenker": (
                    [*FHI_LENKER.felles, virus.smittevernhåndbok] if virus else []
                ),
                "sesonger": sesonger,
                "valgt": valgt,
                "faner": faner(valgt) if virus else [],
                "sporsmal": (
                    spørsmål(Utvalg(3, valgt["virus"], valgt["sesong"]))
                    if virus
                    else None
                ),
                "feilmelding": feilmelding,
                "fordeling": fordeling,
                "meldinger": meldinger,
                "sist_lagret": sist_lagret,
                "uten_tall": uten_tall,
                "har_tall": har_tall,
                "du_ser_naa": (
                    f"{virus.navn}, sesongen {valgt['sesong']}, "
                    + (
                        "alle seks aldersgrupper"
                        if len(fordeling.grupper) == len(GRUPPER)
                        else f"{len(fordeling.grupper)} av 6 aldersgrupper"
                    )
                    + f", {periode(fordeling.periode)}"
                    if har_tall and virus and fordeling
                    else None
                ),
                "tall": nøkkeltall3(fordeling) if har_tall and fordeling else None,
                "grafdata": grafdata3(fordeling) if har_tall and fordeling else None,
                "alternativ": (
                    alternativtekst3(fordeling) if har_tall and fordeling else None
                ),
                "regelutslag": [
                    (ALDERSGRUPPER[g].etikett, u)
                    for g, u in (fordeling.regelutslag if fordeling else ())
                ],
                "kilde": fordeling.kilde if fordeling else None,
                "etiketter": {g.nøkkel: g.etikett for g in ALDERSGRUPPER.values()},
                "periodetekst": periodetekst(fordeling.periode) if fordeling else "",
                "delelenke": (
                    str(request.base_url).rstrip("/")
                    + aldersgruppeadresse(valgt["virus"], valgt["sesong"])
                    if har_tall
                    else None
                ),
                "lokal": er_lokal(request.url.hostname),
                "forklaringsadresse": "/forklaring?" + urlencode(parametre)
                if har_tall
                else None,
                "begreper": BEGREPER,
                "tynt_datagrunnlag": next(
                    b.html_id for b in BEGREPER if b.nøkkel == TYNT_DATAGRUNNLAG
                ),
            },
        )

    @app.get("/forklaring", response_class=HTMLResponse)
    def forklaring(request: Request) -> Response:
        """KI-forklaringen for utvalget som et HTML-fragment (FR-20, FR-22, AD-9).

        `app.js` setter fragmentet inn i forklaringsområdet bare når statusen
        er 200. Et ugyldig utvalg gir 400, og da viser `app.js` feilteksten fra
        `data-feiltekst`. Tekstene står i malene (AD-6).
        """
        tjeneste: Tjeneste = request.app.state.tjeneste
        nå = klokke()
        parametre = {navn: request.query_params.get(navn, "") for navn in PARAMETRE}
        uten_lagring = {"Cache-Control": "no-store"}
        try:
            utvalg = Utvalg.fra_parametre(parametre, tjeneste.sesonger(nå))
        except UgyldigUtvalg:
            return Response(
                "Ugyldig utvalg.",
                status_code=400,
                media_type="text/plain; charset=utf-8",
                headers=uten_lagring,
            )
        if utvalg.mal == 2:
            sml = tjeneste.sammenligning(utvalg.virus, utvalg.aldersgruppe, nå)
            resultat = sml.denne
            utfall = tjeneste.forklaring_sammenligning(sml, nå)
        elif utvalg.mal == 3:
            fordeling = tjeneste.aldersfordeling(utvalg.virus, utvalg.sesong, nå)
            resultat = fordeling.resultat or Resultat(utvalg)
            utfall = tjeneste.forklaring_aldersfordeling(fordeling, nå)
        else:
            resultat = tjeneste.svar(utvalg, nå)
            utfall = tjeneste.forklaring(resultat, nå)
        return maler.TemplateResponse(
            request,
            "_forklaring.html",
            {
                "resultat": resultat,
                "forklaring": utfall.tekst if isinstance(utfall, Forklaring) else None,
                "uten_nøkkel": isinstance(utfall, ManglerNøkkel),
            },
            headers=uten_lagring,
        )

    return app


app = lag_app()
