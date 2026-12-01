# Manus for brukertestingen (story 5.1)

**Utkast.** Irene retter manuset før testen. Se issue #28.

*Oppdatert 2. desember 2026 etter appen slik den er nå:* forside med tre viruskort (influensa, RSV og SARS-CoV-2), en egen side per virus med boksen «Les mer hos FHI», og forklaringen av «tester» som personer som ble testet den uka. Alle oppgavene starter fra forsiden.

Manuset måler det PRD-en sier om brukertestingen (kapittel 12):

- **SM-5, forståelighet:** testpersonen forklarer med egne ord hva grafen viser og om tallene er sikre. Mål: minst 4 av 5 svarer riktig på begge oppgavene med mal 1 (oppgave 1 og 2).
- **SM-6, tid:** tid fra valgt mal til forklart situasjonsbilde. Mål: under 1 minutt for minst 4 av 5.
- **NFR-3, enkelt språk:** ord testpersonen ikke forstår, noteres og skrives om.

Fem personer uten medisinsk bakgrunn prøver appen én og én. Hver får én oppgave med mal 1 der varselet ikke vises (oppgave 1), og én der det vises (oppgave 2).

## Før testen

- [ ] Skriv fasit for hver oppgave i tabellen under, med tallene slik de er den dagen. Fasiten skal være skrevet før første testperson.
- [ ] Sjekk at appen virker og at forsiden viser tre kort.
- [ ] Ha klar stoppeklokke og ett notatark per testperson. Fem ferdige ark står i [brukertest-notatark.md](brukertest-notatark.md).
- [ ] Spør hvis det er mulig en medstudent om å vurdere svarene mot fasiten uavhengig av meg (SM-5).
- [ ] Hvis testpersonen spør om KI-forklaringen («krever KI-nøkkel»), noter spørsmålet.
- [ ] Testpersoner kan bruke egen telefon på samme Wi-Fi (appen startet med `--host 0.0.0.0`).
- [ ] Start hver testperson på forsiden.

| Oppgave | Fasit (skrives før testen) | Status |
|---|---|---|
| 1. Influensa 2025/2026, alle aldre | Hovedtrekk: andelen positive stiger gjennom høsten til toppen på 28,8 % i uke 51, og faller så utover våren til rundt 1 % i mai (0,9 % i uke 18, 1,0 % i uke 19 og 0,8 % i uke 20). Varsel: nei. | Forslag – Irene bekrefter før testen |
| 2. Influensa 2024/2025, alle aldre | Hovedtrekk: toppen er 34,6 % i uke 8 i 2025, altså senere og høyere enn i 2025/2026. Varsel: ja, fordi perioden går over 1. mars 2025 (R5), så tallene før og etter kan ikke sammenlignes direkte. | Forslag – Irene bekrefter før testen |
| 3. RSV, 0–4 år, sesongen som pågår | Fylles inn fra appen samme dag: andel i siste uke med tall … % (uke …). Varsel: … | Forslag – Irene bekrefter før testen |
| 4. «Andel positive» | Hvor mange prosent av de testede som hadde en positiv prøve. | Forslag – Irene bekrefter før testen |
| 5. Kilde og tidspunkt | Kilde: FHIs kildetekst slik appen viser den under grafen og tabellen, for influensa: «Kilde: MSIS-labdatabase og Referanselaboratoriet for influensa, Folkehelseinstituttet (FHI). Tabell 724 «RESPIaggr Influensa antall og andel».» (RSV: tabell 729, SARS-CoV-2: tabell 731.) Tidspunkt: Fylles inn fra appen samme dag. | Forslag – Irene bekrefter før testen |

## Introduksjon (les høyt)

> Takk for at du vil være med. Jeg lager en app som viser tall fra Folkehelseinstituttet om influensa, RSV og koronavirus. Nå vil jeg se om appen er lett å forstå.
>
> Det er appen som testes, ikke deg. Det fins ingen gale svar. Hvis noe er vanskelig, er det appen som må bli bedre.
>
> Jeg gir deg fem små oppgaver. Si gjerne høyt hva du tenker mens du leter. Jeg hjelper deg ikke underveis, for jeg vil se hvordan appen fungerer uten meg. Hvis du står fast, kan du si «jeg gir opp», og så går vi videre.
>
> Jeg tar tiden på noen av oppgavene og skriver ned hva du gjør. Jeg skriver ikke ned navnet ditt. Det tar omtrent 15 minutter, og du kan stoppe når du vil.
>
> Har du noen spørsmål før vi begynner?

## Oppgaver

Testpersonen starter på forsiden. Les oppgaven høyt og gi testpersonen den på en lapp. Start klokka når testpersonen har trykket på kortet, altså når malen er valgt (SM-6). Stopp klokka når testpersonen er ferdig med å forklare.

### Oppgave 1: Influensa uten varsel (SM-5, SM-6)

> Du skriver en oppgave om influensa. Start på forsiden, og finn tallene for influensa i sesongen 2025/2026 for alle aldre. Fortell meg med egne ord hva grafen viser, og om du mener tallene er sikre.

### Oppgave 2: Influensa med varsel (SM-5, SM-6)

> Bytt til sesongen 2024/2025 på samme side. Fortell meg hva grafen viser, og om tallene er sikre. Hvis appen viser et varsel, hvorfor vises det?

### Oppgave 3: RSV hos de minste barna

> Gå tilbake til forsiden. Finn andelen positive tester for RSV hos de minste barna i den siste uka det finnes tall for. Hvilken uke er det?

### Oppgave 4: Hva betyr «andel positive»?

> Forklar med egne ord hva «andel positive» betyr. Du kan bruke appen for å finne ut av det.

### Oppgave 5: Hvor kommer tallene fra?

> Hvor kommer tallene fra, og når ble de hentet?

## Hva jeg noterer for hver oppgave

| | Hva |
|---|---|
| Tid | Sekunder fra valgt mal til ferdig forklaring. Mål: under 60 (SM-6). |
| Lyktes | Ja, delvis eller nei, vurdert mot fasiten. For oppgave 1 og 2: riktig hovedtrekk **og** riktig om tallene er sikre (SM-5). |
| Hva testpersonen sa | Stikkord, helst med testpersonens egne ord. |
| Ord | Ord testpersonen ikke forsto eller spurte om (NFR-3). |
| Hvor testpersonen stoppet opp | For eksempel at hen lette etter sesongvalget, eller ikke så varselet. |

## Spørsmål til slutt

1. Hva var vanskeligst å forstå eller å finne i appen?
2. Var det noen ord eller forklaringer du ikke skjønte?
3. Savnet du noe i appen, eller er det noe du ville ha gjort annerledes?

> Takk for hjelpen!

## Notatark

Fem ferdige notatark, ett per testperson, står i [brukertest-notatark.md](brukertest-notatark.md).

## Resultat etter fem personer

| Mål | Resultat |
|---|---|
| SM-5: riktig på både oppgave 1 og 2 | ___ av 5 (mål: minst 4) |
| SM-6: under 1 minutt på oppgave 1 og 2 | ___ av 5 (mål: minst 4) |
| SM-5: vurdert uavhengig av medstudent | ja / nei, ___ av 5 |
| NFR-3: ord som skal skrives om | … |
