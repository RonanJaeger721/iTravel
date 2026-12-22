/* iTravel Corporate: retreat collections and destination packages (central data source) */
window.IT_CORP = {
  cats: [
    { id: "executive", name: "Executive Escapes", desc: "Leadership retreats, strategic planning and executive networking.", img: "1573167507387-6b4b98cb7c13" },
    { id: "team", name: "Team Recharge", desc: "Team building, collaboration, adventure and employee engagement.", img: "1775123465209-68d1af71060d" },
    { id: "reward", name: "Reward Journeys", desc: "Incentive travel, employee recognition and corporate celebrations.", img: "1513415277900-a62401e19be4" },
    { id: "summit", name: "Vision Summits", desc: "Conferences, annual planning and organisational gatherings.", img: "1606836591695-4d58a73eba1e" },
    { id: "mindful", name: "Mindful Escapes", desc: "Wellness, relaxation and rejuvenation.", img: "1759825413471-bb6053963209" },
    { id: "global", name: "Global Perspectives", desc: "International business exposure, professional networking and educational journeys.", img: "1508964942454-1a56651d54ac" }
  ],
  regions: ["Southern Africa", "East Africa & Indian Ocean", "Middle East", "Asia"],
  exclusions: ["International and regional flights, unless quoted", "Visas and visa fees", "Travel insurance", "Personal expenses, gratuities and items not listed"],
  enhancements: ["Professional retreat facilitators", "Team-building specialists", "Personalised corporate gifts", "Branded event materials", "Photography and videography", "Awards ceremonies and gala dinners", "Spa and wellness treatments", "Visa assistance", "Travel insurance assistance", "Premium transport and private charters"],
  pkgs: [
    { id: "zambezi-executive-escape", name: "The Zambezi Executive Escape", dest: "Victoria Falls", country: "Zimbabwe", region: "Southern Africa", dur: "3 days / 2 nights", cats: ["executive"], feat: true,
      imgs: ["1533094602577-198d3beab8ea", "1603201236596-eb1a63eb0ede"],
      blurb: "Combine leadership strategy with the natural beauty of Victoria Falls in a thoughtfully curated executive getaway.",
      items: ["Luxury lodge accommodation", "Airport transfers", "Daily breakfast and selected meals", "Private meeting facilities and refreshments", "Zambezi sunset cruise", "Guided Victoria Falls rainforest experience", "Welcome dinner", "Group travel coordination"],
      itin: ["Arrival, lodge check-in, sunset cruise and welcome dinner.", "Strategy session, rainforest excursion and group dinner.", "Leadership reflection, breakfast and departure."] },
    { id: "chobe-safari-retreat", name: "The Chobe Safari Retreat", dest: "Chobe", country: "Botswana", region: "Southern Africa", dur: "4 days / 3 nights", cats: ["team", "reward"], feat: true,
      imgs: ["1595062889972-9c7125152cc0", "1602132091219-68abce656b92"],
      blurb: "Reward your team with an extraordinary African wilderness experience centred on adventure and connection.",
      items: ["Safari lodge accommodation", "Group transfers", "Selected meals", "Guided game drives", "Chobe River cruise", "Team-building activities", "Bush dining experience", "Corporate celebration dinner"],
      itin: ["Arrival and welcome dinner.", "Safari game drive and river cruise.", "Team-building activities and celebration dinner.", "Breakfast and departure."] },
    { id: "cape-coast-corporate-escape", name: "The Cape & Coast Corporate Escape", dest: "Cape Town", country: "South Africa", region: "Southern Africa", dur: "5 days / 4 nights", cats: ["executive", "summit"], feat: true,
      imgs: ["1580060839134-75a5edca2e99"],
      blurb: "An inspiring combination of business, breathtaking scenery, fine dining and professional networking.",
      items: ["Premium hotel accommodation", "Airport transfers", "Daily breakfast", "Private meeting venue", "Table Mountain experience", "Cape Peninsula excursion", "Cape Winelands experience", "Selected group dinners", "Dedicated travel coordination"],
      itin: ["Arrival and welcome dinner.", "Corporate planning session and Table Mountain.", "Cape Peninsula excursion.", "Winelands experience and networking dinner.", "Departure."] },
    { id: "lake-leisure-retreat", name: "The Lake & Leisure Retreat", dest: "Lake Malawi", country: "Malawi", region: "Southern Africa", dur: "4 days / 3 nights", cats: ["mindful", "team"],
      imgs: ["1789587870068-bf23efb65498", "1789587871536-df88b0416b9c"],
      blurb: "A peaceful lakeside escape designed to help teams reconnect, unwind and return refreshed.",
      items: ["Lakeside resort accommodation", "Group transfers", "Breakfast and selected meals", "Boat excursions", "Wellness activities", "Team connection sessions", "Lakeside group dining"],
      itin: ["Arrival and lakeside welcome dinner.", "Wellness activities, boat excursion and beach leisure.", "Team activities and sunset dinner.", "Departure."] },
    { id: "island-reset", name: "The Island Reset", dest: "Bazaruto Archipelago", country: "Mozambique", region: "East Africa & Indian Ocean", dur: "5 days / 4 nights", cats: ["reward", "mindful"], feat: true,
      imgs: ["1666778439853-540bae64fa9f", "1567452340395-718b7a94a1c8"],
      blurb: "An exclusive island experience for employee recognition, executive relaxation and premium corporate celebrations.",
      items: ["Beachfront resort accommodation", "Airport and applicable boat transfers", "Meals according to resort package", "Island excursions", "Dhow sailing experience, subject to availability", "Beach activities", "Wellness experience", "Private farewell dinner"],
      itin: ["Arrival, boat transfer to the island and welcome evening.", "Island excursion and beach leisure.", "Dhow sailing experience and beach activities.", "Wellness experience and private farewell dinner.", "Breakfast and departure."], sample: true },
    { id: "desert-dunes-escape", name: "The Desert & Dunes Escape", dest: "Namibia", country: "Namibia", region: "Southern Africa", dur: "5 days / 4 nights", cats: ["executive", "team"],
      imgs: ["1588788839689-132558996bea", "1559160581-44bd4222d397"],
      blurb: "Experience the dramatic beauty of Namibia while creating space for fresh thinking, reflection and connection.",
      items: ["Boutique hotel and desert lodge accommodation", "Scenic transfers", "Selected meals", "Guided desert excursions", "Nature and photography experiences", "Team reflection sessions", "Group farewell dinner"],
      itin: ["Arrival and boutique hotel check-in.", "Scenic transfer to the desert lodge and sunset experience.", "Guided dune excursion and team reflection session.", "Nature and photography experience and group farewell dinner.", "Breakfast and departure."], sample: true },
    { id: "dubai-business-beyond", name: "Dubai Business & Beyond", dest: "Dubai", country: "United Arab Emirates", region: "Middle East", dur: "5 days / 4 nights", cats: ["global", "reward"], feat: true,
      imgs: ["1512453979798-5ea266f8880c"],
      blurb: "Where international business exposure meets world-class hospitality and unforgettable luxury experiences.",
      items: ["Premium hotel accommodation", "Airport transfers", "Daily breakfast", "Dubai city tour", "Burj Khalifa experience", "Desert safari", "Selected group dinners", "Business networking or industry visits, subject to arrangement", "Dedicated travel coordination"],
      itin: ["Arrival and welcome dinner.", "Business networking or industry exposure.", "City tour and Burj Khalifa.", "Desert safari and private dinner.", "Departure."] },
    { id: "singapore-innovation-journey", name: "The Singapore Innovation Journey", dest: "Singapore", country: "Singapore", region: "Asia", dur: "5 days / 4 nights", cats: ["global"], feat: true,
      imgs: ["1525625293386-3f8f99389edd", "1508964942454-1a56651d54ac"],
      blurb: "A forward-thinking corporate journey focused on innovation, technology, international business and professional development.",
      items: ["Hotel accommodation", "Airport transfers", "Daily breakfast", "Guided city experiences", "Gardens by the Bay", "Industry and technology visits, subject to arrangement", "Business networking opportunities", "Selected group dinners", "Travel coordination"],
      itin: ["Arrival and welcome dinner.", "Industry and technology visits.", "Guided city experience and Gardens by the Bay.", "Business networking and group dinner.", "Departure."], sample: true },
    { id: "japan-corporate-discovery", name: "The Japan Corporate Discovery", dest: "Tokyo & Kyoto", country: "Japan", region: "Asia", dur: "7 days / 6 nights", cats: ["global"],
      imgs: ["1526481280693-3bfa7568e0f3", "1545569341-9eb8b30979d9"],
      blurb: "Discover the intersection of innovation, tradition, business excellence and Japanese culture.",
      items: ["Six nights of accommodation", "Airport transfers", "Intercity transportation", "Daily breakfast", "Guided Tokyo and Kyoto experiences", "Cultural immersion activities", "Selected industry visits, subject to arrangement", "Farewell dinner", "Group coordination"],
      itin: ["Arrival in Tokyo and check-in.", "Guided Tokyo experience.", "Selected industry visit and evening at leisure.", "Intercity transfer to Kyoto.", "Guided Kyoto experience and cultural immersion.", "Cultural activities and farewell dinner.", "Departure."], sample: true },
    { id: "zanzibar-recharge", name: "The Zanzibar Recharge", dest: "Zanzibar", country: "Tanzania", region: "East Africa & Indian Ocean", dur: "5 days / 4 nights", cats: ["mindful", "team"],
      imgs: ["1575999502951-4ab25b5ca889"],
      blurb: "A tropical corporate escape combining relaxation, cultural discovery and team connection.",
      items: ["Beachfront resort accommodation", "Airport transfers", "Daily breakfast and selected meals", "Stone Town cultural tour", "Spice farm experience", "Sunset dhow cruise", "Team activities", "Beachfront farewell dinner"],
      itin: ["Arrival and resort check-in.", "Stone Town cultural tour and spice farm experience.", "Team activities and sunset dhow cruise.", "Beach leisure and beachfront farewell dinner.", "Departure."], sample: true },
    { id: "okavango-experience", name: "The Okavango Experience", dest: "Okavango Delta", country: "Botswana", region: "Southern Africa", dur: "5 days / 4 nights", cats: ["reward"],
      imgs: ["1760512559343-aa2ec0abf85c", "1531208853003-c1ec1b8a81d7"],
      blurb: "An exclusive wilderness incentive journey for high-performing teams and senior executives.",
      items: ["Luxury safari accommodation", "Applicable lodge transfers", "Selected meals", "Guided wildlife experiences", "Seasonal mokoro excursions, where available", "Private group dining", "Travel coordination"],
      itin: ["Arrival and lodge transfer.", "Guided wildlife experience.", "Mokoro excursion, where available.", "Wildlife experience and private group dinner.", "Departure."], sample: true },
    { id: "tropical-team-escape", name: "The Tropical Team Escape", dest: "Mauritius", country: "Mauritius", region: "East Africa & Indian Ocean", dur: "6 days / 5 nights", cats: ["team", "reward"],
      imgs: ["1513415277900-a62401e19be4"],
      blurb: "Reward exceptional performance with a tropical resort getaway combining adventure, relaxation and celebration.",
      items: ["Beach resort accommodation", "Airport transfers", "Selected meals", "Island sightseeing", "Catamaran excursion", "Beach team-building activities", "Corporate gala or farewell dinner"],
      itin: ["Arrival and resort check-in.", "Island sightseeing.", "Catamaran excursion.", "Beach team-building activities.", "Leisure day and corporate gala dinner.", "Departure."], sample: true },
    { id: "kuala-lumpur-business-escape", name: "The Kuala Lumpur Business Escape", dest: "Kuala Lumpur", country: "Malaysia", region: "Asia", dur: "6 days / 5 nights", cats: ["global"],
      imgs: ["1596422846543-75c6fc197f07"],
      blurb: "An international business and cultural experience for ambitious organisations seeking new perspectives.",
      items: ["Hotel accommodation", "Airport transfers", "Daily breakfast", "City sightseeing", "Petronas Twin Towers experience", "Batu Caves excursion", "Business networking arrangements, subject to availability", "Group dinners"],
      itin: ["Arrival and group dinner.", "City sightseeing.", "Business networking arrangements.", "Petronas Twin Towers experience.", "Batu Caves excursion and farewell group dinner.", "Departure."], sample: true },
    { id: "bangkok-and-beyond", name: "Bangkok & Beyond", dest: "Bangkok", country: "Thailand", region: "Asia", dur: "6 days / 5 nights", cats: ["global", "team"],
      imgs: ["1562602833-0f4ab2fc46e3", "1563492065599-3520f775eeed"],
      blurb: "A vibrant blend of cultural discovery, extraordinary cuisine, adventure and corporate connection.",
      items: ["Premium hotel accommodation", "Airport transfers", "Daily breakfast", "Guided cultural excursions", "Chao Phraya River experience", "Thai cooking group experience", "Wellness activities", "Farewell dinner"],
      itin: ["Arrival and hotel check-in.", "Guided cultural excursion.", "Chao Phraya River experience.", "Thai cooking group experience.", "Wellness activities and farewell dinner.", "Departure."], sample: true }
  ]
};

(() => {
  const C = window.IT_CORP, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const U = (id, w) => `https://images.unsplash.com/photo-${id}?auto=format&fit=crop&w=${w}&q=72`;
  const catName = id => C.cats.find(c => c.id === id).name;
  const isIncl = t => /accommodation|transfers?|breakfast|meals|coordination|transportation|refreshments/i.test(t);
  const card = p => `
    <article class="pk cpc rv in" data-id="${p.id}">
      <div class="im"><img loading="lazy" src="${U(p.imgs[0], 700)}" alt="${p.dest}, ${p.country}" width="700" height="540">
        <div class="badge"><span class="o">${p.dur}</span></div></div>
      <div class="bd">
        <div class="pl">${p.dest === p.country ? p.country : p.dest + ", " + p.country}</div>
        <h3>${p.name}</h3>
        <div class="ctags">${p.cats.map(c => `<span>${catName(c)}</span>`).join("")}</div>
        <p class="bl">${p.blurb}</p>
        <div class="ft"><button class="btn ghost" type="button" data-view="${p.id}">View Package</button><button class="btn navy" type="button" data-quote="${p.id}">Request a Quote</button></div>
      </div>
    </article>`;
  const feat = $("#cfeat"); if (feat) feat.innerHTML = C.pkgs.filter(p => p.feat).map(card).join("");

  const grid = $("#call"), reg = $("#c-reg"), cnt = $("#c-count"); let cat = "";
  const render = () => {
    const list = C.pkgs.filter(p => (!cat || p.cats.includes(cat)) && (!reg.value || p.region === reg.value));
    grid.innerHTML = list.length ? list.map(card).join("") : `<p class="fine">No retreats match these filters yet. Request a Corporate Proposal and we will tailor one for you.</p>`;
    cnt.textContent = `${list.length} retreat${list.length === 1 ? "" : "s"}`;
  };
  const setCat = c => { cat = c; $$("[data-c]").forEach(b => b.setAttribute("aria-pressed", b.dataset.c === c)); render(); };
  if (grid) {
    $$("[data-c]").forEach(b => b.addEventListener("click", () => setCat(b.dataset.c)));
    reg.addEventListener("change", render); render();
    $$("[data-cat]").forEach(b => b.addEventListener("click", () => { reg.value = ""; setCat(b.dataset.cat); $("#retreats").scrollIntoView({ behavior: "smooth" }); }));
  }

  const dlg = $("#cpk"), body = $(".cpk-b", dlg);
  const li = xs => `<ul>${xs.map(x => `<li>${x}</li>`).join("")}</ul>`;
  const open = id => {
    const p = C.pkgs.find(x => x.id === id); if (!p) return;
    $(".dh img", dlg).src = U(p.imgs[0], 1100); $(".dh img", dlg).alt = `${p.dest}, ${p.country}`;
    $(".dh small", dlg).textContent = `${p.dest === p.country ? p.country : p.dest + ", " + p.country} · ${p.dur}`;
    $("#cpk-t").textContent = p.name;
    body.innerHTML = `
      ${p.imgs.length > 1 ? `<div class="cgal">${p.imgs.map(i => `<img loading="lazy" src="${U(i, 600)}" alt="${p.dest}, ${p.country}">`).join("")}</div>` : ""}
      <div class="ctags">${p.cats.map(c => `<span>${catName(c)}</span>`).join("")}</div>
      <h4>Overview</h4><p>${p.blurb}</p>
      <h4>Experience highlights</h4>${li(p.items.filter(x => !isIncl(x)))}
      <h4>Sample itinerary</h4><ol class="citin">${p.itin.map((d, i) => `<li><b>Day ${i + 1}</b><span>${d}</span></li>`).join("")}</ol>
      <div class="ccols"><div><h4>Package inclusions</h4>${li(p.items.filter(isIncl))}</div><div><h4>Exclusions</h4>${li(C.exclusions)}</div></div>
      <h4>Optional enhancements</h4><p class="cenh">${C.enhancements.join(" · ")}</p>
      <p class="cprice"><b>Tailor-made pricing.</b> Request a Corporate Proposal.</p>
      <p class="fine">All itineraries are illustrative and can be customised to your organisation's requirements. Package inclusions, accommodation, activities and pricing are subject to availability and confirmation. Flights, visas, travel insurance and personal expenses are excluded unless specifically included in your quotation.</p>
      <div class="acts"><button class="btn" type="button" data-quote="${p.id}">Request a Quote</button></div>`;
    body.scrollTop = 0; dlg.showModal();
    history.replaceState(null, "", "#" + p.id);
  };
  const close = () => { dlg.close(); };
  dlg.addEventListener("close", () => history.replaceState(null, "", location.pathname));
  $(".x", dlg).addEventListener("click", close);
  dlg.addEventListener("click", e => { if (e.target === dlg) close(); });

  document.addEventListener("click", e => {
    const v = e.target.closest("[data-view]"); if (v) return open(v.dataset.view);
    const q = e.target.closest("[data-quote]"); if (!q) return;
    const p = C.pkgs.find(x => x.id === q.dataset.quote);
    if (dlg.open) dlg.close();
    $("#k-pkg").value = p.name;
    const d = $$("#k-dest option").find(o => o.value.startsWith(p.dest)); if (d) $("#k-dest").value = d.value;
    const obj = { executive: "Leadership planning", team: "Team building", reward: "Employee rewards", summit: "Conferences", mindful: "Wellness", global: "International business exposure" }[p.cats[0]];
    $("#k-obj").value = obj;
    $("#proposal").scrollIntoView({ behavior: "smooth" });
    setTimeout(() => $("#k-name").focus({ preventScroll: true }), 600);
  });
  if (location.hash.length > 1) open(decodeURIComponent(location.hash.slice(1)));
})();
