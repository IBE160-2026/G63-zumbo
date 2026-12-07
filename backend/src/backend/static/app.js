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
  const vis = (visAlle) => {
    alle = visAlle;
    rader.forEach((rad, i) => {
      rad.hidden = !alle && i < rader.length - ANTALL;
    });
    panel.hidden = !smal.matches;
    knapp.setAttribute("aria-expanded", String(alle));
    knapp.textContent = alle ? knapp.dataset.skjul : knapp.dataset.vis;
    status.textContent = alle
      ? ""
      : status.dataset.tekst
          .replace("{antall}", ANTALL)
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
      const størrelse = skrift.size;
      ctx.save();
      ctx.font = "600 " + størrelse + "px " + farge("--skrift-tekst");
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
            pointStyle: (ctx) => (erTopp(ctx) ? "triangle" : "circle"),
            pointRadius: (ctx) => (erTopp(ctx) ? radius(ctx) + 3 : radius(ctx)),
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
