---
title: "PRD: FHI Helsedata-utforsker"
status: final
created: 2026-11-06
updated: 2026-12-07
---

# PRD: FHI Helsedata-utforsker

## 0. Om dokumentet

Denne PRD-en bygger på `docs/product-brief.md` slik den ble endret 20. november 2026: retningen er beredskap og helseregister, og hovedbrukeren er en student uten medisinsk bakgrunn. Der briefen og de tidligere notatene i `.memlog.md` er uenige, følger PRD-en briefen.

Dokumentet er skrevet for gruppen, faglærer og sensor, og er grunnlaget for arkitektur, epics og stories. Begrepene i kapittel 3 brukes likt i hele dokumentet. Kravene har faste ID-er (FR-1, NFR-1, SM-1 osv.) som stories og tester kan vise til. Antakelser er merket `[ANTAKELSE]` og samlet i kapittel 13. Tekniske detaljer om FHI-API-et ligger i `addendum.md` i samme mappe.

## 1. Visjon

FHI Helsedata-utforsker gjør laboratoriedata fra Meldingssystem for smittsomme sykdommer (MSIS) forståelige for folk uten medisinsk bakgrunn. Brukeren velger et ferdig spørsmål, for eksempel «vis andel positive tester for influensa i sesongen 2025/2026», og får graf, tabell, korte begrepsforklaringer og en kort forklaring skrevet av KI med enkle ord og kildehenvisning.

I beredskap er et riktig situasjonsbilde like viktig som et raskt et. Derfor sier appen tydelig fra når datagrunnlaget er for tynt til en klar konklusjon, og forklarer hvilken regel som slo inn. Reglene er faste og står i koden, ikke i KI-en, slik at de kan testes.

## 2. Målbruker

**Hovedbruker:** En student uten medisinsk eller forskningsbakgrunn, for eksempel innen beredskap, samfunnssikkerhet eller IT, som skal skrive om smittesituasjonen for luftveisinfeksjoner i Norge. Studenten har ikke brukt API-er eller statistikkprogrammer, og kjenner ikke begreper som «andel positive» eller «fyrtårnsystem».

### 2.1 Oppgaver brukeren vil få gjort

- Se hvordan smitten har utviklet seg uke for uke gjennom en sesong.
- Forstå hva grafen viser, uten å slå opp faguttrykk.
- Vite om tallene er til å stole på før hen bruker dem i en oppgave.
- Kunne gjengi situasjonsbildet riktig med egne ord og med korrekt kilde.

### 2.2 Ikke målbrukere i v1

Beredskapsrådgivere, journalister og kommunikasjonsrådgivere kan ha nytte av appen, men den designes ikke spesielt for dem. Kommuneoverleger er målgruppen for en senere versjon (se briefens Vision).

### 2.3 Brukerreiser

Personen «Sara» er laget for denne PRD-en ut fra hovedbrukeren i briefen, og er bekreftet av gruppen 20. november 2026. Hun kan justeres etter brukertestingen.

- **UJ-1. Sara ser influensasesongen uke for uke.**
  Sara studerer samfunnssikkerhet og skriver om beredskap for luftveisinfeksjoner. Hun åpner appen i nettleseren, uten innlogging. Hun velger mal 1, influensa, sesongen 2025/2026 og «alle aldersgrupper». Appen viser en graf over andel positive tester uke for uke, en tabell med tallene, korte forklaringer av begrepene og en KI-skrevet forklaring med kilde. Ingen varsel vises. Sara kopierer kildehenvisningen og forklarer utviklingen med egne ord i oppgaven sin.

- **UJ-2. Sara får beskjed om at tallene er for usikre.**
  Sara velger RSV, aldersgruppen 80+ år og sesongen 2026/2027, som nettopp har startet. Appen viser graf og tabell, men øverst står et varsel om for tynt datagrunnlag: det er bare 6 positive prøver så langt i sesongen, og grensen er 20. KI-forklaringen nevner usikkerheten. Sara bytter til sesongen 2024/2025 og får et nytt varsel: perioden går over 1. mars 2025, så tallene før og etter kan ikke sammenlignes direkte. Sara skriver i oppgaven at tallene må tolkes med forsiktighet. (Tallene er fra FHI per 20.11.2026.)

- **UJ-3. FHI-API-et svarer ikke.**
  Sara åpner appen mens FHI-API-et er nede. Appen viser en feilmelding på norsk om at tallene ikke kunne hentes nå. Hvis appen har lagret tall for det samme utvalget tidligere, vises de med dato for når de ble hentet.

- **UJ-4. Appen kjører uten KI-nøkkel.**
  En medstudent kloner repoet og starter appen uten å legge inn KI-nøkkel. Graf, tabell, begrepsforklaringer og varsel virker. Der KI-forklaringen skulle stått, står det at forklaringen krever en KI-nøkkel.

## 3. Begreper

Disse begrepene brukes likt i hele PRD-en og i stories og kode.

- **Mal** — Et ferdig spørsmål med faste felt brukeren fyller ut (virus, sesong, aldersgruppe). v1 har tre maler: mal 1, mal 2 og mal 3 (kapittel 5). *Endret 7. desember 2026: Irenes beslutning.*
- **Utvalg** — Kombinasjonen brukeren har valgt: mal, virus, sesong og aldersgruppe. Overvåkingstypen er alltid vanlig klinisk praksis i v1.
- **Virus** — Influensa, RSV eller SARS-CoV-2. Hvert virus har én FHI-tabell (se kapittel 4).
- **Sesong** — Uke 40 ett år til og med uke 20 året etter, skrevet som «2025/2026». For sesongen som pågår, slutter perioden ved siste publiserte uke.
- **Uke** — ISO-uke, slik FHI bruker den (for eksempel `2025-w50`).
- **Test** — Én person testet for viruset i løpet av en uke (FHIs måltall «Testede»). Samme person telles bare én gang per uke. Kilde: FHIs statistikkbank, «Om dataene». Statusrapportens tabell 2 teller PCR-analyser og har høyere tall. *Endret 1. desember 2026: Irenes kontroll av tallene mot statistikkbanken og statusrapporten. Erstatter kilden fra 24. november (#59).*
- **Positiv prøve** — En påvisning av viruset (FHIs måltall «Påvisninger»).
- **Andel positive** — Positive prøver delt på tester, ganget med 100, for én uke.
- **Aldersgruppe** — Alle, 0–4, 5–14, 15–29, 30–64, 65–79 eller 80+ år.
- **Overvåkingstype** — Hvordan prøvene er samlet inn. *Vanlig klinisk praksis* (FHI: Non-Sentinel) er prøver tatt når folk oppsøker lege eller sykehus. *Fyrtårnsystemet* (FHI: Sentinel) er prøver tatt bare for overvåking hos utvalgte fastleger.
- **MSIS** — Meldingssystem for smittsomme sykdommer. Laboratoriedatabasen i MSIS er kilden til alle tallene.
- **Skjult verdi** — En verdi FHI har skjult eller som mangler. I API-et vises den som `..`, `.` eller `:`, eller som tom verdi.
- **Manglende uke** — En uke der antall tester eller antall positive prøver er en skjult verdi, slik at andelen positive ikke kan regnes ut.
- **Usikker uke** — En uke med færre enn 30 tester, der antall tester er en skjult verdi, eller der antall positive prøver er større enn antall tester (Endret 24. november 2026: Irenes beslutning i story 2.4).
- **Kontrollregel** — En av de seks faste reglene R1–R6 i kapittel 6.5. *Endret 7. desember 2026: Irenes beslutning.*
- **Varsel om tynt datagrunnlag** — Melding som vises når minst én kontrollregel slår inn.
- **KI-forklaring** — Kort tekst skrevet av en språkmodell ut fra de hentede tallene.
- **Kildehenvisning** — Henvisning til FHI-tabellen tallene kommer fra: FHIs egen kildetekst for tabellen, tabellnummer, tabellnavn og dato for hentingen. For tabell 724 er kildeteksten «Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI).»
- **Mellomlagrede data** — Tall appen har hentet fra FHI tidligere og lagret, med tidspunkt for hentingen.

## 4. Datasett

Alle tre tabellene ligger i FHIs åpne statistikk-API under MSIS. De har ukentlige tall for hele landet fra uke 40 i 2024, og oppdateres hver torsdag.

| Tabell | Navn hos FHI | Virus | Virustype som brukes | Måltall |
| --- | --- | --- | --- | --- |
| 724 | RESPIaggr Influensa antall og andel | Influensa | Influensa (A+B) | Påvisninger, Testede, Andel (%) |
| 729 | RESPIaggr RSV antall og andel | RSV | RS-virus (A+B) | Påvisninger, Testede, Andel (%) |
| 731 | RESPIaggr SARS-CoV-2 antall og andel | SARS-CoV-2 | (ingen typeinndeling) | Påvisninger, Testede, Andel (%) |

Tabellnavnet for 724 er bekreftet mot metadataene 23. november 2026.

Felles valg for alle tre tabellene i v1:

- **Overvåkingstype:** vanlig klinisk praksis (Non-Sentinel). Det gir flest prøver og dermed færre usikre uker. Fyrtårnsystemet er en mulig utvidelse.
- **Virustype:** totalen. For RSV har vi sjekket at «RS-virus (A+B)» også tar med prøver med ukjent type (se `addendum.md`).
- **Aldersgruppe:** «Alle» er standard. Brukeren kan velge én av de seks aldersgruppene. «Ukjent alder» tilbys ikke.

**Sesong.** PRD-en bruker uke 40 til uke 20 året etter. Vi har sjekket dette mot metadataene for tabell 724: tabellen har ingen egen sesongdimensjon, bare år og uke. Metadataene sier at influensaepidemiene kommer fra desember til april, at en sesong navngis med to årstall («2024/2025»), og at dataene starter i uke 40 i 2024. Uke 40–20 dekker desember–april og stemmer med datastarten, men sluttuken (uke 20) står ikke i metadataene. Valget er derfor vårt eget, i tråd med vanlig praksis for overvåking av luftveisvirus.

Tilgjengelige sesonger per 20. november 2026: 2024/2025, 2025/2026 og 2026/2027 (pågår).

Tabell 733 («Oversikt luftveisagens», fylkestall) er ikke med i v1. Det tidligere notatet om 733 som strekkmål gjelder ikke lenger.

## 5. Maler

| Mal | Spørsmål | Felt brukeren velger | Status |
| --- | --- | --- | --- |
| Mal 1 – utvikling uke for uke | «Vis andel positive tester for [virus] i sesongen [sesong]» | Virus, sesong, aldersgruppe (valgfri) | v1 |
| Mal 2 – sammenligning av sesonger | «Sammenlign [virus] denne sesongen med forrige» | Virus, aldersgruppe (valgfri) | v1 |
| Mal 3 – aldersfordeling | «Sammenlign aldersgruppene for [virus] i sesongen [sesong]» | Virus, sesong | v1 |

*Endret 7. desember 2026: Irenes beslutning.* v1 har tre maler. Mal 2 er ikke lenger strekkmål. Alle tre malene har KI-forklaring (kapittel 6.6). Mal 2 har alt mal 1 har: graf, tabell, usikre uker, varsel, kildehenvisning, begrepsforklaringer, KI-forklaring, «Hent nyeste tall nå» og «Les mer hos FHI». Mal 3 er aldersfordeling (FR-33, FR-34). Den er så lik mal 1 som mulig: faner, «Du ser nå», varsel, nøkkeltall, graf, tabell, kildehenvisning, begrepsforklaringer, KI-forklaring, «Hent nyeste tall nå», «Les mer hos FHI» og lenken for å åpne siden på telefonen. *Endret 8. desember 2026: Irenes beslutning.*

Rekkefølge: Mal 1 bygges ferdig og testes for influensa før RSV og SARS-CoV-2 legges til. Mal 2 påbegynnes først når mal 1 virker for alle tre virusene og testene består.

Mal 4 (fylker) er ikke med (se kapittel 9). Mal 3 er aldersfordeling. *Endret 7. desember 2026: Irenes beslutning.* Spørsmålet og feltene står i tabellen over og i FR-33. *Endret 8. desember 2026: Irenes beslutning.*

## 6. Funksjoner og krav

### 6.0 Skisse av hovedskjermen

Hovedskjermen er én side. Fra 25. november 2026 er dette resultatsiden, og appen har i tillegg en forside med viruskort (FR-27). På resultatsiden er viruset valgt fra forsiden, og sesong og aldersgruppe kan endres. På mobil ligger delene under hverandre i samme rekkefølge.

Skissen er fra 20. november 2026. Fra 7. desember 2026 har resultatsiden også faner (FR-1), «Du ser nå» under skjemaet (FR-32), nøkkeltall over grafen (FR-30) og en lenke for å åpne siden på telefonen (FR-31). Rekkefølgen er: faner og spørsmål, skjema, varsel, nøkkeltall, graf, tabell. *Endret 7. desember 2026: Irenes beslutning.*

```
┌────────────────────────────────────────────────────────────────────┐
│ FHI Helsedata-utforsker                                            │
├────────────────────────────────────────────────────────────────────┤
│ 1  VELG SPØRSMÅL                                                   │
│    Mal:          [ Andel positive tester uke for uke         ▾ ]   │
│    Virus:        ( ) Influensa  ( ) RSV  ( ) SARS-CoV-2            │
│    Sesong:       [ 2026/2027 ▾ ]                                   │
│    Aldersgruppe: [ Alle aldersgrupper ▾ ]        [ Vis tallene ]   │
├────────────────────────────────────────────────────────────────────┤
│ ⚠ 2  VARSEL: For tynt datagrunnlag                                 │
│    • [fet]Utvalget har bare 6 positive prøver.[/fet] Det trengs …  │
│    Tallene bør derfor tolkes med forsiktighet.                     │
│    [ Hva betyr dette? ]                                            │
├──────────────────────────────────────────┬─────────────────────────┤
│ 3  GRAF                                  │ 4  TABELL               │
│ Andel positive (%)                       │ Uke  Andel Tester Pos.  │
│  20 ┤            ●──●                    │ 40   1,0 %  1 210  12   │
│  10 ┤      ●──●─╯    ╲●                  │ 41   1,1 %  1 305  15   │
│   0 ┼──●──●            ○ ← usikker uke   │ ...                     │
│     40  44  48  52  4   8                │ 7*  20,8 %     24   5   │
│  ● = sikker uke  ○ = usikker uke         │ * færre enn 30 tester   │
├──────────────────────────────────────────┴─────────────────────────┤
│ Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa,    │
│ Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa       │
│ antall og andel». Hentet 20.11.2026 kl. 14:05.                     │
│ FHI publiserer nye tall hver torsdag.   [ Hent nyeste tall nå ]    │
├────────────────────────────────────────────────────────────────────┤
│ 5  HVA BETYR ORDENE?                                               │
│    ▸ Andel positive  ▸ Test og positiv prøve  ▸ Sesong             │
│    ▸ Aldersgruppe  ▸ Overvåkingstype  ▸ MSIS                       │
│    ▸ For tynt datagrunnlag                                         │
├────────────────────────────────────────────────────────────────────┤
│ 6  FORKLARING (skrevet av KI)                                      │
│    «Andelen positive influensatester steg fra 1 % i uke 40 til     │
│    ...»                                                            │
│    Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, │
│    Folkehelseinstituttet (FHI), tabell 724. Hentet 20.11.2026.     │
└────────────────────────────────────────────────────────────────────┘
```

Tallene i skissen er bare illustrasjon. Varselet (2) ligger over grafen, slik at brukeren ser det før tallene. Uten varsel vises ikke boks 2. Uten KI-nøkkel står det i boks 6 at forklaringen krever en nøkkel, mens resten virker.

### 6.1 Velge mal og utvalg

Brukeren velger mal og fyller ut feltene i malen. Realiserer UJ-1 og UJ-2.

#### FR-1: Velge mal

Brukeren kan velge en mal fra en liste.

- Listen viser mal 1, mal 2 og mal 3. *Endret 7. desember 2026: Irenes beslutning.* *Endret 8. desember 2026: Irenes beslutning.*
- Hver mal vises som et spørsmål på vanlig norsk, ikke som tabellnavn eller kode.
- På resultatsiden velges malen med faner med korte navn som får plass på 375 px: «Uke for uke» (mal 1), «Mot i fjor» (mal 2) og «Aldersgrupper» (mal 3). Hele spørsmålet står som overskrift under fanene. Fanen som er valgt, har tykk strek under og fet skrift, ikke bare farge. *Endret 7. desember 2026: Irenes beslutning.*
- Virus og sesong følger med når brukeren bytter fane. Aldersgruppen følger med mellom mal 1 og mal 2, men ikke til mal 3. *Endret 7. desember 2026: Irenes beslutning.* Går brukeren fra mal 3 til mal 1 eller mal 2, er aldersgruppen «Alle aldersgrupper». Går brukeren fra mal 2 til mal 3, er sesongen den siste sesongen med data, fordi mal 2 ikke har sesongvalg. *Endret 8. desember 2026: Irenes beslutning.*

#### FR-2: Velge virus

Brukeren kan velge ett virus: influensa, RSV eller SARS-CoV-2.

- Hvert virus hentes fra riktig tabell: influensa → 724, RSV → 729, SARS-CoV-2 → 731.

#### FR-3: Velge sesong

Brukeren kan velge én sesong blant dem FHI har data for.

- Listen viser bare sesonger med minst én publisert uke (per 20.11.2026: 2024/2025, 2025/2026, 2026/2027).
- Standardvalget er siste sesong.
- Sesongen gjelder fra uke 40 til og med uke 20 året etter. For sesongen som pågår, slutter perioden ved siste publiserte uke.
- I år med uke 53 (for eksempel 2026) er uke 53 en vanlig uke i sesongen.

#### FR-4: Velge aldersgruppe

Brukeren kan velge aldersgruppe. Valget er frivillig.

- Standardvalget er «Alle aldersgrupper».
- Valgene er de seks aldersgruppene i kapittel 3. «Ukjent alder» tilbys ikke.

#### FR-5: Hindre ugyldige valg

Appen godtar bare utvalg som finnes i listene.

- Hvis et felt mangler eller har en verdi som ikke finnes (for eksempel i en manipulert URL), hentes ingen data, og appen viser en melding på norsk om hva som må rettes.

#### FR-32: Vise hvilket utvalg som vises

*Lagt til 7. desember 2026: Irenes beslutning.* Etter funn 1 i brukertesten: en testperson byttet aldersgruppe uten å trykke «Vis tallene», og leste tallene for alle aldre uten å merke det.

- Rett under skjemaet står «Du ser nå:» og utvalget som vises, for eksempel «Influensa, sesongen 2025/2026, alle aldersgrupper» (løsning C).
- Endrer brukeren sesong eller aldersgruppe uten å trykke «Vis tallene», står det ved knappen: «Du har endret valget. Trykk «Vis tallene» for å se de nye tallene.» Teksten forsvinner hvis valget settes tilbake. Den leses opp av skjermlesere (`aria-live="polite"`) (løsning B).
- Uten JavaScript står bare «Du ser nå».

### 6.2 Hente data

Appen henter tallene fra FHIs åpne API eller fra mellomlagrede data. Hvilke data som hentes, styres av faste regler i koden, ikke av KI.

#### FR-6: Hente riktige tall

Appen henter positive prøver, tester og andel positive per uke for utvalget.

- Henting bruker tabellen fra FR-2, overvåkingstypen vanlig klinisk praksis, totalen for virustypen og valgt aldersgruppe.
- For de 10 spørsmålene i testsettet (SM-1) gir appen de samme tallene som fasiten, som er hentet manuelt fra FHI.

#### FR-7: Mellomlagre data

Appen lagrer hentede tall sammen med tidspunktet for hentingen.

- Et utvalg som er hentet tidligere, kan vises uten nytt kall til FHI.
- Mellomlagrede data som ble hentet for 24 timer siden eller mer, regnes som utdaterte og hentes på nytt neste gang utvalget vises.
- Begrunnelse: Fast levetid virker uansett når på torsdagen FHI publiserer. En regel knyttet til et klokkeslett torsdag ville regnet gamle tall som ferske i en hel uke hvis tallene ble hentet etter klokkeslettet, men før FHI faktisk hadde publisert. Ett døgns forsinkelse er greit for ukentlige tall, og FR-25 lar brukeren hente nye tall med en gang.

#### FR-8: Håndtere at FHI-API-et ikke svarer

Når FHI-API-et ikke svarer, gir feil eller ikke har svart innen 10 sekunder, sier appen tydelig fra. Realiserer UJ-3.

Begrunnelse for 10 sekunder: Brukeren venter neppe lenger før hen tror appen har hengt seg. Mellomlagrede tall vises uansett innen 5 sekunder (NFR-2).

- Appen viser en feilmelding på norsk, uten tekniske feilkoder, som sier at tallene ikke kunne hentes fra FHI akkurat nå.
- Hvis det finnes mellomlagrede data for utvalget, vises de med teksten «Sist lagrede tall, hentet [dato og klokkeslett]».
- Hvis det ikke finnes mellomlagrede data, vises ingen graf eller tabell. Feilmeldingen foreslår å prøve igjen senere.
- Kontrollreglene og begrepsforklaringene gjelder også for mellomlagrede data.

#### FR-25: Hente nyeste tall nå

*Lagt til 20. november 2026, etter at PRD-en var ferdig.*

Brukeren kan be appen hente tallene fra FHI på nytt, uten å vente på at de mellomlagrede tallene blir utdaterte (FR-7).

- Siden viser når tallene ble hentet (dato og klokkeslett), og at FHI publiserer nye tall hver torsdag.
- En knapp «Hent nyeste tall nå» henter tallene for utvalget fra FHI på nytt uten å bruke mellomlagringen, og lagrer de nye tallene med nytt hentetidspunkt.
- Mens hentingen pågår, er knappen deaktivert, slik at gjentatte trykk ikke starter nye kall.
- Hvis FHI ikke svarer, gjelder FR-8: sist lagrede tall vises med dato.
- Hvis tallene ikke har endret seg, gjenbrukes den lagrede KI-forklaringen.
- Knappen kan brukes med tastatur (NFR-5).

### 6.3 Graf og tabell

#### FR-9: Vise graf

Appen viser andel positive uke for uke som en linjegraf. Realiserer UJ-1.

- Én verdi per uke i sesongen, med uker langs den vannrette aksen og andel positive (%) langs den loddrette.
- Grafen har en tittel som gjentar utvalget, for eksempel «Influensa, sesongen 2025/2026, alle aldersgrupper».
- Manglende uker vises som brudd i linjen, ikke som 0. Det gjelder alle uker uten andel, også uker med skjult antall tester og uker med 0 tester. De har ikke noe punkt i grafen. I tabellen står tallene som «skjult», «mangler» eller «kan ikke regnes ut» (FR-11). *Endret 24. november 2026: Irenes beslutning.*
- Punktene blir mindre jo smalere grafen er, slik at de ikke overlapper på smale skjermer. *Endret 24. november 2026: Irenes beslutning.*
- Når brukeren holder musa over et punkt, viser den lille boksen (verktøytipset) uka, antall tester, antall positive prøver og andelen, med de samme tallene som i tabellen. *Endret 24. november 2026: Irenes beslutning.*
- Grafen og tabellen henger sammen. Peker brukeren på en uke i grafen, markeres samme rad i tabellen. Peker brukeren på eller går med tastaturet til en rad i tabellen, markeres punktet i grafen. Markeringen er ikke bare farge: raden får fet skrift og strek over og under, og punktet blir større og får verktøytipset. *Endret 24. november 2026: Irenes beslutning.*
- Under grafen står en kort tekst. Har utvalget usikre uker, forklarer den fylt og åpen sirkel (FR-10). Uten usikre uker står «Alle ukene har nok tester.» i stedet for symbolene, slik at teksten ikke leses som at grafen bare viser sikre uker. Mangler en uke andel fordi antall positive er skjult, står også «Uker med skjulte tall gir brudd i linjen.» *Endret 3. desember 2026: Irenes beslutning etter brukertesten.*
- Toppuka (FR-30) markeres i grafen med egen farge (FHIs Rød 1), egen form (trekant) og en etikett, for eksempel «Høyeste: 28,8 %», eller «Høyeste så langt» i sesongen som pågår. Er toppuka usikker, er trekanten åpen, som andre usikre uker. *Endret 7. desember 2026: Irenes beslutning.*
- På smal skjerm (under 40em, for eksempel en telefon) er grafen høyere, viser færre ukeetiketter (høyst 6) og har større tekst. Teksten i grafen følger tekststørrelsen på siden, også med 200 % tekst. *Endret 7. desember 2026: Irenes beslutning.*
- Peker brukeren på en uke i grafen som er skjult i den korte tabellen på smal skjerm (FR-11), vises alle ukene i tabellen, og raden markeres. Grafen og tabellen stemmer alltid overens. *Endret 7. desember 2026: Irenes beslutning.*

#### FR-10: Markere usikre uker

Appen markerer usikre uker (færre enn 30 tester, skjult antall tester, eller flere positive prøver enn tester) i grafen og tabellen.

- Uker der antall tester er skjult, markeres som usikre selv om de ikke telles i R2 (se FR-15).
- Uker med flere positive prøver enn tester viser andelen som den er (over 100 %). De markeres som usikre og får en egen fotnote på enkel norsk: «Flere positive prøver enn tester denne uka. Det kan skyldes hvordan prøvene er registrert. Tolk tallet med forsiktighet.» De telles ikke i R2, som bare teller uker med færre enn 30 tester (FR-15). *Endret 24. november 2026: Irenes beslutning i story 2.4. Fotnoten: Endret 24. november 2026: Irenes beslutning.*
- En uke med 0 tester og flere enn 0 positive er usikker og får fotnoten, men ingen andel, fordi andelen ikke kan regnes ut. *Endret 24. november 2026: Irenes beslutning.*
- Usikre uker skilles fra andre uker med form (for eksempel åpen sirkel i stedet for fylt), ikke bare med farge.
- Grafen har en forklaring som sier hva markeringen betyr. Forklaringen av fylt og åpen sirkel vises under grafen bare når minst én uke er usikker. Uten usikre uker står «Alle ukene har nok tester.» (FR-9). Når ingen uke har en andel, vises ingen graf og heller ingen forklaring. *Endret 24. november 2026: Irenes beslutning.* *Endret 3. desember 2026: Irenes beslutning etter brukertesten.*
- I tabellen er usikre uker merket med tegn og fotnote.

#### FR-11: Vise tabell

Appen viser tallene i en tabell ved siden av eller under grafen.

- Kolonner i denne rekkefølgen: uke, andel positive, tester og positive prøver. Andel positive står som andre kolonne, slik at den synes uten å rulle på mobil. *Endret 3. desember 2026: Irenes beslutning etter brukertesten.*
- Er tabellen bredere enn skjermen, står «Rull sidelengs i tabellen for å se alle kolonnene» over tabellen. Hintet vises ikke når hele tabellen får plass. *Endret 3. desember 2026: Irenes beslutning etter brukertesten.*
- Tallene i tabellen er de samme som i grafen.
- På smal skjerm (under 40em) viser tabellen de siste 8 ukene, teksten «Tabellen viser de siste 8 av 33 ukene.» og knappen «Vis alle ukene». Etter et trykk viser knappen «Vis bare de siste ukene». Uten JavaScript, og på bredere skjerm, vises alle ukene. *Endret 7. desember 2026: Irenes beslutning.*
- Skjulte verdier vises som «skjult» eller «mangler», ikke som 0. «mangler» brukes bare når et tall er skjult. En uke med 0 tester viser «kan ikke regnes ut» i kolonnen for andel positive. *Endret 24. november 2026: Irenes beslutning.*
- Andelen vises med én desimal og komma, for eksempel «20,8 %». *Endret 24. november 2026: Irenes beslutning.*

#### FR-30: Nøkkeltall over grafen

*Lagt til 7. desember 2026: Irenes beslutning.*

Over grafen står noen få tall, slik at brukeren ser hovedtrekkene uten å lese hele grafen.

- «Høyeste»: uka med høyest andel og andelen, for eksempel «28,8 % i uke 51». I sesongen som pågår står det «Høyeste så langt». Toppuka velges blant alle ukene med andel, også usikre uker. Er toppuka usikker, står «usikker uke» ved tallet, og R6 slår inn (FR-29). Andelene sammenlignes uavrundet. Har flere uker nøyaktig samme høyeste andel, er det den første.
- «Siste uke med tall»: den siste uka med andel, og andelen. Er uka usikker, står «usikker uke» ved tallet.
- Endringen fra uka før og fra 4 uker før den siste uka med tall, i prosentpoeng, med begge andelene i parentes som i mal 2 (FR-23): «opp 2,1 prosentpoeng (5,3 % mot 3,2 %)», «ned 0,4 prosentpoeng (2,8 % mot 3,2 %)» eller «uendret (3,2 % mot 3,2 %)». Den første andelen er alltid den siste uka med tall. *Endret 8. desember 2026: Irenes beslutning.* Endringen regnes av de avrundede andelene, så den stemmer med tabellen. Mangler en av ukene andel, står «kan ikke regnes ut». Går sesongen ikke så langt tilbake, vises ikke linjen. Er uka det regnes fra usikker, står det ved tallet.
- Endringen er nøytral. Appen sier ikke om den er stor eller liten (kapittel 8). Det kan KI-forklaringen gjøre, fordi den får alle ukene.
- «Prosentpoeng» forklares i «Hva betyr ordene?» (FR-13). *Endret 8. desember 2026: Irenes beslutning.*
- Uten noen uke med andel vises ingen nøkkeltall.

#### FR-12: Vise kildehenvisning

Appen viser kildehenvisning under graf og tabell.

- Kildehenvisningen begynner med FHIs egen kildetekst for tabellen, ordrett slik den står i metadataene (se `addendum.md`). For tabell 724: «Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI).»
- Deretter kommer tabellnummer, tabellnavn og dato for hentingen.
- Kildehenvisningen vises også når KI-forklaringen mangler.

Endret 23. november 2026: bruker FHIs ordlyd fra story 1.4.

### 6.4 Begrepsforklaringer

#### FR-13: Vise faste begrepsforklaringer

Appen har faste, korte forklaringer på enkel norsk for disse begrepene: andel positive, prosentpoeng, test og positiv prøve, sesong, aldersgruppe, overvåkingstype, MSIS og «for tynt datagrunnlag». *Endret 8. desember 2026: Irenes beslutning: prosentpoeng er lagt til, med teksten «Forskjellen mellom to prosenttall. Går andelen fra 2 % til 3 %, er det opp 1 prosentpoeng.»*

- Tekstene er skrevet på forhånd og ligger i koden, ikke laget av KI.
- Hver forklaring er på høyst tre setninger og bruker ingen andre faguttrykk uten å forklare dem.
- Forklaringen av overvåkingstype sier at v1 bruker vanlig klinisk praksis, og nevner kort hva fyrtårnsystemet er.
- Forklaringene kan åpnes med både mus og tastatur.

### 6.5 Varsel om tynt datagrunnlag

Appen sjekker hvert utvalg mot seks faste kontrollregler (R6 er lagt til 7. desember 2026: Irenes beslutning). Hvis minst én slår inn, vises et varsel om tynt datagrunnlag. Reglene beregnes i koden, ikke av KI, og gir samme svar hver gang for de samme tallene. Realiserer UJ-2.

Alle reglene beregnes over **ukene i utvalget**: ukene i valgt sesong (uke 40 til uke 20, eller til siste publiserte uke) for valgt virus og aldersgruppe. I mal 3 er det ukene i perioden for hver aldersgruppe (FR-34). *Endret 8. desember 2026: Irenes beslutning.*

**Hvilke regler slår inn i ekte data?** Vi sjekket tallene 20.11.2026 for SARS-CoV-2 (alle aldersgrupper) og RSV (0–4 og 80+ år) med vanlig klinisk praksis. Alle uker hadde minst 129 tester, og ingen verdier var skjult. R2 og R3 slo derfor ikke inn for noen av disse utvalgene. Varsler i ekte data kommer fra R1 (smale aldersgrupper tidlig i sesongen som pågår, for eksempel RSV 80+ år i 2026/2027 med 6 positive prøver), R4 (de første ukene av en ny sesong) og R5 (sesongen 2024/2025). R2 og R3 beholdes som sikring, for eksempel hvis FHI endrer dataene eller fyrtårnsystemet tas med senere, og testes med konstruerte testdata.

#### FR-14: R1 – få positive prøver

Appen viser varsel når summen av positive prøver i utvalget er mindre enn 20.

- 19 positive prøver → varsel. 20 positive prøver → ikke varsel etter R1.
- Skjulte verdier telles ikke med i summen.
- Begrunnelse: CDC/NCHS regner rater basert på færre enn 20 tilfeller som upålitelige (relativ usikkerhet over ca. 22 %).

#### FR-15: R2 – mange uker med få tester

Appen viser varsel når mer enn 20 % av ukene i utvalget har et kjent antall tester som er mindre enn 30.

- 20 uker der 4 har færre enn 30 tester (20 %) → ikke varsel. 20 uker der 5 har færre enn 30 tester (25 %) → varsel.
- En uke med 29 tester teller. En uke med 30 tester teller ikke.
- Uker der antall tester er skjult, telles ikke i R2, men under R3, slik at samme uke ikke teller to ganger. De regnes likevel som usikre uker i grafen og tabellen (FR-10).
- Begrunnelse: NCHS krever minst 30 observasjoner for andeler. 20 % er samme grense som FHI bruker for å skjule hele tidsserier.

#### FR-16: R3 – mange manglende uker

Appen viser varsel når mer enn 20 % av ukene i utvalget er manglende uker.

- En uke er manglende når antall tester eller antall positive prøver (minst én av de to) er en skjult verdi (`..`, `.`, `:`) eller mangler, fordi andelen positive da ikke kan regnes ut.
- 10 uker der 2 er manglende (20 %) → ikke varsel. 10 uker der 3 er manglende (30 %) → varsel.
- En uke der begge verdiene er skjult, teller som én manglende uke, ikke to.
- Begrunnelse: FHI skjuler hele tidsserier når mer enn 20 % av verdiene er skjult.

#### FR-17: R4 – for få uker

Appen viser varsel når utvalget har færre enn 3 uker med data.

- 2 uker → varsel. 3 uker → ikke varsel etter R4.
- Det betyr at varselet alltid vises i de to første ukene av en ny sesong (uke 40 og 41).
- En uke har data når den ikke er en manglende uke.
- Begrunnelse: To datapunkter viser bare én endring. Tre er minimum for å se en retning (opp, ned eller flat).

#### FR-18: R5 – perioden går over 1. mars 2025

Appen viser varsel når utvalget har minst én uke som starter før 1. mars 2025, og minst én uke som slutter 1. mars 2025 eller senere.

- I mal 1 gir sesongen 2024/2025 alltid varsel etter R5. Sesongene 2025/2026 og 2026/2027 gir aldri varsel etter R5. I mal 3 kan R5 ikke slå inn (FR-34). *Endret 8. desember 2026: Irenes beslutning.*
- Begrunnelse: Fra 1. mars 2025 er alle norske mikrobiologiske laboratorier med i MSIS-labdatabasen, så tall før og etter kan ikke sammenlignes direkte (FHI, metadata for tabell 724, 729 og 731).

#### FR-29: R6 – toppuka er usikker

*Lagt til 7. desember 2026: Irenes beslutning.*

Appen viser varsel når uka med høyest andel (toppuka i FR-30) er en usikker uke.

- Toppuka har 29 tester → varsel. Toppuka har 30 tester → ikke varsel etter R6.
- En toppuke med flere positive prøver enn tester gir varsel.
- Usikre uker som ikke er toppuka, gir ikke varsel etter R6.
- Teksten sier hvilken uke det gjelder og hvorfor, for eksempel «Uka med høyest andel, uke 49, er usikker fordi den har bare 29 tester. Toppen i grafen kan derfor være tilfeldig.»
- Begrunnelse: Nøkkeltallet «Høyeste» og etiketten i grafen trekker blikket mot toppuka. En topp fra en uke med få tester kan være tilfeldig, og det skal brukeren få vite.
- Per 7.12.2026 slår R6 ikke inn for noen av de 10 utvalgene i testsettet. Toppuka har der minst 729 tester.

#### FR-19: Vise varselet

Når minst én kontrollregel slår inn, viser appen varselet over grafen. Varselet sier hvilke regler som slo inn.

- Varselet lister hver regel som slo inn, med en setning på enkel norsk og de faktiske tallene, for eksempel «6 av 20 uker har færre enn 30 tester».
- Overskriften er «For tynt datagrunnlag» for alle regler. Begrunnelsen står rett under overskriften, og første setning i hver begrunnelse er uthevet med fet skrift. Deretter står «Tallene bør derfor tolkes med forsiktighet.», og lenken «Hva betyr dette?» står nederst. Teksten til hver regel er den samme som før, og KI-prompten bruker den uendret. *Endret 3. desember 2026: Irenes beslutning etter brukertesten.*
- Når ingen regel slår inn, vises ikke varselet.
- Varselet skilles fra resten av siden med ikon og overskrift, ikke bare med farge.
- Varselet har FHIs Rød 3 (#FBD1CD) som bakgrunn, slik at det er tydelig rosa. Rammen og ikonet har Rød 1 (#D14641), og ikonet har minst 3:1 kontrast mot bakgrunnen. *Endret 24. november 2026: Irenes beslutning.*
- Varselet har en lenke til begrepsforklaringen for «for tynt datagrunnlag», nederst i varselet. Lenken har FHIs Blå 1 (#393C61) og er understreket. Kontrasten mot den rosa bakgrunnen er 7,6:1, over kravet på 4,5:1. *Endret 24. november 2026: Irenes beslutning.*
- For hvert tilfelle i testsettet (SM-3) gir R1–R6 riktig resultat og riktig begrunnelse. *Endret 7. desember 2026: Irenes beslutning.*

### 6.6 KI-forklaring

En språkmodell skriver en kort forklaring av tallene. Dette er det eneste KI-en gjør i v1. Alle tre malene har KI-forklaring. *Endret 7. desember 2026: Irenes beslutning.*

#### FR-20: Skrive KI-forklaring

Appen lager en kort forklaring av hva tallene i utvalget viser, med enkle ord. Realiserer UJ-1.

- Språkmodellen får bare de hentede tallene, utvalget og resultatet av kontrollreglene.
- Forklaringen er merket «Skrevet av KI».
- Forklaringen er på norsk og høyst 120 ord.
- Kildehenvisningen fra FR-12 vises sammen med forklaringen.
- Forklaringen settes inn i et område med `aria-live="polite"`, slik at skjermlesere leser den opp når den kommer.
- Mens forklaringen hentes, står det «Forklaringen lages …» i området.

#### FR-21: Krav til innholdet i KI-forklaringen

KI-forklaringen må følge disse reglene. De sjekkes med sjekklisten i SM-4.

- Den bruker bare tall som finnes i de hentede dataene.
- Den gjetter ikke på årsaker, for eksempel vær, vaksiner eller tiltak.
- Den bruker ingen faguttrykk uten å forklare dem.
- Når varselet vises, sier forklaringen at tallene er usikre, og hvorfor.

*Endret 12. desember 2026: Irenes beslutning etter SM-4.* Fem regler fra vurderingen i SM-4 (`docs/sm4-vurdering.md`) gjelder i tillegg. Regel 1, 2 og 4 gjelder alle tre malene, regel 3 gjelder mal 1 og mal 2, og regel 5 står i FR-23:

1. Forklaringen skriver ikke «vær forsiktig», men at tallene er usikre, og hvorfor, for eksempel «Tallene er usikre fordi …».
2. Er en andel avrundet til 0,0 %, men det finnes positive prøver, skriver forklaringen det nøyaktige antallet positive. «Ingen påvist» brukes bare når det er 0 positive.
3. Forklaringen kaller ikke andelen «lav», «svært lav» eller «høy», men beskriver bevegelsen med oppgang, nedgang eller stabil. Stabil betyr at andelen endret seg mindre enn 0,5 prosentpoeng fra uka før. Grensen er hentet fra CDC (FluView, «U.S. Influenza Surveillance: Purpose and Methods»), der den er satt ut fra svingningene i perioder med lite influensa. Tallet for endringen skrives ikke, så det kommer ingen nye tall. I mal 2 går regelen om retning i FR-23 foran. Regelen gjelder ikke mal 3, fordi mal 3 viser én samlet andel per aldersgruppe for perioden og ingen utvikling uke for uke.
4. Forklaringen har korte setninger med høyst to tall i hver, så teksten er lett å følge.
5. Mal 2: se FR-23.

#### FR-22: Uten KI-nøkkel eller ved feil fra språkmodellen

Når KI-nøkkelen mangler, eller språkmodellen gir feil, virker resten av appen. Realiserer UJ-4.

- Uten nøkkel står det i forklaringsfeltet at KI-forklaringen krever en nøkkel, og at graf, tabell og varsel er komplette uten den.
- Ved feil fra språkmodellen står det at forklaringen ikke kunne lages akkurat nå.
- Hvis selve hentingen av forklaringen feiler, for eksempel ved nettverksfeil, vises den samme meldingen.
- Graf, tabell, begrepsforklaringer, varsel og kildehenvisning vises i begge tilfellene.

### 6.7 Mal 2 – sammenligning av sesonger

*Endret 7. desember 2026: Irenes beslutning.* Mal 2 er med i v1 og er ikke lenger strekkmål. Mal 2 har alt mal 1 har: graf, tabell, usikre uker, varsel, kildehenvisning, begrepsforklaringer, KI-forklaring, «Hent nyeste tall nå» og «Les mer hos FHI». Mal 2 bygger på resultatsiden for mal 1 fra story 5.3 og bruker fanene (FR-1), nøkkeltallene (FR-30), toppuka i grafen (FR-9), R6 (FR-29), «Du ser nå» (FR-32), den korte tabellen på smal skjerm (FR-11) og lenken til telefonen (FR-31). *Endret 7. desember 2026: Irenes beslutning.*

#### FR-23: Sammenligne to sesonger

Brukeren kan velge mal 2, virus og eventuelt aldersgruppe, og se denne sesongen og forrige sesong i samme graf.

- «Denne sesongen» er siste sesong med data. «Forrige» er sesongen før.
- Mal 2 velges med fanen «Mot i fjor», som er fane nummer to etter «Uke for uke» (FR-1), eller med lenken «Sammenlign med forrige sesong» under hvert viruskort på forsiden. Virus og aldersgruppe følger med. Mal 2 har ikke noe sesongvalg. Hele spørsmålet står som overskrift under fanene, for eksempel «Sammenlign RSV denne sesongen med forrige». *Endret 7. desember 2026: Irenes beslutning.*
- Begge sesongene vises uke for uke fra uke 40, slik at samme uke i sesongen ligger på samme sted.
- 2026 har uke 53. Når bare den ene sesongen har uke 53, vises den uken bare for den sesongen, og den andre sesongen har ikke noe punkt der.
- De to linjene skilles med linjetype (hel og stiplet) og etiketter direkte på grafen, ikke bare med farge.
- Toppuka i hver sesong markeres som i mal 1: trekant, egen farge og etikett, for eksempel «Høyeste så langt: 0,3 %» for denne sesongen og «Høyeste forrige sesong: 16,7 %» for forrige (FR-9). *Endret 7. desember 2026: Irenes beslutning.*
- Over grafen står nøkkeltall som i FR-30: «Høyeste så langt» og «Siste uke med tall» for denne sesongen, «Høyeste» for forrige sesong, og andelen i forrige sesong i samme uke i sesongen som siste uke med tall. Forskjellen i den uka står nøytralt i prosentpoeng, med begge andelene i parentes, for eksempel «2,1 prosentpoeng høyere enn forrige sesong (5,3 % mot 3,2 %)», «0,4 prosentpoeng lavere enn forrige sesong (2,8 % mot 3,2 %)» eller «lik forrige sesong (3,2 % mot 3,2 %)». Den første andelen er alltid denne sesongen. Mangler en av ukene andel, står «kan ikke regnes ut». *Endret 7. desember 2026: Irenes beslutning.*
- Tabellen viser begge sesongene side om side: uke, andel positive for hver sesong, og tester og positive prøver for hver sesong. På smal skjerm vises 8 uker som i FR-11, til og med siste uke med tall i sesongen som pågår, ikke de siste 8 ukene av sesongen. Ellers ville den korte tabellen bare vist uker uten tall for denne sesongen. Teksten over knappen er for eksempel «Tabellen viser 8 av 33 uker, til og med siste uke med tall i sesongen 2026/2027.» *Endret 7. desember 2026: Irenes beslutning. Endret 8. desember 2026: Irenes beslutning.*
- Kildehenvisningen (FR-12), begrepsforklaringene (FR-13), «Hent nyeste tall nå» (FR-25) og «Les mer hos FHI» (FR-28) vises som for mal 1. *Endret 7. desember 2026: Irenes beslutning.*
- Mal 2 har KI-forklaring etter FR-20–FR-22. Språkmodellen får tallene for begge sesongene og resultatet av kontrollreglene for hver sesong. *Endret 7. desember 2026: Irenes beslutning.*
- KI-forklaringen for mal 2 følger reglene i FR-21, og i tillegg disse fire (Irenes beslutning 7. desember 2026):
  - Sammenlign samme uke i sesongen, ikke samme dato.
  - Si hvilken sesong som ligger høyest nå, og om toppen kom tidligere eller senere. *Endret 12. desember 2026: Irenes beslutning etter SM-4.* Når sesongen som pågår ikke er ferdig, skal forklaringen si at det ikke kan sies ennå om toppen kommer tidligere eller senere (regel 5 fra SM-4).
  - Ikke kall forskjellen en trend når sesongen som pågår har få uker. «Få uker» er bestemt slik (Irenes beslutning 7. desember 2026):
    - **Influensa:** Så lenge andelen i sesongen som pågår ikke har vært 10 % eller mer i noen uke, skal forklaringen ikke si at andelen går opp eller ned, bare beskrive tallene. Kilde: FHIs utbruddsgrense for influensa (10 % positive av testede) og ECDCs regel om at trender på basisnivå ikke sier noe (ECDC, «Indicators of influenza activity»). Usikre uker (FR-10) teller ikke, og andelen sjekkes avrundet til én desimal, slik tabellen viser den: 9,96 % vises som 10,0 % og teller. *Endret 8. desember 2026: Irenes beslutning.*
    - **RSV og SARS-CoV-2:** Forklaringen skal ikke si noe om retning før sesongen som pågår har minst 3 uker med tall. Jeg fant ingen standard for disse virusene hos FHI, ECDC eller CDC. Grensen er valgt for å henge sammen med R4 (FR-17), som også krever 3 uker med tall for å se en retning.
    - Koden avgjør hvilken regel som gjelder, ut fra viruset og tallene for sesongen som pågår, og setter bare den regelen inn i prompten. «Uker med tall» teller som i R4: uker som ikke er manglende. Tester med konstruerte data sjekker at riktig regel står i prompten for hvert virus, at den forsvinner når grensen er nådd, og for influensa at usikre uker ikke teller og at grensen gjelder den avrundede andelen. *Endret 8. desember 2026: Irenes beslutning.*
  - Si hvilken sesong et varsel gjelder.
- Prompten for mal 2 står i en egen fil (`prompts/forklaring-mal2.md`). Den har de samme reglene som prompten for mal 1, og de fire reglene over. Prompten for mal 1 endres ikke, så de lagrede forklaringene for testsettet (SM-4, story 7.4) gjelder fortsatt. *Endret 7. desember 2026: Irenes beslutning.* *Endret 12. desember 2026: Irenes beslutning etter SM-4.* Promptene for alle tre malene har fått de fem reglene fra SM-4 der de passer (FR-21), også prompten for mal 1. De lagrede forklaringene er derfor laget på nytt (SM-4).

#### FR-24: Kontrollregler for mal 2

Kontrollreglene R1–R6 beregnes for hver sesong for seg. Varselet vises hvis minst én regel slår inn for én av sesongene, og sier hvilken sesong det gjelder: hver begrunnelse begynner med sesongen, for eksempel «Sesongen 2026/2027: Utvalget har bare 6 kjente positive prøver …». *Endret 7. desember 2026: Irenes beslutning.*

- Per 20.11.2026 sammenligner mal 2 sesongen 2026/2027 med 2025/2026. Ingen av dem går over 1. mars 2025, så R5 slår ikke inn. R5 slår bare inn hvis forrige sesong er 2024/2025.
- Tidlig i sesongen som pågår kan R1 og R4 slå inn for «denne sesongen».
- En uke 53 som bare finnes i den ene sesongen, telles ikke som manglende uke i R3 for den andre sesongen.

### 6.8 Mal 3 – aldersfordeling

*Lagt til 8. desember 2026: Irenes beslutning.* Mal 3 viser hvordan andelen positive fordeler seg på aldersgruppene de siste ukene. Når noe ikke er bestemt her, er mal 3 så lik mal 1 som mulig.

#### FR-33: Sammenligne aldersgruppene

Brukeren kan velge mal 3, virus og sesong, og se andelen positive for hver aldersgruppe i de 4 siste ukene med tall.

- Mal 3 velges med fanen «Aldersgrupper», som er fane nummer tre (FR-1), eller med lenken «Se aldersgruppene» under hvert viruskort på forsiden (FR-27). Hele spørsmålet står som overskrift under fanene, for eksempel «Sammenlign aldersgruppene for influensa i sesongen 2026/2027».
- Brukeren velger virus og sesong som i mal 1 (FR-2, FR-3). Mal 3 har ikke noe valg for aldersgruppe. Standardsesongen er den siste sesongen med data.
- Mal 3 viser de seks aldersgruppene i kapittel 3, fra yngst til eldst: 0–4, 5–14, 15–29, 30–64, 65–79 og 80+ år. «Alle aldersgrupper» og «Ukjent alder» er ikke med.
- **Perioden** er de 4 siste ukene med tall i sesongen, de samme 4 ukene for alle gruppene. I en avsluttet sesong er det uke 17–20. I sesongen som pågår er det de 4 siste publiserte ukene. Har sesongen færre enn 4 uker med tall, brukes alle ukene så langt, og siden sier hvor mange det er, for eksempel «Perioden: uke 40–41 (2 uker med tall så langt)».
- **Andelen for hver gruppe er samlet:** summen av positive prøver delt på summen av tester i de 4 ukene, ikke gjennomsnittet av de 4 ukeandelene. Andelen avrundes til én desimal som i tabellen i mal 1 (FR-11).
- **Summen av tester kalles ikke personer.** Samme person kan være testet i flere av ukene. Kolonnen heter «Tester (sum)», og under tabellen står «Tester er summen av testene i de 4 ukene. Samme person kan være testet i flere uker, så tallet er ikke antall personer.»
- **Usikker gruppe:** En gruppe er usikker etter samme regel som en usikker uke (FR-10), brukt på summen: færre enn 30 tester i sum, skjult antall tester i minst én av ukene, eller flere positive prøver enn tester i sum. Usikre grupper markeres i grafen og tabellen.
- Uker med skjulte tall telles ikke med i summen, som i R1 (FR-14).
- **Graf:** stående søyler, én for hver aldersgruppe. Andelen står alltid over hver søyle, også uten mus og på utskrift. Trykk, mus eller tastatur på en søyle viser tester og positive prøver for gruppa. En usikker gruppe har åpen søyle (bare ramme) og teksten «usikker» over søylen, ikke bare en annen farge (FR-10). Grafen har en tekstbeskrivelse for skjermleser, som i FR-9. Overskriften sier perioden, for eksempel «Influensa, andel positive per aldersgruppe, uke 45–48».
- **Tabell:** én rad for hver aldersgruppe, med aldersgruppe, andel positive, tester (sum) og positive prøver (sum). Alle seks radene vises også på smal skjerm, så mal 3 har ingen kort tabell. Usikre grupper har stjerne og fotnote som usikre uker i mal 1.
- **Nøkkeltall over grafen,** som i FR-30: «Perioden» (for eksempel «uke 45–48»), «Høyest andel» (gruppa og andelen) og «Lavest andel» (gruppa og andelen). «Høyest andel» velges blant alle gruppene med andel, også usikre grupper. Er gruppa usikker, står «usikker» ved tallet, og for «Høyest andel» slår R6 inn (FR-34). Andelene sammenlignes uavrundet. Har flere grupper nøyaktig samme andel, er det den yngste.
- Kildehenvisningen (FR-12), begrepsforklaringene (FR-13), «Du ser nå» (FR-32), «Hent nyeste tall nå» (FR-25), «Les mer hos FHI» (FR-28) og lenken for å åpne siden på telefonen (FR-31) vises som for mal 1.
- Mal 3 har KI-forklaring etter FR-20–FR-22. Språkmodellen får tallene for hver aldersgruppe, perioden og resultatet av kontrollreglene. Prompten står i en egen fil (`prompts/forklaring-mal3.md`), med de samme reglene som prompten for mal 1, unntatt regel 3 fra SM-4 i FR-21, og i tillegg disse tre. *Endret 12. desember 2026: Irenes beslutning etter SM-4.*
  - Sammenlign gruppene i samme periode, og si hvilken gruppe som har høyest andel.
  - Ikke kall summen av tester et antall personer.
  - Si hvilken gruppe et varsel eller en usikker gruppe gjelder.

#### FR-34: Kontrollregler for mal 3

Kontrollreglene R1–R6 beregnes for hver aldersgruppe for seg, som i mal 1, der de kan regnes ut. «Ukene i utvalget» er ukene i perioden (FR-33), ikke hele sesongen. Varselet vises hvis minst én regel slår inn for minst én gruppe. Hver begrunnelse begynner med gruppa, for eksempel «80+ år: Utvalget har bare 6 kjente positive prøver …». Reglene, grensene og tekstene er de samme som i mal 1.

- **R1** (FR-14): summen av positive prøver for gruppa i perioden er mindre enn 20.
- **R2** (FR-15): mer enn 20 % av ukene i perioden har færre enn 30 tester for gruppa. Med 4 uker er 1 uke 25 %, så én slik uke gir varsel.
- **R3** (FR-16): mer enn 20 % av ukene i perioden er manglende for gruppa. Med 4 uker gir én manglende uke varsel.
- **R4** (FR-17): gruppa har færre enn 3 uker med tall i perioden. Det skjer alltid når perioden har færre enn 3 uker, altså i de to første ukene av en ny sesong.
- **R6** (FR-29): gruppa med «Høyest andel» (FR-33) er usikker. Begrunnelsen er den samme som i mal 1: nøkkeltallet «Høyest andel» trekker blikket mot den gruppa, og en andel med få tester kan være tilfeldig. Gruppa har 29 tester i sum → varsel. 30 tester → ikke varsel etter R6. R6 gjelder bare gruppa med høyest andel, ikke de andre usikre gruppene, som markeres i grafen og tabellen.

**Regler som ikke kan slå inn i mal 3:**

- **R5** (FR-18) kan ikke slå inn. Perioden er de 4 siste ukene med tall i én sesong, enten tidlig i sesongen (oktober–desember) eller uke 17–20 (april–mai). Den går derfor aldri over 1. mars 2025. I sesongen 2024/2025 er perioden uke 17–20 i 2025, som er etter 1. mars 2025.

Grensetilfellene for R1–R4 og R6 i mal 3 testes med konstruerte data, som for mal 1 (SM-3).

### 6.9 Om appen

#### FR-26: Hvorfor ikke bare spørre en chatbot?

*Lagt til 24. november 2026: Irenes beslutning.*

Nederst på siden står en kort tekst med overskriften «Hvorfor ikke bare spørre en chatbot?» og denne teksten:

«En chatbot kan finne på tall eller bruke gamle tall, og den sier sjelden hvor tallene kommer fra. Denne appen henter tallene direkte fra Folkehelseinstituttet, viser når de ble hentet, og sier fra når det er for lite data til å konkludere. KI brukes bare til å forklare tallene med enkle ord, aldri til å lage dem.»

- Teksten er fast og står i koden, ikke laget av KI.
- Den vises på hele siden, også uten valgt utvalg og uten KI-nøkkel.
- Endret 25. november 2026: teksten står på forsiden (FR-27), ikke på resultatsiden.

#### FR-27: Forside med viruskort

*Lagt til 25. november 2026: Irenes beslutning etter tilbakemelding fra testperson.*

En testperson sa 25. november 2026, ordrett: «at appen mangler overganger som en forside, at når man trykker så kommer man til en annen side, at den gjør for lite». Appen får derfor en forside med tre viruskort.

- Forsiden har overskrift, introteksten «Se hvordan influensa, RSV og koronavirus utvikler seg uke for uke i Norge, med tall fra Folkehelseinstituttet. Appen sier fra når tallene er for usikre til å trekke konklusjoner, og forklarer ordene underveis.», tre kort, teksten fra FR-26 og avsenderlinjen.
- Hvert kort viser virusnavnet, andelen positive i siste uke med tall for sesongen som pågår og alle aldre, og hvilken uke det gjelder.
- Under hvert kort står lenkene «Sammenlign med forrige sesong» (mal 2, FR-23) og «Se aldersgruppene» (mal 3, FR-33). «Se aldersgruppene» åpner mal 3 for viruset i sesongen som pågår. *Endret 8. desember 2026: Irenes beslutning.*
- Mangler tallene, for eksempel fordi FHI ikke svarer, sier kortet det i stedet for å vise feil tall eller en feilside (FR-8).
- Et klikk på et kort åpner en egen resultatside for viruset, med sesongen som pågår og alle aldre valgt. Der kan sesong og aldersgruppe endres som før, og en tydelig lenke går tilbake til forsiden.
- Gamle adresser med valg sendes videre til resultatsiden, så ingen lenker blir ødelagt.
- Alt virker med tastatur og på mobil, med de samme fargene og skriftene som resten av appen (NFR-4, NFR-5, NFR-11).

#### FR-28: Les mer hos FHI

*Endret 1. desember 2026: Irenes beslutning.*

Hver virusside viser en boks «Les mer hos FHI» med faste lenker til FHI.

- Alle tre virussidene har de samme tre lenkene: «Statusrapporter om luftveisinfeksjoner» (https://www.fhi.no/publ/statusrapporter/luftveisinfeksjoner/) med teksten «FHI oppdaterer tallene hver torsdag rundt kl. 13.», «Sesongrapport 2025–2026» (https://www.fhi.no/publ/2026/luftveisinfeksjoner-i-norge-sesongen-2025-2026/) og «Luftveisinfeksjoner (temaside)» (https://www.fhi.no/sm/luftveisinfeksjoner/).
- I tillegg har hver side én lenke til Smittevernhåndboka, og den gjelder alltid viruset på siden: «Om influensa (Smittevernhåndboka, for helsepersonell)» (https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/influensa/), «Om RS-virusinfeksjon (Smittevernhåndboka, for helsepersonell)» (https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/rs-virusinfeksjon/) eller «Om covid-19 (Smittevernhåndboka, for helsepersonell)» (https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/covid-19/).
- Lenkene viser tydelig at de går til FHI, med de samme fargene som resten av appen og kontrast etter NFR-4.
- Appen henter ikke innhold fra disse sidene og tolker dem ikke. Boksen gir ingen nye nettkall.
- Utsiktene for sesongen 2025–26 er ikke med, fordi de gjelder forrige sesong.

#### FR-31: Åpne siden på telefonen

*Lagt til 7. desember 2026: Irenes beslutning.*

Resultatsiden har en lenke til seg selv, slik at brukeren kan åpne samme utvalg på telefonen.

- Under «Åpne siden på telefonen» står adressen til siden med valgt utvalg, som vanlig lenke.
- Knappen «Del lenken» åpner telefonens delemeny der nettleseren har det, og kopierer ellers lenken, også på http-adresser på det lokale nettverket. Knappen vises bare når nettleseren kan dele eller kopiere. Uten JavaScript står bare adressen.
- Er siden åpnet på localhost, 127.x.x.x, ::1 eller 0.0.0.0, sier siden at lenken bare virker på maskinen appen kjører på. README forklarer hvordan appen startes slik at telefonen kan nå den.
- Ingen QR-kode og ingen nye avhengigheter (Irenes valg 7.12.2026, alternativ 3).

## 7. Ikke-funksjonelle krav

#### NFR-1: Virker uten KI-nøkkel

Alt unntatt KI-forklaringen virker uten KI-nøkkel: valg av mal, henting, graf, tabell, begrepsforklaringer, varsel og kildehenvisning.

- Testes ved å starte appen uten `.env` og kjøre gjennom UJ-4.

#### NFR-2: Svartid

Med mellomlagrede data vises graf, tabell og varsel på under 5 sekunder fra brukeren trykker «Vis tallene».

- KI-forklaringen kan komme etter, uten at resten av siden venter på den.
- Første henting fra FHI er ikke omfattet, fordi den avhenger av FHIs API.

#### NFR-3: Norsk og enkelt språk

Hele grensesnittet er på norsk bokmål med enkle ord.

- Ingen engelske FHI-koder (for eksempel «Non-Sentinel», «pos_rate») vises for brukeren.
- Feilmeldinger, varsler og tomme tilstander sier hva som skjedde og hva brukeren kan gjøre.
- Om språket er enkelt nok, prøves i brukertestingen (SM-5): ord testbrukerne ikke forstår, skrives om.

#### NFR-4: Kontrast

Tekst og viktige grafelementer har god kontrast mot bakgrunnen.

- Vanlig tekst har kontrastforhold på minst 4,5:1, og linjer og symboler i grafen minst 3:1 (WCAG 2.1 AA).

#### NFR-5: Tastatur

Alle funksjoner kan brukes med tastatur alene.

- Alle valg, knapper og begrepsforklaringer kan nås med Tab og brukes med Enter eller mellomrom, og har synlig fokusmarkering.

#### NFR-6: Alternativtekst på grafer

Hver graf har en alternativtekst som beskriver utvalget og hovedtrekket, og tabellen gir de samme tallene i tekstform.

#### NFR-7: Ikke bare farge

Ingen informasjon formidles bare med farge.

- Usikre uker, varsel og linjene i mal 2 skilles også med form, linjetype, ikon eller tekst.
- Testes ved å se på siden i gråtoner: all informasjon skal fortsatt kunne leses.

#### NFR-8: Bare åpne, aggregerte data

Appen bruker bare åpne, aggregerte tall fra FHIs åpne statistikk-API. Den henter, lagrer og viser ingen opplysninger om enkeltpersoner, og har ingen innlogging.

#### NFR-9: Nøkler holdes utenfor repoet

KI-nøkkelen ligger i en `.env`-fil som står i `.gitignore` og aldri committes. Repoet har en `.env.example` som viser hva som må fylles inn.

#### NFR-10: Tester uten nett og nøkkel

Alle automatiske tester kjører uten nett og uten KI-nøkkel. De bruker lagrede svar fra FHI-API-et og språkmodellen i `tests/fixtures/`.

#### NFR-11: Mobil og PC

Hentet fra `docs/sjekkliste.md` og bekreftet av gruppen 20. november 2026. Hovedskjermen kan brukes på mobil (fra 360 piksler bredde) og PC uten vannrett rulling.

- Det gjelder også med 200 % tekststørrelse. Kortene på forsiden er aldri bredere enn skjermen, og lange ord deles med bindestrek etter norske regler (`lang="nb"`), ikke midt i ordet. Tabellen kan rulle sidelengs inni sin egen boks (FR-11). *Endret 3. desember 2026: Irenes beslutning etter brukertesten.*

## 8. Ikke-mål

- Appen tolker ikke tallene selv utover KI-forklaringen, og gir ingen råd om smittevern.
- Appen spår ikke hvordan smitten vil utvikle seg.
- Appen erstatter ikke FHIs egne rapporter og er ikke en offisiell kilde.
- KI-en bestemmer ikke hvilke data som hentes, og om varselet vises.

## 9. Omfang

**Med i v1**
- Mal 1 for influensa (tabell 724), RSV (729) og SARS-CoV-2 (731), bygget i den rekkefølgen.
- Overvåkingstype: vanlig klinisk praksis.
- Graf, tabell, usikre uker, begrepsforklaringer, kildehenvisning, varsel (R1–R6) og KI-forklaring. Alle tre malene har KI-forklaring. *Endret 7. desember 2026: Irenes beslutning.*
- Mal 2, sammenligning av sesonger (FR-23, FR-24), med alt mal 1 har, også KI-forklaring. *Endret 7. desember 2026: Irenes beslutning.*
- Mal 3, aldersfordeling (FR-33, FR-34), med det mal 1 har, også KI-forklaring. *Endret 7. desember 2026: Irenes beslutning.* *Endret 8. desember 2026: Irenes beslutning.*
- Mellomlagring og feilmelding når FHI-API-et ikke svarer.
- Knappen «Hent nyeste tall nå» (FR-25, lagt til 20. november 2026).
- Teksten «Hvorfor ikke bare spørre en chatbot?» (FR-26, lagt til 24. november 2026, på forsiden fra 25. november 2026).
- Forside med viruskort og egen resultatside (FR-27, lagt til 25. november 2026).
- Boksen «Les mer hos FHI» med faste lenker (FR-28, endret 1. desember 2026: Irenes beslutning).
- Brukeropplevelse på telefon for mal 1: faner (FR-1), R6 (FR-29), nøkkeltall (FR-30), lenke for å åpne siden på telefonen (FR-31), «Du ser nå» og teksten ved knappen (FR-32), kort tabell og større graf på smal skjerm (FR-9, FR-11). *Lagt til 7. desember 2026: Irenes beslutning.*

**Strekkmål**
- Ingen. Mal 2 er flyttet til v1. *Endret 7. desember 2026: Irenes beslutning.*

**Ikke med nå**
- Fyrtårnsystemet som eget valg. Mulig utvidelse: gir prøver som er tatt bare for overvåking, men færre prøver og flere usikre uker.
- Mal 4 (fylker, tabell 733). Mal 3 er flyttet til v1. *Endret 7. desember 2026: Irenes beslutning.*
- Fritekstspørsmål (se briefens Vision).
- Data fra før uke 40 i 2024 (finnes bare på bestilling fra FHI).
- Andre registre enn MSIS, andre MSIS-tabeller og mage-tarm-virus.
- Data om enkeltpersoner.
- Andre språk enn norsk, abonnement på nye data og integrasjon med FHIs interne systemer.

## 10. Suksesskriterier

**Hovedkriterier**

- **SM-1: Korrekte tall.** Et fast testsett med 10 malspørsmål fordelt på influensa, RSV og SARS-CoV-2, med fasit hentet manuelt fra FHI. Mål: 10 av 10 gir samme tall som fasiten. Automatiske tester mot lagrede API-svar. For utvalg i sesongen som pågår, er kravet at fasiten og API-svaret er fra samme FHI-oppdatering (samme «sist oppdatert»), ikke at de er hentet samme dag. Testen sjekker at API-svaret er hentet før neste oppdatering torsdag kl. 13. *Endret 1. desember 2026: Irenes beslutning.* Validerer FR-2, FR-3, FR-4, FR-6.
- **SM-2: Kildehenvisning.** Mål: 100 % av svarene i testsettet har korrekt kildehenvisning. Automatiske tester. Validerer FR-12.
- **SM-3: Riktig varsel.** Testsettet har utvalg som kan velges i appen, både der varselet skal vises og der det ikke skal vises. Eksempler på utvalg som kan gi varsel er smale aldersgrupper tidlig i sesongen som pågår (R1, for eksempel RSV 80+ år i 2026/2027) og sesongen 2024/2025, som alltid gir varsel etter R5 i mal 1 (ikke i mal 3, se FR-34). *Endret 8. desember 2026: Irenes beslutning.* De konkrete tilfellene bekreftes når testsettet lages fra ekte tall. R2 og R3 slår ikke inn i ekte data per 20.11.2026 (se kapittel 6.5), så de testes bare med konstruerte data. Grensetilfellene for hver regel (19/20 positive, 20 %/25 % uker med færre enn 30 tester, 20 %/30 % manglende uker, 2/3 uker, og for R6 en toppuke med 29/30 tester, lagt til 7. desember 2026) testes med konstruerte testdata i `tests/fixtures/`. Mål: riktig varsel med riktig begrunnelse i alle tilfeller. Automatiske tester. Validerer FR-14–FR-19 og FR-29.
- **SM-4: Forklaringens kvalitet.** KI-forklaringene i testsettet vurderes mot sjekklisten i FR-21. Mål: alle består. Manuell gjennomgang av lagrede forklaringer. Validerer FR-20, FR-21. *Endret 1. desember 2026: Irenes beslutning.* De lagrede forklaringene for testsettet er laget med Claude Code via abonnementet, med modellen Claude Opus 5.5 (`claude-opus-5-5`), i stedet for Haiku (`claude-haiku-5-5`) via API-et, fordi Irene ikke vil betale utover abonnementet. Promptene er bygget med appens egen kode og `prompts/forklaring.md`, og prompt og svar står i `docs/ki-forklaringer.md`. Appen selv bruker fortsatt Haiku via API-et når det finnes en nøkkel. For mal 2 lages 2–3 lagrede forklaringer på samme måte som i story 7.4: prompten lages av appens kode med lagrede API-svar, og svaret skrives av Claude Code via abonnementet, uten API-nøkkel. De vurderes mot FR-21 og de fire reglene for mal 2 i FR-23. *Endret 7. desember 2026: Irenes beslutning.* For mal 3 lages 2–3 lagrede forklaringer på samme måte, og de vurderes mot FR-21 og de tre reglene for mal 3 i FR-33. *Endret 8. desember 2026: Irenes beslutning.* *Endret 12. desember 2026: Irenes beslutning etter SM-4.* Etter vurderingen i SM-4 fikk promptene de fem reglene i FR-21 og FR-23. Den nye runden fra 10. desember ble skrevet av Claude Opus 5.5 i samme samtale som vurderingen og er merket «laget i samtale, ikke gyldig». Alle 15 forklaringene (10 for mal 1, 3 for mal 2 og 2 for mal 3) er laget på nytt med Claude Haiku 5.5 (`model: haiku`) som egen agent i Claude Code, med bare prompten og uten samtale, vurdering eller merknader. Svarene er lagret uten retting. Agenten er ikke et API-kall og har sin egen systemprompt. Opus- og Haiku-svarene står side om side i `docs/sm4-ny-runde.md`, og det er Haiku-svarene som vurderes.

**Brukertesting**

Fem personer uten medisinsk bakgrunn, for eksempel medstudenter, prøver appen én og én. Hver får én oppgave med mal 1 der varselet ikke vises, og én der det vises.

- **SM-5: Forståelighet.** Testbrukeren forklarer med egne ord hva grafen viser, og om tallene er sikre. Før testen skrives en fasit for hver oppgave (hovedtrekket i grafen og om varselet vises, og hvorfor). Jeg vurderer svarene mot fasiten. Hvis det er mulig, vurderer en medstudent de samme svarene uavhengig av meg. Mål: minst 4 av 5 svarer riktig på begge. Validerer FR-9, FR-13, FR-19, FR-20.
- **SM-6: Tid.** Tid fra valgt mal til forklart situasjonsbilde. Mål: under 1 minutt for minst 4 av 5. Validerer FR-1–FR-4, NFR-2.

**Motvekter (skal ikke optimaliseres)**

- **SM-C1: Antall varsler.** Færre varsler er ikke et mål i seg selv. Reglene skal ikke svekkes for at appen skal virke sikrere. Motvekt til SM-5 og SM-6.
- **SM-C2: Lengde og flyt i KI-forklaringen.** En lengre eller mer selvsikker tekst er ikke bedre. Motvekt til SM-4.

## 11. Avvik fra planen

PRD-en skulle vært ferdig 8. november 2026. Den ble skrevet 20. november, fordi økten med `bmad-prd` 6. november stoppet etter at bare et tomt skjelett var laget (commit `353556c`). I mellomtiden ble product brief endret med ny retning: beredskap og helseregister, og en hovedbruker uten medisinsk bakgrunn. PRD-en bygger derfor på den nye briefen, og noen tidligere notater gjelder ikke lenger, blant annet at tabell 733 var strekkmål.

FR-25 («Hente nyeste tall nå») ble lagt til 20. november 2026, etter at PRD-en var ferdig, og før arkitekturen ble skrevet.

FR-26 («Hvorfor ikke bare spørre en chatbot?») ble lagt til 24. november 2026 etter Irenes beslutning, under arbeidet med story 3.7.

FR-27 («Forside med viruskort») ble lagt til 25. november 2026 etter Irenes beslutning, etter tilbakemelding fra en testperson. Skissen i kapittel 6.0 viser resultatsiden. Forsiden er beskrevet i FR-27.

Mal 2 ble flyttet fra strekkmål til v1, og mal 3 ble lagt til i v1, 7. desember 2026 etter Irenes beslutning. Alle tre malene har KI-forklaring. Mal 3 er aldersfordeling, og resten av innholdet bestemmes senere.

Innholdet i mal 3 ble bestemt 8. desember 2026 etter Irenes beslutning (FR-33, FR-34): samlet andel per aldersgruppe for de 4 siste ukene med tall, stående søyler med andelen over hver søyle, R1–R6 per gruppe der de kan regnes ut, og lenken «Se aldersgruppene» på forsiden. Mal 3 henter tallene som seks utvalg, ett per aldersgruppe, slik mal 2 henter to sesonger som to utvalg, så arkitekturen er uendret.

Mal 2 bygges etter story 5.3 og bruker fanene, nøkkeltallene, toppuka og R6 derfra (Irenes beslutning 7. desember 2026). KI-forklaringen for mal 2 har fire egne regler og en egen promptfil, slik at prompten for mal 1 er uendret. *Endret 12. desember 2026: Irenes beslutning etter SM-4.* Etter vurderingen i SM-4 fikk alle tre promptene, også mal 1, de fem reglene i FR-21 og FR-23, og de lagrede forklaringene ble laget på nytt med Haiku.

FR-29–FR-32 ble lagt til 7. desember 2026 etter Irenes beslutning, i story 5.3 (brukeropplevelse på telefon). Telefonen ble prioritert foran mal 2. FR-32 bygger på funn 1 fra brukertesten (løsning B og C i `docs/brukertest-forslag.md`).

## 12. Åpne spørsmål

1. Hvilken språkmodell, hvilket rammeverk og hvilken hosting som brukes, og hvordan mellomlagringen lagres. Avgjøres i arkitekturen.
2. Nøyaktige tekster for de sju begrepsforklaringene. Skrives før FR-13 bygges, og prøves ut i brukertestingen.
3. Hvilke 10 spørsmål testsettet består av, og fasiten. Hentes manuelt fra FHI før testene skrives.

## 13. Antakelser

Ingen antakelser står åpne per 20. november 2026. Personen «Sara» (§2.3), fornyingen av mellomlagrede tall (FR-7) og kravet om mobil og PC (NFR-11) er bekreftet.
