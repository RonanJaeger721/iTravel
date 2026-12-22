/* iTravel Holidays - site behaviour. Built by Jaeger Media. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const IT = window.IT;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const money = n => "US$" + n.toLocaleString("en-US");
  const wa = (num, text) => `https://wa.me/${num}?text=${encodeURIComponent(text)}`;
  const ICON = {
    bed: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 18V7m0 7h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="2"/></svg>',
    cup: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 8h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM16 9h2a2 2 0 0 1 0 4h-2M7 3v2M11 3v2"/></svg>',
    plane: '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>',
    doc: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/></svg>',
    arrow: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
  };

  /* header state */
  const hdr = $(".hdr");
  if (hdr) {
    const set = () => hdr.classList.toggle("solid", scrollY > 40);
    set(); addEventListener("scroll", set, { passive: true });
  }
  /* mobile menu */
  const burger = $(".burger");
  if (burger) {
    burger.addEventListener("click", () => {
      const open = document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", open);
      $(".mnav").setAttribute("aria-hidden", !open);
    });
    $$(".mnav a").forEach(a => a.addEventListener("click", () => document.body.classList.remove("menu-open")));
    addEventListener("keydown", e => { if (e.key === "Escape") document.body.classList.remove("menu-open"); });
  }

  /* reveal on scroll - fades in going down, resets when scrolled back above */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) e.target.classList.add("in");
    else if (e.boundingClientRect.top > innerHeight) e.target.classList.remove("in");
  }), { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
  const watch = () => $$(".rv:not([data-w])").forEach(el => { el.dataset.w = 1; reduce ? el.classList.add("in") : io.observe(el); });
  watch();

  /* package card */
  const card = p => `
    <article class="pk rv" data-id="${p.id}">
      <div class="im"><img loading="lazy" src="${IT.U(p.img, 700)}" alt="${p.name}, ${p.place}" width="700" height="540">
        <div class="badge">${p.nights ? `<span class="o">${p.nights} nights</span>` : ""}<span>${"★".repeat(p.stars)} hotel</span></div></div>
      <div class="bd">
        <div class="pl">${p.place}</div>
        <h3>${p.name}</h3>
        <p class="bl">${p.blurb}</p>
        <div class="inc"><span>${ICON.plane}Flights</span><span>${ICON.doc}Visa</span><span>${ICON.cup}Breakfast</span></div>
        <div class="lay">Pay in easy installments available</div>
        <div class="ft"><div class="pr"><small>From, per person</small><b>${money(p.price)}</b></div>
        <button class="btn navy" data-enquire="${p.id}">Enquire</button></div>
      </div>
    </article>`;

  /* home: featured rail */
  const rail = $("#rail");
  if (rail) {
    const pick = ["dubai", "zanzibar", "thailand", "capetown", "mauritius", "doha-maldives", "bali", "egypt"];
    rail.innerHTML = pick.map(id => card(IT.packages.find(p => p.id === id))).join("");
    watch();
    $$("[data-rail]").forEach(b => b.addEventListener("click", () => rail.scrollBy({ left: (b.dataset.rail === "next" ? 1 : -1) * rail.clientWidth * .8, behavior: "smooth" })));
    let down = false, sx = 0, sl = 0;
    rail.addEventListener("pointerdown", e => { if (e.pointerType !== "mouse" || e.target.closest("button")) return; down = true; sx = e.clientX; sl = rail.scrollLeft; rail.style.scrollSnapType = "none"; });
    addEventListener("pointermove", e => { if (down) rail.scrollLeft = sl - (e.clientX - sx); });
    addEventListener("pointerup", () => { if (down) { down = false; rail.style.scrollSnapType = ""; } });
  }

  /* home: three-ways panels */
  $$(".ways .way").forEach(w => {
    const on = () => { $$(".ways .way").forEach(x => x.classList.toggle("on", x === w)); };
    w.addEventListener("mouseenter", on); w.addEventListener("focusin", on);
  });

  /* home: boarding-pass finder */
  const finder = $("#finder");
  if (finder) {
    const dest = $("#f-dest"), style = $("#f-style"), when = $("#f-when"), code = $("#f-code"), city = $("#f-city");
    IT.packages.forEach(p => dest.insertAdjacentHTML("beforeend", `<option value="${p.id}">${p.name}</option>`));
    const codes = { dubai: "DXB", thailand: "HKT", zanzibar: "ZNZ", malaysia: "KUL", bali: "DPS", mauritius: "MRU", capetown: "CPT", hongkong: "HKG", seychelles: "SEZ", japan: "NRT", egypt: "CAI", singapore: "SIN", doha: "DOH", srilanka: "CMB", vietnam: "HAN", "doha-maldives": "MLE" };
    const upd = () => { const p = IT.packages.find(x => x.id === dest.value); code.textContent = p ? codes[p.id] : "ANY"; city.textContent = p ? p.name : "Anywhere"; };
    dest.addEventListener("change", upd); upd();
    finder.addEventListener("submit", e => {
      e.preventDefault();
      const q = new URLSearchParams();
      if (dest.value) q.set("dest", dest.value);
      if (style.value) q.set("style", style.value);
      location.href = "/holidays/" + (q.toString() ? "?" + q : "") + "#packages";
    });
    $("#f-wa").addEventListener("click", () => {
      const p = IT.packages.find(x => x.id === dest.value);
      const msg = `Hi iTravel! I'd like help planning a trip.\nDestination: ${p ? p.name : "Open to ideas"}\nStyle: ${style.value || "Any"}\nWhen: ${when.value || "Flexible"}`;
      open(wa(IT.wa.holidays, msg), "_blank", "noopener");
    });
  }

  /* holidays page: filter grid */
  const grid = $("#pgrid");
  if (grid) {
    const params = new URLSearchParams(location.search);
    const state = { region: "All", style: params.get("style") || "", q: "", sort: "featured", dest: params.get("dest") || "" };
    const styleSel = $("#p-style"), search = $("#p-q"), sortSel = $("#p-sort"), count = $("#p-count");
    if (state.style) styleSel.value = state.style;
    if (state.dest) { const p = IT.packages.find(x => x.id === state.dest); if (p) { state.q = p.name; search.value = p.name; } }
    const render = () => {
      let list = IT.packages.filter(p =>
        (state.region === "All" || p.region === state.region) &&
        (!state.style || p.styles.includes(state.style)) &&
        (!state.q || (p.name + " " + p.place + " " + p.region).toLowerCase().includes(state.q.toLowerCase())));
      if (state.sort === "low") list = [...list].sort((a, b) => a.price - b.price);
      if (state.sort === "high") list = [...list].sort((a, b) => b.price - a.price);
      grid.innerHTML = list.length ? list.map(card).join("") : `<div class="empty"><p><b>No packages match those filters yet.</b></p><p>Ask us. We can tailor a trip to almost anywhere.</p><button class="btn" id="p-reset">Reset filters</button></div>`;
      count.textContent = `${list.length} of ${IT.packages.length} packages`;
      const r = $("#p-reset"); if (r) r.addEventListener("click", reset);
      watch();
    };
    const reset = () => { state.region = "All"; state.style = ""; state.q = ""; styleSel.value = ""; search.value = ""; $$(".chip[data-region]").forEach(c => c.setAttribute("aria-pressed", c.dataset.region === "All")); render(); };
    $$(".chip[data-region]").forEach(c => c.addEventListener("click", () => {
      state.region = c.dataset.region; $$(".chip[data-region]").forEach(x => x.setAttribute("aria-pressed", x === c)); render();
    }));
    styleSel.addEventListener("change", () => { state.style = styleSel.value; render(); });
    search.addEventListener("input", () => { state.q = search.value.trim(); render(); });
    sortSel.addEventListener("change", () => { state.sort = sortSel.value; render(); });
    render();
  }

  /* package enquiry dialog → WhatsApp handoff */
  const dlg = $("#enq");
  if (dlg) {
    const f = $("form", dlg);
    document.addEventListener("click", e => {
      const b = e.target.closest("[data-enquire]"); if (!b) return;
      const p = IT.packages.find(x => x.id === b.dataset.enquire);
      $(".dh img", dlg).src = IT.U(p.img, 900); $(".dh img", dlg).alt = "";
      $(".dh h3", dlg).textContent = p.name;
      $(".dh small", dlg).textContent = `${p.nights ? p.nights + " nights · " : ""}from ${money(p.price)} per person`;
      f.dataset.pkg = p.id; f.reset(); $$(".err", f).forEach(x => x.textContent = ""); $$("[aria-invalid]", f).forEach(x => x.removeAttribute("aria-invalid"));
      dlg.showModal();
    });
    $(".x", dlg).addEventListener("click", () => dlg.close());
    dlg.addEventListener("click", e => { if (e.target === dlg) dlg.close(); });
    f.addEventListener("submit", e => {
      e.preventDefault();
      if (!validate(f)) return;
      const p = IT.packages.find(x => x.id === f.dataset.pkg), d = new FormData(f);
      const msg = `Hi iTravel! I'm interested in the ${p.name} package (${p.nights ? p.nights + " nights, " : ""}from ${money(p.price)} pp).\nName: ${d.get("name")}\nTravellers: ${d.get("pax")}\nPreferred month: ${d.get("month") || "Flexible"}${d.get("note") ? "\nNotes: " + d.get("note") : ""}`;
      open(wa(IT.wa.holidays, msg), "_blank", "noopener");
      dlg.close();
    });
  }

  /* generic validated forms → WhatsApp handoff (data-wa-form="holidays|club") */
  function validate(f) {
    let ok = true;
    $$("[required]", f).forEach(i => {
      const err = i.closest(".fl")?.querySelector(".err");
      const bad = !i.value.trim() || (i.type === "email" && i.value && !/^\S+@\S+\.\S+$/.test(i.value)) || (i.type === "tel" && i.value.replace(/\D/g, "").length < 9);
      i.setAttribute("aria-invalid", bad); if (err) err.textContent = bad ? (i.dataset.msg || "Please fill this in.") : "";
      if (bad && ok) { i.focus(); ok = false; }
    });
    return ok;
  }
  $$("form[data-wa-form]").forEach(f => f.addEventListener("submit", e => {
    e.preventDefault();
    if (!validate(f)) return;
    const d = new FormData(f), lines = [f.dataset.intro];
    for (const [k, v] of d.entries()) if (String(v).trim()) lines.push(`${f.querySelector(`[name="${k}"]`).dataset.label || k}: ${v}`);
    open(wa(IT.wa[f.dataset.waForm], lines.join("\n")), "_blank", "noopener");
    const s = f.querySelector(".sent"); if (s) s.hidden = false;
  }));

  /* journey timeline (sticky stage synced to list) */
  const jr = $("#journey");
  if (jr) {
    const stage = $(".stage", jr), ol = $("ol", jr);
    stage.innerHTML = IT.journeys2027.map((j, i) => `<img src="${IT.U(j.img, 1000)}" alt="${j.name}" ${i ? 'loading="lazy"' : ""} class="${i ? "" : "on"}">`).join("") +
      `<div class="cap"><div><small id="jr-mo">${IT.journeys2027[0].month}</small><br><b id="jr-nm">${IT.journeys2027[0].name}</b></div><div class="prog">${IT.journeys2027.map((_, i) => `<i class="${i ? "" : "on"}"></i>`).join("")}</div></div>`;
    ol.innerHTML = IT.journeys2027.map((j, i) => `
      <li class="${i ? "" : "on"}" data-i="${i}">
        <div class="mob"><img loading="lazy" src="${IT.U(j.img, 900)}" alt="${j.name}"></div>
        <div class="mo">${j.n} · ${j.month}</div>
        <h3>${j.name} <small>${j.nights} nights</small></h3>
        <p>${j.tag}</p>
        <span class="dt">${ICON.plane.replace("<svg", '<svg width="16" height="16"')} ${j.dates}</span>
      </li>`).join("");
    const imgs = $$("img", stage), bars = $$(".prog i", stage), lis = $$("li", ol);
    const setActive = i => {
      imgs.forEach((im, k) => im.classList.toggle("on", k === i));
      bars.forEach((b, k) => b.classList.toggle("on", k === i));
      lis.forEach((l, k) => l.classList.toggle("on", k === i));
      $("#jr-mo").textContent = IT.journeys2027[i].month; $("#jr-nm").textContent = IT.journeys2027[i].name;
    };
    const onScroll = () => {
      const mid = innerHeight * 0.5; let best = 0, bd = 1e9;
      lis.forEach((l, k) => { const r = l.getBoundingClientRect(); const d = Math.abs(r.top + r.height / 2 - mid); if (d < bd) { bd = d; best = k; } });
      setActive(best);
    };
    addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }

  /* club journeys grid */
  const jg = $("#jgrid");
  if (jg) {
    jg.innerHTML = IT.journeys2027.map(j => `
      <article class="jc rv">
        <img loading="lazy" src="${IT.U(j.img, 800)}" alt="${j.name}">
        <span class="mo">${j.month}</span><span class="nn">${j.n}</span>
        <h3>${j.name}</h3><p>${j.tag}</p>
        <div class="meta"><span>${j.dates} · ${j.nights} nights</span>
        <a href="${wa(IT.wa.club, `Hi iTravel Club! I'd like to reserve interest in the ${j.name} journey (${j.dates}). Please send me details and pricing.`)}" target="_blank" rel="noopener">Reserve interest</a></div>
      </article>`).join("");
    watch();
  }

  /* shirts */
  const sh = $("#shirts");
  if (sh) {
    $$("[data-srail]").forEach(b => b.addEventListener("click", () => sh.scrollBy({ left: +b.dataset.srail * sh.clientWidth * .8, behavior: "smooth" })));
    sh.innerHTML = IT.shirts.map((s, i) => `
      <button class="shirt rv" data-lb="/assets/img/${s.img}.webp" aria-label="View ${s.name} T-shirt larger"><span class="no">${String(i + 1).padStart(2, "0")}</span>
        <div class="im"><img loading="lazy" src="/assets/img/${s.img}.webp" alt="iTravel Club ${s.name} T-shirt" width="800" height="1000"></div>
        <div class="t"><b>${s.name}</b><span>${s.line}</span></div></button>`).join("");
    watch();
  }

  /* education calendar */
  const cal = $("#cal");
  if (cal) {
    cal.innerHTML = IT.edu.map(c => `
      <div class="ro rv">
        <div class="th"><img loading="lazy" src="${IT.U(c.img, 400)}" alt="${c.country}"></div>
        <div><h3>${c.country} <small class="du">${c.dur}</small></h3><div class="tm">${c.theme}</div><ul>${c.points.map(p => `<li>${p}</li>`).join("")}</ul></div>
        <div class="eacts"><button class="btn ghost" type="button" data-tour="${c.country}">View tour</button><a class="link ask" href="#partner" data-dest="${c.country}">Request School Quotation ${ICON.arrow.replace("<svg", '<svg width="16" height="16"')}</a></div>
      </div>`).join("");
    watch();
    document.addEventListener("click", e => { const a = e.target.closest("[data-dest]"); if (!a) return; const s = $("#s-dest"); if (s) s.value = a.dataset.dest; const d = $("#edlg"); if (d && d.open) d.close(); });
    const ed = $("#edlg");
    if (ed) {
      const li = xs => `<ul>${xs.map(x => `<li>${x}</li>`).join("")}</ul>`;
      document.addEventListener("click", e => {
        const b = e.target.closest("[data-tour]"); if (!b) return;
        const c = IT.edu.find(x => x.country === b.dataset.tour);
        $(".dh img", ed).src = IT.U(c.img, 1100); $(".dh img", ed).alt = c.country;
        $(".dh small", ed).textContent = `${c.country} · ${c.dur}`; $("#edlg-t").textContent = c.theme;
        $(".cpk-b", ed).innerHTML = `<h4>Tour concept</h4><p>${c.concept}</p><h4>Educational experiences</h4>${li(c.exp)}<h4>Package inclusions</h4>${li(c.inc)}
          <p class="fine" style="margin-top:16px">Visits to universities, companies, research centres and industrial facilities are subject to availability, institutional approval and age requirements. Flights, visa fees and other inclusions are confirmed in each final quotation.</p>
          <div class="acts" style="margin-top:16px"><a class="btn" href="#partner" data-dest="${c.country}">Request School Quotation</a></div>`;
        $(".cpk-b", ed).scrollTop = 0; ed.showModal();
      });
      $(".x", ed).addEventListener("click", () => ed.close());
      ed.addEventListener("click", e => { if (e.target === ed) ed.close(); });
    }
  }

  /* club slides rail */
  const sl = $("#slides");
  if (sl) $$("[data-rail2]").forEach(b => b.addEventListener("click", () => sl.scrollBy({ left: (b.dataset.rail2 === "next" ? 1 : -1) * sl.clientWidth * .8, behavior: "smooth" })));

  /* lightbox */
  const lb = $("#lb");
  if (lb) {
    document.addEventListener("click", e => {
      const b = e.target.closest("[data-lb]"); if (!b) return;
      $("img", lb).src = b.dataset.lb; $("img", lb).alt = b.getAttribute("aria-label") || ""; lb.showModal();
    });
    $(".x", lb).addEventListener("click", () => lb.close());
    lb.addEventListener("click", e => { if (e.target === lb) lb.close(); });
  }

  /* hero flight: plane follows the logo-swoosh path */
  const fp = $("#fp"), plane = $("#plane");
  if (fp && plane) {
    const len = fp.getTotalLength(), place = k => {
      const d = Math.min(len * k, len - 0.5), a = fp.getPointAtLength(d), b2 = fp.getPointAtLength(Math.min(d + 1, len));
      plane.setAttribute("transform", `translate(${a.x} ${a.y}) rotate(${Math.atan2(b2.y - a.y, b2.x - a.x) * 180 / Math.PI})`);
    };
    if (reduce) { fp.style.strokeDashoffset = 0; place(1); plane.setAttribute("opacity", 1); }
    else {
      const ease = x => 1 - Math.pow(1 - x, 3); let t0;
      const step = ts => { t0 ??= ts; const k = Math.min((ts - t0) / 3200, 1); place(ease(k)); if (k < 1) requestAnimationFrame(step); };
      setTimeout(() => { plane.setAttribute("opacity", 1); requestAnimationFrame(step); }, 500);
    }
  }

  /* year */
  $$("[data-year]").forEach(el => el.textContent = new Date().getFullYear());
})();
