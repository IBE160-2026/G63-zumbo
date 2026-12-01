---
title: 'Story 3.9: Les mer hos FHI'
type: 'feature'
created: '2026-12-01'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Virussidene sier ikke hvor brukeren kan lese mer hos FHI. Irene bestemte 1. desember 2026 (FR-28) at hver virusside skal ha en boks «Les mer hos FHI» med faste lenker.

**Approach:** Hvert `Virus` i domenemodellen får sin lenke til Smittevernhåndboka, på samme sted som tabellnummeret. De tre felles lenkene står som en fast liste i domenemodellen. `resultat.html` viser boksen for viruset på siden, uten tekstsammenligning i malen. Appen henter ikke innhold fra lenkene og tolker dem ikke. Ingen nye nettkall.

Lenkene (ordrett fra Irene, ingen andre):

- Felles: «Statusrapporter om luftveisinfeksjoner» https://www.fhi.no/publ/statusrapporter/luftveisinfeksjoner/ med teksten «FHI oppdaterer tallene hver torsdag rundt kl. 13.»; «Sesongrapport 2025–2026» https://www.fhi.no/publ/2026/luftveisinfeksjoner-i-norge-sesongen-2025-2026/; «Luftveisinfeksjoner (temaside)» https://www.fhi.no/sm/luftveisinfeksjoner/
- Influensa: «Om influensa (Smittevernhåndboka, for helsepersonell)» https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/influensa/
- RSV: «Om RS-virusinfeksjon (Smittevernhåndboka, for helsepersonell)» https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/rs-virusinfeksjon/
- SARS-CoV-2: «Om covid-19 (Smittevernhåndboka, for helsepersonell)» https://www.fhi.no/sm/smittevernhandboka/sykdommer-a-a/covid-19/

Ikke med: utsiktene for 2025–26 (gjelder forrige sesong). Lenkene viser tydelig at de går til FHI, med eksisterende farger og sjekket kontrast. Tester uten nett: felles lenker på hver virusside; hver side har sin egen Smittevernhåndbok-lenke og ikke de to andre (alle tre virus); hvert virus har nøyaktig én Smittevernhåndbok-lenke. FR-28 i PRD-en, merket «Endret 1. desember 2026: Irenes beslutning», og story 3.9 i epics.md og sprint-status. Én PR, med plasseringen beskrevet og skjermbilde hvis mulig. Ikke merge.

</frozen-after-approval>

## Implementation Notes

- `domene.py`: ny dataklasse `Lenke`, feltet `Virus.smittevernhåndbok` og `FELLES_FHI_LENKER`. `web.py` sender `fhi_lenker` til `resultat.html`, som viser boksen mellom kildehenvisningen og «Hva betyr ordene?» når viruset er kjent. Stil i `style.css` med bare `--bakgrunn` og `--hovedfarge`.
- Overraskelse: AD-3-vakten `test_bare_fhi_py_kaller_fhi` slo ut på alle «fhi.no» i Python-koden. Den sjekker nå API-adressen `statistikk-data`, og en ny test krever at andre fhi.no-adresser bare står i `domene.py`, som bare importerer standardbiblioteket.
- Nye tester i `tests/test_web_fhi_lenker.py`. 919 tester består, ruff er grønn.

## Review Triage Log

- Rester av verktøymarkering nederst i spec-fila — low, rettet.
- Spec `in-progress` mot sprint-status `review` — false: spec-en settes til `done` ved avslutning, og story-en står i `review` til PR-en er gjennomgått.
- «Sesongrapport 2025–2026» er hardkodet og vises også for andre sesonger — false som feil: Irene valgte lenken ordrett. Tas opp med Irene i PR-en, ikke endret.
- To torsdagstekster på samme side — low: begge er Irenes faste tekster. Tas opp med Irene, ikke endret.
- Testen for nøyaktig én håndboklenke kan ikke feile — low, rettet: testen sjekker nå også at de tre adressene er ulike.
- `.lenkedomene` og `.lenkemerknad` lå utenfor `.fhi-lenker` — low, rettet: selektorene ligger nå under boksen og dekkes av fargetesten.
- «(fhi.no)» står utenfor lenken for skjermlesere — low, avvist: lenketekstene er Irenes ordrett, og lenkene står i seksjonen «Les mer hos FHI», som skjermleseren leser opp.
- AD-3-vakten søkte bare etter teksten «httpx» — medium, rettet: importene i `domene.py` sjekkes nå med AST mot standardbiblioteket.
- Plasseringen av boksen er ikke testet — false: plasseringen er et valg, og den er beskrevet i PR-en.
- «Endret» i stedet for «Lagt til» for FR-28 — false: Irene ba om merkingen «Endret 1. desember 2026: Irenes beslutning».
