// All egen JavaScript for siden (AD-8).
//
// 1. Åpner en begrepsforklaring når en lenke peker på den, for eksempel
//    «Hva betyr dette?» i varselet (FR-19). Uten JavaScript fører lenken
//    fortsatt til forklaringen, som da åpnes med mus, Enter eller mellomrom.
// 2. Tegner grafen fra JSON-blokken `#grafdata`, som lages fra samme Dataserie
//    som tabellen. Tekstene står i malen (data-attributter og ferdig formaterte
//    andeler), og fargene kommer fra CSS-variablene i style.css. Uten
//    JavaScript eller Chart.js vises alternativteksten i stedet, og tallene står
//    i tabellen.
// 3. Henter KI-forklaringen fra `GET /forklaring` etter at siden er vist, og
//    setter fragmentet inn i forklaringsområdet (FR-20, AD-9). Området har
//    `aria-live="polite"`, så skjermlesere leser forklaringen når den kommer.
//    Ved nettverksfeil eller annen status enn 200 settes teksten fra
//    `data-feiltekst` inn (FR-22). Tekstene står i malene, ikke her.
// 4. Deaktiverer «Hent nyeste tall nå» når skjemaet sendes, så et nytt trykk
//    ikke starter en ny henting (FR-25, AD-9). Knappen viser da teksten fra
//    `data-ventetekst`. Går brukeren tilbake til siden, virker knappen igjen.
// 5. Viser hintet «Rull sidelengs …» over tabellen bare når tabellen er
//    bredere enn boksen den ruller i, for eksempel på mobil eller med stor
//    tekst. Uten JavaScript er hintet skjult (funn 4b, Irenes beslutning
//    3.12.2026).
// 6. Sier fra ved knappen når et valg i skjemaet er endret uten at det er
//    vist (FR-32, funn 1 løsning B, Irenes beslutning 7.12.2026).
// 7. Viser bare de siste ukene i tabellen på smal skjerm, med knappen «Vis
//    alle ukene». Peker brukeren på en skjult uke i grafen, vises alle ukene,
//    så graf og tabell alltid stemmer (FR-11, Irenes beslutning 7.12.2026).
//    Uten JavaScript vises alle ukene.
// 8. «Del lenken» åpner telefonens delemeny, eller kopierer lenken der det
//    ikke finnes, også på http-adresser (FR-31). Uten JavaScript står
//    adressen som vanlig lenke.
// 9. Grafen markerer toppuka med egen farge, egen form og en etikett, og har
//    større tekst og færre ukeetiketter på smal skjerm (FR-9).
"use strict";

(function () {
  const skjema = document.querySelector("form.skjema");
  const melding = skjema && skjema.querySelector(".valg-endret");
  if (!melding) {
    return;
  }
  const lister = [...skjema.querySelectorAll("select")];
  // `defaultSelected` er valget siden ble lastet med, altså det som vises.
  const endret = () =>
    lister.some((liste) => {
      const valgt = liste.options[liste.selectedIndex];
      return valgt && !valgt.defaultSelected;
    });
  const oppdater = () => {
    melding.textContent = endret() ? melding.dataset.tekst : "";
  };
  lister.forEach((liste) => liste.addEventListener("change", oppdater));
  // Nettleseren kan huske valgene når brukeren går tilbake til siden.
  window.addEventListener("pageshow", oppdater);
})();

(function () {
  const boks = document.querySelector(".tabellboks");
  const panel = document.querySelector(".alle-uker");
  if (!boks || !panel) {
    return;
  }
  const knapp = panel.querySelector("button");
  const status = panel.querySelector(".alle-uker-status");
  const rader = [...boks.querySelectorAll("tbody tr[data-indeks]")];
  const ANTALL = 8;
  const smal = window.matchMedia("(max-width: 40em)");
  if (rader.length <= ANTALL) {
    return;
  }
  let alle = !smal.matches;
  // Mal 2 sier i `data-slutt` hvilken rad den korte tabellen slutter på (siste
  // uke med tall i denne sesongen). Ellers er det siste rad.
  const tabell = boks.querySelector("table");
  const slutt =
    tabell && tabell.dataset.slutt !== undefined
      ? Number(tabell.dataset.slutt)
      : rader.length - 1;
  const start = Math.max(0, slutt - ANTALL + 1);
  const vis = (visAlle) => {
    alle = visAlle;
    rader.forEach((rad, i) => {
      rad.hidden = !alle && (i < start || i > slutt);
    });
    panel.hidden = !smal.matches;
    knapp.setAttribute("aria-expanded", String(alle));
    knapp.textContent = alle ? knapp.dataset.skjul : knapp.dataset.vis;
    status.textContent = alle
      ? ""
      : status.dataset.tekst
          .replace("{antall}", slutt - start + 1)
          .replace("{alle}", rader.length);
  };
  knapp.addEventListener("click", () => vis(!alle));
  // Bredere skjerm (for eksempel telefonen snudd): alle ukene vises.
  smal.addEventListener("change", () => vis(!smal.matches));
  // Grafen ber om å få vise en uke som er skjult i tabellen.
  boks.addEventListener("vis-uke", () => {
    if (!alle) {
      vis(true);
    }
  });
  vis(alle);
})();

(function () {
  const knapp = document.querySelector(".del-knapp");
  const status = document.querySelector(".delestatus");
  if (!knapp || !status) {
    return;
  }
  // Kopierer med et skjult tekstfelt. Virker også på http-adresser på det
  // lokale nettverket, der `navigator.clipboard` og `navigator.share` ikke
  // finnes (README: «Åpne appen på telefonen»).
  const kopierGammelt = (lenke) => {
    const felt = document.createElement("textarea");
    felt.value = lenke;
    felt.setAttribute("readonly", "");
    felt.style.position = "fixed";
    felt.style.opacity = "0";
    document.body.appendChild(felt);
    felt.select();
    let ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (feil) {
      ok = false;
    }
    felt.remove();
    return ok ? Promise.resolve() : Promise.reject(new Error("kopiering"));
  };
  const kopier = (lenke) =>
    (navigator.clipboard
      ? navigator.clipboard.writeText(lenke)
      : Promise.reject(new Error("ingen clipboard"))
    )
      .catch(() => kopierGammelt(lenke))
      .then(() => {
        status.textContent = knapp.dataset.kopiert;
      })
      .catch(() => {
        status.textContent = knapp.dataset.feil;
      });
  knapp.hidden = false;
  knapp.addEventListener("click", () => {
    const lenke = knapp.dataset.lenke;
    status.textContent = "";
    if (!navigator.share) {
      kopier(lenke);
      return;
    }
    // Avbryter brukeren delingen, skjer ingenting. Andre feil gir kopiering.
    navigator
      .share({ title: knapp.dataset.tittel, url: lenke })
      .catch((feil) => {
        if (!feil || feil.name !== "AbortError") {
          kopier(lenke);
        }
      });
  });
})();

(function () {
  const hint = document.querySelector(".rullehint");
  const boks = document.querySelector(".tabellboks");
  if (!hint || !boks) {
    return;
  }
  const oppdater = () => {
    // 1 px slingringsmonn, fordi bredden rundes til hele piksler.
    hint.hidden = boks.scrollWidth - boks.clientWidth <= 1;
  };
  oppdater();
  if ("ResizeObserver" in window) {
    // Både boksen og tabellen, så hintet følger med når skjermen eller
    // tekststørrelsen endres.
    const observatør = new ResizeObserver(oppdater);
    observatør.observe(boks);
    const tabell = boks.querySelector("table");
    if (tabell) {
      observatør.observe(tabell);
    }
  } else {
    window.addEventListener("resize", oppdater);
  }
})();

(function () {
  const skjemaer = [...document.querySelectorAll("form.hent-nyeste")];
  skjemaer.forEach((skjema) => {
    const knapp = skjema.querySelector('button[type="submit"]');
    if (!knapp) {
      return;
    }
    const tekst = knapp.textContent;
    // En deaktivert knapp kan ikke sende skjemaet på nytt.
    skjema.addEventListener("submit", () => {
      knapp.disabled = true;
      if (knapp.dataset.ventetekst) {
        knapp.textContent = knapp.dataset.ventetekst;
      }
    });
    // Siden kan komme tilbake fra nettleserens hurtigbuffer med knappen
    // deaktivert, for eksempel med Tilbake-knappen.
    window.addEventListener("pageshow", () => {
      knapp.disabled = false;
      knapp.textContent = tekst;
    });
  });
})();

(function () {
  const omraade = document.getElementById("forklaring");
  if (!omraade || !omraade.dataset.adresse) {
    return;
  }
  const visFeil = () => {
    const avsnitt = document.createElement("p");
    avsnitt.textContent = omraade.dataset.feiltekst;
    omraade.replaceChildren(avsnitt);
  };
  fetch(omraade.dataset.adresse, { headers: { Accept: "text/html" } })
    .then((svar) => {
      if (svar.status !== 200) {
        throw new Error("status " + svar.status);
      }
      return svar.text();
    })
    .then((html) => {
      // Fragmentet kommer fra vår egen server, og teksten fra Claude er
      // escapet av Jinja2.
      omraade.innerHTML = html;
    })
    .catch(visFeil);
})();

(function () {
  // Åpner forklaringen med id-en `id` (#begrep-…) og flytter fokus dit.
  function åpneBegrep(id) {
    const forklaring = id.startsWith("begrep-") && document.getElementById(id);
    if (forklaring && forklaring.tagName === "DETAILS") {
      forklaring.open = true;
      forklaring.querySelector("summary").focus();
    }
  }
  // Klikk på lenken. Gjelder også når adressen alt peker dit og
  // forklaringen er lukket igjen, for da kommer ingen «hashchange».
  document.addEventListener("click", (hendelse) => {
    const lenke = hendelse.target.closest('a[href^="#begrep-"]');
    if (lenke) {
      åpneBegrep(lenke.getAttribute("href").slice(1));
    }
  });
  // Adressen peker på en forklaring når siden lastes eller endres.
  const fraAdressen = () => åpneBegrep(decodeURIComponent(location.hash.slice(1)));
  window.addEventListener("hashchange", fraAdressen);
  fraAdressen();
})();

// Skriftstørrelsen for en etikett i grafen: `størrelse`, eller mindre når
// teksten ellers er bredere enn `plass`, men aldri under 9 px. Setter
// `ctx.font` og gir størrelsen. Slik kuttes ikke etiketten i kanten av grafen
// med 200 % tekst (Irenes beslutning 8.12.2026).
function passendeSkrift(ctx, tekst, plass, størrelse, familie) {
  let s = størrelse;
  ctx.font = "600 " + s + "px " + familie;
  while (s > 9 && ctx.measureText(tekst).width > plass - 4) {
    s -= 1;
    ctx.font = "600 " + s + "px " + familie;
  }
  return s;
}

(function () {
  const data = document.getElementById("grafdata");
  const lerret = document.getElementById("graf");
  if (!data || !lerret || typeof Chart === "undefined") {
    return;
  }

  const graf = JSON.parse(data.textContent);
  const tekster = lerret.dataset;
  const stil = getComputedStyle(document.documentElement);
  const farge = (navn) => stil.getPropertyValue(navn).trim();
  const linje = farge("--graf-linje");
  const bakgrunn = farge("--graf-bakgrunn");
  const tekst = farge("--graf-tekst");
  const rutenett = farge("--graf-rutenett");
  const toppfarge = farge("--graf-topp");

  // Vis grafen og skjul reserveteksten først når Chart.js er lastet.
  lerret.parentElement.hidden = false;
  const reserve = document.querySelector(".grafreserve");
  if (reserve) {
    reserve.hidden = true;
  }

  // Punktene blir mindre jo smalere grafen er, så de ikke overlapper på
  // smale skjermer: radius er en tredel av plassen per uke, mellom 2 og 5
  // piksler (Irenes beslutning 24.11.2026).
  const radius = (ctx) => {
    const omraade = ctx.chart.chartArea;
    const bredde = omraade ? omraade.width : ctx.chart.width;
    const plass = bredde / Math.max(graf.uker.length, 1);
    return Math.min(5, Math.max(2, plass / 3));
  };

  // Radene i tabellen, i samme rekkefølge som ukene i grafen.
  const rader = [...document.querySelectorAll("tbody tr[data-indeks]")];
  const tabellboks = document.querySelector(".tabellboks");

  // Markerer raden for uke nummer `indeks` i tabellen, eller ingen rad.
  // Markeringen er fet skrift og strek (style.css), ikke bare farge. Er raden
  // skjult på smal skjerm, vises alle ukene først.
  function markerRad(indeks) {
    rader.forEach((rad) => {
      const valgt = Number(rad.dataset.indeks) === indeks;
      if (valgt && rad.hidden && tabellboks) {
        tabellboks.dispatchEvent(new CustomEvent("vis-uke"));
      }
      rad.classList.toggle("markert", valgt);
    });
  }

  // Smal graf, for eksempel på telefon: større tekst og færre ukeetiketter.
  // Teksten i grafen følger tekststørrelsen på siden, også med 200 % tekst,
  // men blir aldri så stor at aksene ikke får plass. Størrelsene settes når
  // grafen tegnes og hver gang den endrer bredde (`tilpass`).
  const SMAL = 640;
  const skrift = { size: 12 };
  let erSmal = false;
  const tilpass = (bredde) => {
    const smal = bredde < SMAL;
    erSmal = smal;
    const grunn =
      parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
    skrift.size = Math.round(Math.min(grunn * (smal ? 0.95 : 0.8), 24));
    return smal ? 6 : 12;
  };

  // Toppuka har egen form (trekant) og farge, og en etikett (FR-9).
  const erTopp = (ctx) => ctx.dataIndex === graf.topp;
  const toppetikett = {
    id: "toppetikett",
    afterDatasetsDraw: (diagrammet) => {
      if (graf.topp === null || !graf.topp_tekst) {
        return;
      }
      const punkt = diagrammet.getDatasetMeta(0).data[graf.topp];
      if (!punkt) {
        return;
      }
      const omraade = diagrammet.chartArea;
      const ctx = diagrammet.ctx;
      ctx.save();
      // Mindre skrift når etiketten ellers er bredere enn grafen, for
      // eksempel med 200 % tekst, så den ikke kuttes i kanten (Irenes
      // beslutning 8.12.2026).
      const størrelse = passendeSkrift(
        ctx,
        graf.topp_tekst,
        omraade.width,
        skrift.size,
        farge("--skrift-tekst")
      );
      const bredde = ctx.measureText(graf.topp_tekst).width;
      // Etiketten holdes inne i grafen, også når toppen er helt i kanten.
      const x = Math.min(
        Math.max(punkt.x, omraade.left + bredde / 2),
        omraade.right - bredde / 2
      );
      const over = punkt.y - størrelse - 12 >= omraade.top;
      const y = over ? punkt.y - 12 : punkt.y + størrelse + 12;
      ctx.textAlign = "center";
      ctx.textBaseline = over ? "bottom" : "top";
      // Hvit kant rundt teksten, så den kan leses over linjen.
      ctx.lineWidth = 4;
      ctx.strokeStyle = bakgrunn;
      ctx.strokeText(graf.topp_tekst, x, y);
      ctx.fillStyle = tekst;
      ctx.fillText(graf.topp_tekst, x, y);
      ctx.restore();
    },
  };

  // Grafen bruker samme skrift som teksten og tegnes når skriften er lastet.
  Chart.defaults.font.family = farge("--skrift-tekst");
  const tegn = () => {
    // Leses når grafen tegnes, etter at skrift og tekststørrelse er satt.
    const ukeetiketter = tilpass(lerret.parentElement.clientWidth);
    const diagram = new Chart(lerret, {
      type: "line",
      data: {
        labels: graf.uker,
        datasets: [
          {
            label: tekster.tekstY,
            data: graf.andel,
            borderColor: linje,
            borderWidth: 2,
            spanGaps: false,
            // Punktene klippes ikke i kanten, så trekanten for toppuka synes
            // også når toppuka er første eller siste uke (Irenes beslutning
            // 8.12.2026). Grafen har litt luft til høyre for den (`layout`).
            clip: false,
            pointStyle: (ctx) => (erTopp(ctx) ? "triangle" : "circle"),
            pointRadius: (ctx) => (erTopp(ctx) ? radius(ctx) + 1 : radius(ctx)),
            pointHoverRadius: (ctx) => radius(ctx) + (erTopp(ctx) ? 5 : 3),
            pointBorderWidth: (ctx) => (radius(ctx) < 3 ? 1.5 : 2),
            pointHoverBorderWidth: 3,
            pointBorderColor: (ctx) => (erTopp(ctx) ? toppfarge : linje),
            // Usikre uker: åpen form (hvit fyll), ikke bare en annen farge (NFR-7).
            pointBackgroundColor: (ctx) =>
              graf.usikker[ctx.dataIndex]
                ? bakgrunn
                : erTopp(ctx)
                  ? toppfarge
                  : linje,
          },
        ],
      },
      // Peker brukeren på en uke i grafen, markeres samme rad i tabellen.
      // Kjøres etter hver hendelse i grafen, også når musa forlater den, så
      // markeringen forsvinner igjen (`onHover` kalles ikke utenfor grafen).
      plugins: [
        toppetikett,
        {
          id: "markerRad",
          afterEvent: (diagrammet) => {
            const aktive = diagrammet.getActiveElements();
            markerRad(aktive.length ? aktive[0].index : null);
          },
        },
      ],
      options: {
        maintainAspectRatio: false,
        // Luft til høyre, så trekanten for siste uke ikke kuttes av lerretet.
        layout: { padding: { right: 8 } },
        // Ny bredde, for eksempel når telefonen snus: ny tekststørrelse og
        // nytt antall ukeetiketter. Grafen tegnes på nytt etterpå.
        // Chart.js kopierer innstillingene når grafen lages, så skriftene
        // settes på nytt her.
        onResize: (diagrammet, størrelse) => {
          const { scales, plugins } = diagrammet.options;
          scales.x.ticks.maxTicksLimit = tilpass(størrelse.width);
          const ny = () => ({ size: skrift.size });
          scales.x.ticks.font = ny();
          scales.x.title.font = ny();
          scales.y.ticks.font = ny();
          scales.y.title.font = ny();
          plugins.tooltip.titleFont = ny();
          plugins.tooltip.bodyFont = ny();
        },
        animation: false,
        color: tekst,
        // Uka nærmest musa langs den vannrette aksen, så små punkter er lette
        // å treffe.
        interaction: { mode: "index", intersect: false },
        plugins: {
          legend: { display: false },
          tooltip: {
            // Ingen fargerute: den sto bare ved første linje.
            displayColors: false,
            titleFont: skrift,
            bodyFont: skrift,
            callbacks: {
              // Samme tall som i tabellen, og om uka er usikker.
              label: (punkt) => {
                const i = punkt.dataIndex;
                const linjer = [
                  tekster.tekstTester + ": " + graf.tester_tekst[i],
                  tekster.tekstPositive + ": " + graf.positive_tekst[i],
                  tekster.tekstAndel + ": " + graf.andel_tekst[i],
                ];
                if (graf.usikker[i]) {
                  linjer.push("(" + tekster.tekstUsikker + ")");
                }
                if (i === graf.topp) {
                  linjer.push(graf.topp_tekst);
                }
                return linjer;
              },
            },
          },
        },
        scales: {
          x: {
            title: { display: true, text: tekster.tekstX, color: tekst, font: skrift },
            ticks: {
              color: tekst,
              font: skrift,
              // Færre ukeetiketter på smal skjerm, så de ikke står skrått.
              // Der står bare ukenummeret, fordi aksen heter «Uke».
              maxTicksLimit: ukeetiketter,
              callback: (verdi) =>
                erSmal ? graf.uker[verdi].replace("uke ", "") : graf.uker[verdi],
              maxRotation: 0,
            },
            grid: { color: rutenett },
          },
          y: {
            beginAtZero: true,
            // Luft over toppen, så etiketten for toppuka får plass over punktet.
            grace: "10%",
            title: { display: true, text: tekster.tekstY, color: tekst, font: skrift },
            ticks: {
              color: tekst,
              font: skrift,
              callback: (verdi) => verdi.toLocaleString("nb-NO") + " %",
            },
            grid: { color: rutenett },
          },
        },
      },
    });

    // Markerer punktet for uke nummer `indeks` i grafen, med større punkt og
    // verktøytips, eller fjerner markeringen. Uker uten andel har ikke noe punkt.
    function markerPunkt(indeks) {
      const punkt =
        indeks === null || graf.andel[indeks] === null
          ? null
          : diagram.getDatasetMeta(0).data[indeks];
      const aktive = punkt ? [{ datasetIndex: 0, index: indeks }] : [];
      diagram.setActiveElements(aktive);
      const sted = punkt ? { x: punkt.x, y: punkt.y } : { x: 0, y: 0 };
      diagram.tooltip.setActiveElements(aktive, sted);
      diagram.update();
    }

    // Peker brukeren på eller går med tastaturet til en rad i tabellen,
    // markeres punktet i grafen og raden selv. Radene kan nås med Tab bare
    // når grafen finnes.
    rader.forEach((rad) => {
      const indeks = Number(rad.dataset.indeks);
      rad.tabIndex = 0;
      const vis = () => {
        markerRad(indeks);
        markerPunkt(indeks);
      };
      const skjul = () => {
        markerRad(null);
        markerPunkt(null);
      };
      rad.addEventListener("mouseenter", vis);
      rad.addEventListener("focus", vis);
      rad.addEventListener("mouseleave", skjul);
      rad.addEventListener("blur", skjul);
    });
  };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(tegn);
})();

// 10. Grafen for mal 2: denne sesongen (hel linje) og forrige (stiplet), med
//     etikett ved enden av hver linje og toppuka i hver sesong markert med
//     trekant og etikett (FR-9, FR-23). Tabellen og grafen markerer samme uke,
//     og en skjult uke i den korte tabellen vises når grafen peker på den.
(function () {
  const data = document.getElementById("sammenligningsdata");
  const lerret = document.getElementById("graf2");
  if (!data || !lerret || typeof Chart === "undefined") {
    return;
  }
  const sammen = JSON.parse(data.textContent);
  const tekster = lerret.dataset;
  const stil = getComputedStyle(document.documentElement);
  const farge = (navn) => stil.getPropertyValue(navn).trim();
  const bakgrunn = farge("--graf-bakgrunn");
  const tekst = farge("--graf-tekst");
  const rutenett = farge("--graf-rutenett");
  const toppfarge = farge("--graf-topp");
  const linjefarger = [farge("--graf-linje"), farge("--graf-forrige")];

  lerret.parentElement.hidden = false;
  const reserve = lerret.closest("figure").querySelector(".grafreserve");
  if (reserve) {
    reserve.hidden = true;
  }

  const SMAL = 640;
  const skrift = { size: 12 };
  let erSmal = false;
  const tilpass = (bredde) => {
    erSmal = bredde < SMAL;
    const grunn =
      parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
    skrift.size = Math.round(Math.min(grunn * (erSmal ? 0.95 : 0.8), 24));
    return erSmal ? 6 : 12;
  };
  const radius = (ctx) => {
    const omraade = ctx.chart.chartArea;
    const bredde = omraade ? omraade.width : ctx.chart.width;
    return Math.min(5, Math.max(2, bredde / Math.max(sammen.uker.length, 1) / 3));
  };

  const rader = [...document.querySelectorAll("tbody tr[data-indeks]")];
  const tabellboks = document.querySelector(".tabellboks");
  function markerRad(indeks) {
    rader.forEach((rad) => {
      const valgt = Number(rad.dataset.indeks) === indeks;
      if (valgt && rad.hidden && tabellboks) {
        tabellboks.dispatchEvent(new CustomEvent("vis-uke"));
      }
      rad.classList.toggle("markert", valgt);
    });
  }

  // Etiketter: sesongen ved siste punkt på hver linje, og «Høyeste …» over
  // toppuka i hver sesong. Hvit kant rundt teksten, så den kan leses over linjene.
  const etiketter = {
    id: "etiketter2",
    afterDatasetsDraw: (diagrammet) => {
      const ctx = diagrammet.ctx;
      const omraade = diagrammet.chartArea;
      const familie = farge("--skrift-tekst");
      ctx.save();
      ctx.lineWidth = 4;
      ctx.strokeStyle = bakgrunn;
      ctx.fillStyle = tekst;
      // Etikettene som er tegnet, så en ny etikett ikke legges oppå en annen.
      const tegnet = [];
      const boks = (tekst_, x, y, over, størrelse) => {
        const bredde = ctx.measureText(tekst_).width;
        const xx = Math.min(
          Math.max(x, omraade.left + bredde / 2),
          omraade.right - bredde / 2
        );
        const topp = over ? y - størrelse : y;
        return { x: xx, y, over, størrelse, v: xx - bredde / 2, h: xx + bredde / 2, t: topp, b: topp + størrelse };
      };
      const kolliderer = (a) =>
        tegnet.some((b) => a.v < b.h && b.v < a.h && a.t < b.b && b.t < a.b);
      const inni = (a) => a.t >= omraade.top && a.b <= omraade.bottom;
      // Linjestykkene i begge linjene, så en etikett ikke legges oppå en linje
      // (Irenes beslutning 8.12.2026). Uker uten andel bryter linjen.
      const stykker = [];
      sammen.serier.forEach((serie, d) => {
        const punkter = diagrammet.getDatasetMeta(d).data;
        for (let i = 1; i < serie.andel.length; i++) {
          if (serie.andel[i - 1] !== null && serie.andel[i] !== null) {
            stykker.push([punkter[i - 1], punkter[i]]);
          }
        }
      });
      // Hvor mange punkter langs linjene som ligger i boksen, med 3 px luft
      // rundt den. 0 betyr at etiketten ikke ligger oppå noen linje.
      const linjetreff = (a) => {
        let treff = 0;
        for (const [p, q] of stykker) {
          const steg = Math.max(1, Math.ceil(Math.hypot(q.x - p.x, q.y - p.y) / 2));
          for (let k = 0; k <= steg; k++) {
            const x = p.x + ((q.x - p.x) * k) / steg;
            const y = p.y + ((q.y - p.y) * k) / steg;
            if (x > a.v - 3 && x < a.h + 3 && y > a.t - 3 && y < a.b + 3) {
              treff += 1;
            }
          }
        }
        return treff;
      };
      // Plassen for etiketten: inni grafen, ikke oppå en annen etikett, og med
      // få treff på linjene og kort avstand til punktet. Ett treff teller som
      // 40 px avstand, så en etikett heller står nær punktet sitt og berører
      // linjen litt enn å havne langt unna, der det er uklart hva den hører til. Plassene er over og under punktet, opptil seks
      // linjer unna, og også flyttet en halv etikett sidelengs, så etiketten
      // står nær punktet den hører til.
      const plasser = (tekst_, p) => {
        const størrelse = passendeSkrift(ctx, tekst_, omraade.width, skrift.size, familie);
        const bredde = ctx.measureText(tekst_).width;
        const steg = størrelse + 4;
        let best = null;
        for (let n = 0; n < 6; n++) {
          for (const over of [true, false]) {
            for (const flytt of [0, -0.5, 0.5]) {
              const y = over ? p.y - 12 - n * steg : p.y + 12 + n * steg;
              const b = boks(tekst_, p.x + flytt * bredde, y, over, størrelse);
              if (!inni(b) || kolliderer(b)) {
                continue;
              }
              const avstand = Math.hypot(b.x - p.x, (b.t + b.b) / 2 - p.y);
              const poeng = linjetreff(b) * 40 + avstand;
              if (best === null || poeng < best.poeng) {
                best = { b, poeng };
              }
            }
          }
        }
        return best ? best.b : boks(tekst_, p.x, p.y - 12, true, størrelse);
      };
      const skriv = (tekst_, b) => {
        ctx.font = "600 " + b.størrelse + "px " + familie;
        ctx.textAlign = "center";
        ctx.textBaseline = b.over ? "bottom" : "top";
        ctx.strokeText(tekst_, b.x, b.y);
        ctx.fillText(tekst_, b.x, b.y);
        tegnet.push(b);
      };
      // Toppetikettene først, så sesongen ved enden av hver linje.
      sammen.serier.forEach((serie, d) => {
        const p = serie.topp !== null && diagrammet.getDatasetMeta(d).data[serie.topp];
        if (p && serie.topp_tekst) {
          skriv(serie.topp_tekst, plasser(serie.topp_tekst, p));
        }
      });
      sammen.serier.forEach((serie, d) => {
        const siste = serie.andel.reduce((s, v, i) => (v === null ? s : i), -1);
        const p = siste >= 0 && diagrammet.getDatasetMeta(d).data[siste];
        if (p) {
          skriv(serie.navn, plasser(serie.navn, p));
        }
      });
      ctx.restore();
    },
  };

  Chart.defaults.font.family = farge("--skrift-tekst");
  const tegn = () => {
    const ukeetiketter = tilpass(lerret.parentElement.clientWidth);
    const datasett = sammen.serier.map((serie, d) => {
      const erTopp = (ctx) => ctx.dataIndex === serie.topp;
      return {
        label: serie.navn,
        data: serie.andel,
        borderColor: linjefarger[d],
        borderWidth: 2,
        borderDash: serie.stiplet ? [6, 4] : [],
        spanGaps: false,
        // Som i mal 1: punktene klippes ikke i kanten av grafen.
        clip: false,
        pointStyle: (ctx) => (erTopp(ctx) ? "triangle" : "circle"),
        pointRadius: (ctx) => (erTopp(ctx) ? radius(ctx) + 1 : radius(ctx)),
        pointHoverRadius: (ctx) => radius(ctx) + 3,
        pointBorderWidth: 2,
        pointBorderColor: (ctx) => (erTopp(ctx) ? toppfarge : linjefarger[d]),
        // Usikre uker: åpen form (NFR-7).
        pointBackgroundColor: (ctx) =>
          serie.usikker[ctx.dataIndex]
            ? bakgrunn
            : erTopp(ctx)
              ? toppfarge
              : linjefarger[d],
      };
    });
    const diagram = new Chart(lerret, {
      type: "line",
      data: { labels: sammen.uker, datasets: datasett },
      plugins: [
        etiketter,
        {
          id: "markerRad2",
          afterEvent: (diagrammet) => {
            const aktive = diagrammet.getActiveElements();
            markerRad(aktive.length ? aktive[0].index : null);
          },
        },
      ],
      options: {
        maintainAspectRatio: false,
        // Luft til høyre, så trekanten for siste uke ikke kuttes av lerretet.
        layout: { padding: { right: 8 } },
        animation: false,
        color: tekst,
        onResize: (diagrammet, størrelse) => {
          const { scales, plugins } = diagrammet.options;
          scales.x.ticks.maxTicksLimit = tilpass(størrelse.width);
          const ny = () => ({ size: skrift.size });
          scales.x.ticks.font = ny();
          scales.x.title.font = ny();
          scales.y.ticks.font = ny();
          scales.y.title.font = ny();
          plugins.tooltip.titleFont = ny();
          plugins.tooltip.bodyFont = ny();
        },
        interaction: { mode: "index", intersect: false },
        plugins: {
          legend: { display: false },
          tooltip: {
            titleFont: { size: skrift.size },
            bodyFont: { size: skrift.size },
            callbacks: {
              // Samme tall som i tabellen, for hver sesong.
              label: (punkt) => {
                const serie = sammen.serier[punkt.datasetIndex];
                const i = punkt.dataIndex;
                let linje =
                  serie.navn +
                  ": " +
                  serie.andel_tekst[i] +
                  " (" +
                  tekster.tekstTester.toLowerCase() +
                  " " +
                  serie.tester_tekst[i] +
                  ")";
                if (serie.usikker[i]) {
                  linje += " – " + tekster.tekstUsikker;
                }
                return linje;
              },
            },
          },
        },
        scales: {
          x: {
            title: {
              display: true,
              text: tekster.tekstX,
              color: tekst,
              font: { size: skrift.size },
            },
            ticks: {
              color: tekst,
              font: { size: skrift.size },
              maxTicksLimit: ukeetiketter,
              maxRotation: 0,
              callback: (verdi) =>
                erSmal ? sammen.uker[verdi].replace("uke ", "") : sammen.uker[verdi],
            },
            grid: { color: rutenett },
          },
          y: {
            beginAtZero: true,
            // Luft over toppen, så «Høyeste …» får plass over trekanten uten å
            // ligge oppå linjene (Irenes beslutning 8.12.2026).
            grace: "25%",
            title: {
              display: true,
              text: tekster.tekstY,
              color: tekst,
              font: { size: skrift.size },
            },
            ticks: {
              color: tekst,
              font: { size: skrift.size },
              callback: (verdi) => verdi.toLocaleString("nb-NO") + " %",
            },
            grid: { color: rutenett },
          },
        },
      },
    });

    // Rad i tabellen → samme uke i grafen, for begge sesongene.
    function markerPunkt(indeks) {
      const aktive =
        indeks === null
          ? []
          : sammen.serier
              .map((serie, d) => ({ datasetIndex: d, index: indeks }))
              .filter((a) => sammen.serier[a.datasetIndex].andel[indeks] !== null);
      diagram.setActiveElements(aktive);
      const første = aktive.length
        ? diagram.getDatasetMeta(aktive[0].datasetIndex).data[indeks]
        : null;
      diagram.tooltip.setActiveElements(
        aktive,
        første ? { x: første.x, y: første.y } : { x: 0, y: 0 }
      );
      diagram.update();
    }
    rader.forEach((rad) => {
      const indeks = Number(rad.dataset.indeks);
      rad.tabIndex = 0;
      const vis = () => {
        markerRad(indeks);
        markerPunkt(indeks);
      };
      const skjul = () => {
        markerRad(null);
        markerPunkt(null);
      };
      rad.addEventListener("mouseenter", vis);
      rad.addEventListener("focus", vis);
      rad.addEventListener("mouseleave", skjul);
      rad.addEventListener("blur", skjul);
    });
  };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(tegn);
})();

// 11. Grafen for mal 3: stående søyler, én per aldersgruppe, med andelen over
//     hver søyle, også uten mus og på utskrift. Trykk eller mus på en søyle
//     viser tester og positive prøver, og med tastaturet gjør radene i
//     tabellen det samme. En usikker gruppe har åpen søyle (bare ramme) og
//     teksten «usikker» over andelen, ikke bare en annen farge (FR-33, FR-10,
//     Irenes beslutning 8.12.2026). Tallene og tekstene kommer fra
//     `#aldersdata` og data-attributtene, som tabellen.
(function () {
  const data = document.getElementById("aldersdata");
  const lerret = document.getElementById("graf3");
  if (!data || !lerret || typeof Chart === "undefined") {
    return;
  }

  const søyler = JSON.parse(data.textContent);
  const tekster = lerret.dataset;
  const stil = getComputedStyle(document.documentElement);
  const farge = (navn) => stil.getPropertyValue(navn).trim();
  const linje = farge("--graf-linje");
  const bakgrunn = farge("--graf-bakgrunn");
  const tekst = farge("--graf-tekst");
  const rutenett = farge("--graf-rutenett");

  lerret.parentElement.hidden = false;
  const reserve = lerret.closest("figure").querySelector(".grafreserve");
  if (reserve) {
    reserve.hidden = true;
  }

  // Som i mal 1: teksten følger tekststørrelsen på siden, også med 200 % tekst.
  const SMAL = 640;
  const skrift = { size: 12 };
  let erSmal = false;
  const tilpass = (bredde) => {
    erSmal = bredde < SMAL;
    const grunn =
      parseFloat(getComputedStyle(document.documentElement).fontSize) || 16;
    skrift.size = Math.round(Math.min(grunn * (erSmal ? 0.95 : 0.8), 24));
  };

  const rader = [...document.querySelectorAll("tbody tr[data-indeks]")];
  function markerRad(indeks) {
    rader.forEach((rad) => {
      rad.classList.toggle("markert", Number(rad.dataset.indeks) === indeks);
    });
  }

  // Andelen over hver søyle, og «usikker» over andelen for en usikker gruppe.
  // Skriften blir mindre når teksten ellers er bredere enn plassen til søylen.
  const verdier = {
    id: "verdier3",
    afterDatasetsDraw: (diagrammet) => {
      const ctx = diagrammet.ctx;
      const familie = farge("--skrift-tekst");
      const plass = diagrammet.chartArea.width / Math.max(søyler.grupper.length, 1);
      ctx.save();
      ctx.textAlign = "center";
      ctx.textBaseline = "bottom";
      ctx.fillStyle = tekst;
      // Én felles størrelse for alle søylene, så ingen andel ser større ut
      // enn en annen. Blir den mindre enn 12 px, står andelene uten «%», som
      // aksen viser, så de kan leses også med 200 % tekst.
      const felles = (etiketter) =>
        Math.min(
          ...etiketter.map((t) => passendeSkrift(ctx, t, plass, skrift.size, familie))
        );
      let etiketter = søyler.andelstekst;
      let størrelse = felles(etiketter);
      if (størrelse < 12) {
        etiketter = etiketter.map((t) => t.replace(/\s%$/, ""));
        størrelse = felles(etiketter);
      }
      const usikker = passendeSkrift(
        ctx,
        tekster.tekstUsikker,
        plass,
        størrelse,
        familie
      );
      diagrammet.getDatasetMeta(0).data.forEach((søyle, i) => {
        if (søyler.andel[i] === null) {
          return;
        }
        ctx.font = "600 " + størrelse + "px " + familie;
        ctx.fillText(etiketter[i], søyle.x, søyle.y - 4);
        if (søyler.usikker[i]) {
          ctx.font = "600 " + usikker + "px " + familie;
          ctx.fillText(tekster.tekstUsikker, søyle.x, søyle.y - 6 - størrelse);
        }
      });
      ctx.restore();
    },
  };

  // Teksten under søylene er så stor som det er plass til under hver søyle,
  // men aldri større enn resten av teksten i grafen. Blir den mindre enn
  // 12 px, deles aldersgruppene i to linjer ved tankestreken («15–» og «29»),
  // så de ikke går i hverandre på smal skjerm eller med 200 % tekst.
  const måler = document.createElement("canvas").getContext("2d");
  const akse = { size: 12, todelt: false };
  const del = (t) => t.split(/(?<=–)/);
  const tilpassAkse = (bredde) => {
    // Y-aksen tar en del av bredden, mer på smal skjerm og med stor tekst.
    const plass = (bredde * (erSmal ? 0.65 : 0.8)) / Math.max(søyler.grupper.length, 1) - 6;
    const bredest = (navn, størrelse) => {
      måler.font = størrelse + "px " + farge("--skrift-tekst");
      return Math.max(...navn.map((t) => måler.measureText(t).width));
    };
    const hele = erSmal ? søyler.kort : søyler.grupper;
    let størrelse = skrift.size;
    while (størrelse > 12 && bredest(hele, størrelse) > plass) {
      størrelse -= 1;
    }
    akse.todelt = bredest(hele, størrelse) > plass;
    if (akse.todelt) {
      const deler = hele.flatMap(del);
      størrelse = skrift.size;
      while (størrelse > 9 && bredest(deler, størrelse) > plass) {
        størrelse -= 1;
      }
    }
    akse.size = størrelse;
  };

  Chart.defaults.font.family = farge("--skrift-tekst");
  const tegn = () => {
    tilpass(lerret.parentElement.clientWidth);
    tilpassAkse(lerret.parentElement.clientWidth);
    const diagram = new Chart(lerret, {
      type: "bar",
      data: {
        labels: søyler.grupper,
        datasets: [
          {
            label: tekster.tekstY,
            data: søyler.andel,
            borderColor: linje,
            borderWidth: 2,
            // Usikker gruppe: åpen søyle, ikke bare en annen farge (FR-10).
            backgroundColor: (ctx) =>
              søyler.usikker[ctx.dataIndex] ? bakgrunn : linje,
            hoverBackgroundColor: (ctx) =>
              søyler.usikker[ctx.dataIndex] ? bakgrunn : linje,
            hoverBorderWidth: 3,
          },
        ],
      },
      plugins: [
        verdier,
        {
          id: "markerRad3",
          afterEvent: (diagrammet) => {
            const aktive = diagrammet.getActiveElements();
            markerRad(aktive.length ? aktive[0].index : null);
          },
        },
      ],
      options: {
        maintainAspectRatio: false,
        animation: false,
        color: tekst,
        onResize: (diagrammet, størrelse) => {
          const { scales, plugins } = diagrammet.options;
          tilpass(størrelse.width);
          tilpassAkse(størrelse.width);
          const ny = () => ({ size: skrift.size });
          scales.x.ticks.font = { size: akse.size };
          scales.x.title.font = ny();
          scales.x.title.text = erSmal ? tekster.tekstX + " (år)" : tekster.tekstX;
          scales.y.ticks.font = ny();
          scales.y.title.font = ny();
          plugins.tooltip.titleFont = ny();
          plugins.tooltip.bodyFont = ny();
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            titleFont: { size: skrift.size },
            bodyFont: { size: skrift.size },
            callbacks: {
              title: (elementer) => søyler.grupper[elementer[0].dataIndex],
              label: (ctx) => {
                const i = ctx.dataIndex;
                const linjer = [
                  tekster.tekstAndel + ": " + søyler.andelstekst[i],
                  tekster.tekstTester + ": " + søyler.tester[i],
                  tekster.tekstPositive + ": " + søyler.positive[i],
                ];
                if (søyler.usikker[i]) {
                  linjer.push(tekster.tekstUsikker);
                }
                return linjer;
              },
            },
          },
        },
        scales: {
          x: {
            title: {
              display: true,
              text: erSmal ? tekster.tekstX + " (år)" : tekster.tekstX,
              color: tekst,
              font: { size: skrift.size },
            },
            ticks: {
              color: tekst,
              font: { size: akse.size },
              maxRotation: 0,
              autoSkip: false,
              // På smal skjerm står bare tallene, uten «år» (aksen sier «år»).
              callback: (verdi) => {
                const navn = erSmal ? søyler.kort[verdi] : søyler.grupper[verdi];
                return akse.todelt ? del(navn) : navn;
              },
            },
            grid: { display: false },
          },
          y: {
            beginAtZero: true,
            // Luft over søylene, så andelen og «usikker» får plass.
            grace: "25%",
            title: {
              display: true,
              text: tekster.tekstY,
              color: tekst,
              font: { size: skrift.size },
            },
            ticks: {
              color: tekst,
              font: { size: skrift.size },
              callback: (verdi) => verdi.toLocaleString("nb-NO") + " %",
            },
            grid: { color: rutenett },
          },
        },
      },
    });

    // Rad i tabellen → samme søyle i grafen, med tester og positive prøver.
    function markerSøyle(indeks) {
      const aktive = indeks === null ? [] : [{ datasetIndex: 0, index: indeks }];
      diagram.setActiveElements(aktive);
      const søyle = indeks === null ? null : diagram.getDatasetMeta(0).data[indeks];
      diagram.tooltip.setActiveElements(
        aktive,
        søyle ? { x: søyle.x, y: søyle.y } : { x: 0, y: 0 }
      );
      diagram.update();
    }
    rader.forEach((rad) => {
      const indeks = Number(rad.dataset.indeks);
      rad.tabIndex = 0;
      const vis = () => {
        markerRad(indeks);
        markerSøyle(indeks);
      };
      const skjul = () => {
        markerRad(null);
        markerSøyle(null);
      };
      rad.addEventListener("mouseenter", vis);
      rad.addEventListener("focus", vis);
      rad.addEventListener("mouseleave", skjul);
      rad.addEventListener("blur", skjul);
    });
  };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(tegn);
})();
