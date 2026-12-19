/* Ask iTravel - a simple on-site assistant grounded in the site's own data (assets/js/data.js).
   No external AI service: it matches the question to known topics and hands off to WhatsApp. */
(() => {
  const IT = window.IT; if (!IT) return;
  const money = n => "US$" + n.toLocaleString("en-US");
  const wa = (num, t) => `https://wa.me/${num}?text=${encodeURIComponent(t)}`;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const norm = s => s.toLowerCase().normalize("NFKD").replace(/[^\w\s$]/g, " ");
  const alias = { dubai: ["dubai", "uae", "emirates"], thailand: ["thailand", "phuket", "bangkok"], zanzibar: ["zanzibar", "tanzania"], malaysia: ["malaysia", "kuala", "lumpur", "kl"], bali: ["bali", "indonesia"], mauritius: ["mauritius"], capetown: ["cape town", "capetown", "south africa"], hongkong: ["hong kong", "hongkong", "disneyland", "macau", "disney"], seychelles: ["seychelles"], japan: ["japan", "tokyo", "fuji"], egypt: ["egypt", "cairo", "luxor", "hurghada", "pyramid"], singapore: ["singapore"], doha: ["doha", "qatar"], srilanka: ["sri lanka", "srilanka", "colombo"], vietnam: ["vietnam", "hanoi", "ha long", "halong"], "doha-maldives": ["maldives", "doha maldives", "combo"] };
  const has = (q, words) => words.some(w => new RegExp(`(^|\\s)${w}(\\s|$)`).test(q));
  const findPkgs = q => IT.packages.filter(p => (alias[p.id] || []).some(a => q.includes(" " + a + " ")));
  const pkgLine = p => `<li><b>${esc(p.name)}</b> · ${p.nights ? p.nights + " nights · " : ""}${"★".repeat(p.stars)} · from <b>${money(p.price)}</b> pp <a href="/holidays/?dest=${p.id}#packages">View</a></li>`;
  const NOTE = `<p class="ac-note">Prices are per person and include flights, visa and breakfast. Our team confirms final pricing for your dates.</p>`;

  function answer(raw) {
    const q = " " + norm(raw) + " ";
    const pk = findPkgs(q);
    const budget = (q.match(/\$?\s?(\d[\d,]{2,})/) || [])[1];
    // greetings
    if (/^\s*(hi|hello|hey|good (morning|afternoon|evening)|mhoro|makadii|sawubona)\b/.test(norm(raw)) && raw.length < 30)
      return { html: `<p>Hi! How can we help you today?</p>`, welcome: true, chips: ["Show me all packages", "Cheapest holidays", "iTravel Club journeys", "Education tours for schools & universities"] };
    // education tours
    if (has(q, ["school", "schools", "university", "universities", "student", "students", "education", "educational", "learners", "learner", "university", "stem", "teacher", "excursion"])) {
      const c = IT.edu.find(c => q.includes(norm(c.country).split(",")[0].trim().split(" ")[0]));
      if (c) return { html: `<p><b>${esc(c.country)}</b><br>${esc(c.theme)}.</p><ul>${c.points.map(x => `<li>${esc(x)}</li>`).join("")}</ul><p>Travel dates are arranged around each school's calendar, and pricing is quoted per school.</p>`, wa: ["club", `Hi iTravel Club! I'd like a quote for an educational tour to ${c.country} for our school.`], chips: ["How do education tours work?", "Partnership options", "Is it safe?"] };
      if (has(q, ["safe", "safety", "supervised", "insurance"]))
        return { html: `<p>Student welfare comes first:</p><ul><li>Vetted international partners and venues</li><li>Experienced tour leaders plus school supervision</li><li>Comprehensive travel insurance</li><li>24/7 on-tour support</li><li>Parent consent and pre-departure briefings</li></ul>`, chips: ["Education destinations", "Partnership options"], link: ["/education/#partner", "Plan a school tour"] };
      if (has(q, ["partnership", "partner", "options", "model", "models"]))
        return { html: `<p>Three ways schools can work with us:</p><ul><li><b>Dedicated school tour</b>: built only for your school</li><li><b>Collaborative departures</b>: join a shared tour on our 2027 calendar</li><li><b>Annual global learning plan</b>: a multi-year partnership</li></ul>`, link: ["/education/#partner", "Send a school enquiry"], chips: ["Education destinations", "Is it safe?"] };
      if (has(q, ["how", "work", "works", "process", "steps"]))
        return { html: `<p>Five steps: <b>plan together</b> → <b>customise the programme</b> → <b>prepare & onboard</b> students → <b>travel & experience</b> → <b>reflect & showcase</b> back at school.</p>`, link: ["/education/", "See Education Tours"], chips: ["Education destinations", "Partnership options"] };
      return { html: `<p>We run educational tours for schools, universities and institutions to destinations like Singapore, Japan, France, Italy, Germany and the UK. Dates and pricing are planned with each school.</p>`, link: ["/education/#partner", "Plan a school tour"], chips: ["How do education tours work?", "Is it safe?", "Partnership options"] };
    }
    // corporate
    if (has(q, ["corporate", "retreat", "retreats", "team", "teams", "company", "staff", "offsite", "conference", "incentive", "teambuilding"]))
      return { html: `<p><b>Corporate Retreats</b> by iTravel: team getaways, leadership retreats, staff incentive trips and conference travel, planned end to end.</p><p>We handle flights, venues, accommodation and activities, tailored to your group size, goals and budget.</p>`, link: ["/corporate/", "iTravel Corporate"], wa: ["holidays", "Hi iTravel! I'd like to plan a corporate retreat for our team."] };
    // club
    if (has(q, ["club", "join", "member", "membership", "group", "groups", "journey", "journeys", "cruise", "2027", "merch", "shirt", "shirts", "tshirt", "t shirt"])) {
      if (has(q, ["merch", "shirt", "shirts", "tshirt", "t shirt"]))
        return { html: `<p>The iTravel Club T-shirt collection has 12 travel personalities, including Sassy Jetsetter, Road Trip Rebel, Last Minute Legend, The Foodie, Safari Soul, Budget Boss, The Island Lover, History Hunter and the "We Be Trippin\'" boarding-pass tee.</p>`, link: ["/club/#shirts", "See the collection"], wa: ["club", "Hi iTravel Club! I'd like to ask about the T-shirts - sizes and availability."] };
      const j = IT.journeys2027.find(j => q.includes(norm(j.name).split(" ")[0]));
      if (j) return { html: `<p><b>${esc(j.name)}</b>, iTravel Club small-group journey<br>${esc(j.dates)} · ${j.nights} nights<br>${esc(j.tag)}.</p><p>Spaces are limited. Reserve your interest and the team will send the itinerary and pricing.</p>`, wa: ["club", `Hi iTravel Club! I'd like to reserve interest in the ${j.name} journey (${j.dates}).`], chips: ["All 2027 journeys", "How do I join the club?"] };
      if (has(q, ["join", "member", "membership", "how"]))
        return { html: `<p>iTravel Club is a travel lifestyle community for luxury small-group journeys. Members get early access to new journeys and deals, travel updates and exclusive merchandise.</p><p>Joining is free. Just send us your details.</p>`, link: ["/club/#join", "Join the Club"], chips: ["All 2027 journeys"] };
      return { html: `<p>iTravel Club runs luxury small-group journeys, including Dubai, Thailand, Zanzibar, Bali, a Europe cruise and Japan in 2027.</p>`, link: ["/club/", "Explore the Club"], chips: ["How do I join the club?", "Tell me about the Europe cruise"] };
    }
    if (has(q, ["visa", "visas", "passport"]))
      return { html: `${pk[0] ? `<p><b>${esc(pk[0].name)}</b>: visa is included in the package (from ${money(pk[0].price)} pp).</p>` : ""}<p>Visa is included in our holiday packages, and our team guides you through the paperwork. Requirements depend on your passport and destination, so tell us where you're going and we'll advise.</p>`, wa: ["holidays", "Hi iTravel! I have a question about visa requirements for my trip."] };
    // specific destinations
    if (pk.length) {
      const p = pk[0];
      const j = IT.journeys2027.find(j => norm(j.name).includes(p.id.slice(0, 4)) || norm(p.name).includes(norm(j.name)));
      return { html: `<p><b>${esc(p.name)}</b>: ${p.nights ? p.nights + " nights, " : ""}from <b>${money(p.price)}</b> per person, with flights, visa and breakfast included. Pay in installments available.</p>`, wa: ["holidays", `Hi iTravel! I'm interested in the ${p.name} package (from ${money(p.price)} pp). Please send me details.`], chips: ["What's included?", "Cheapest holidays", "Show me all packages"] };
    }
    // budget
    if (budget || has(q, ["cheap", "cheapest", "budget", "affordable", "under", "price", "prices", "cost", "costs", "how much"])) {
      const cap = budget ? +budget.replace(/,/g, "") : null;
      let list = [...IT.packages].sort((a, b) => a.price - b.price);
      if (cap) list = list.filter(p => p.price <= cap);
      if (!list.length) return { html: `<p>None of our packaged trips start under ${money(cap)} per person. The lowest is <b>Zanzibar from US$1,200</b>. We can also tailor something to your budget.</p>`, wa: ["holidays", `Hi iTravel! I have a budget of about ${money(cap)} per person. What can you suggest?`] };
      return { html: `<p>${cap ? `Packages from ${money(cap)} pp or less:` : "Our most affordable packages:"}</p><ul>${list.slice(0, 5).map(pkgLine).join("")}</ul>`, link: ["/holidays/", "See all packages"], chips: ["What's included?", "Beach holidays", "Family holidays"] };
    }
    if (has(q, ["included", "include", "includes", "inclusive", "breakfast", "flight", "flights", "hotel"]))
      return { html: `<p>Our holiday packages include:</p><ul><li>Return flights</li><li>Visa</li><li>Hotel stay (4★ or 5★ depending on the package)</li><li>Daily breakfast</li></ul><p>Transfers, tours and upgrades can be added to your quote.</p>`, chips: ["Cheapest holidays", "Show me all packages"] };
    if (has(q, ["beach", "beaches", "island", "islands", "honeymoon", "couple", "couples", "romantic", "family", "kids", "children", "city", "culture"])) {
      const style = has(q, ["family", "kids", "children"]) ? "Family" : has(q, ["honeymoon", "couple", "couples", "romantic"]) ? "Couples" : has(q, ["city"]) ? "City break" : has(q, ["culture"]) ? "Culture" : "Beach & island";
      const list = IT.packages.filter(p => p.styles.includes(style));
      return { html: `<p>Great picks for <b>${style.toLowerCase()}</b> trips:</p><ul>${list.slice(0, 4).map(pkgLine).join("")}</ul>`, link: [`/holidays/?style=${encodeURIComponent(style)}#packages`, `See ${style.toLowerCase()} packages`] };
    }
    if (has(q, ["pay", "payment", "payments", "deposit", "instalment", "instalments", "installment", "installments", "ecocash", "plan", "layby", "lay", "lay-by"]))
      return { html: `<p><b>Pay in installments.</b> Our holiday packages can be paid in easy installments, so you can book now and pay over time before you travel.</p><p>Our consultants will set up the installment plan with your quote.</p>`, link: ["/holidays/#layby", "How installments work"], wa: ["holidays", "Hi iTravel! I'd like to book a holiday and pay in installments. Please send me the options."] };
    if (has(q, ["contact", "call", "phone", "number", "email", "where", "office", "location", "address", "talk", "human", "agent", "consultant", "whatsapp"]))
      return { html: `<p>Talk to the team:</p><ul><li>WhatsApp: 0720 030 199</li><li>Calls: <a href="tel:+263772547877">+263 77 254 7877</a></li><li>Facebook: <a href="https://www.facebook.com/share/1HFRSdkbss/" target="_blank" rel="noopener">iTravel Holidays</a></li><li>Email: <a href="mailto:info@itravel.co.zw">info@itravel.co.zw</a></li><li>Based in Harare, Zimbabwe</li></ul>`, wa: ["holidays", "Hi iTravel! I'd like to speak to a consultant."] };
    if (has(q, ["all", "packages", "destinations", "holidays", "holiday", "trips", "trip", "where can"]))
      return { html: `<p>Some of our ${IT.packages.length} holiday packages:</p><ul>${IT.packages.slice(0,5).map(pkgLine).join("")}</ul>`, link: ["/holidays/", "Browse packages"] };
    return { html: `<p>Our team can help with that. Tap below to chat with us on WhatsApp.</p>`, wa: ["holidays", `Hi iTravel! I have a question: ${raw}`], chips: ["Show me all packages", "Cheapest holidays", "iTravel Club journeys", "Education tours for schools & universities"] };
  }

  /* UI */
  const ICON = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>';
  const WAI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>';
  const root = document.createElement("div");
  root.className = "ac";
  root.innerHTML = `
    <button class="ac-launch" aria-expanded="false" aria-controls="ac-panel"><span class="ac-dot">${ICON}</span><span class="ac-lbl">Ask iTravel</span></button>
    <section class="ac-panel" id="ac-panel" role="dialog" aria-label="Ask iTravel assistant" hidden>
      <header class="ac-hd"><div><b>Ask iTravel</b></div>
        <div class="ac-tools"><button class="ac-x" type="button" aria-label="Close assistant">×</button></div></header>
      <div class="ac-log" aria-live="polite"></div>
      <form class="ac-form"><label class="sr" for="ac-in">Ask a question</label><input id="ac-in" autocomplete="off" placeholder="Type your question…" maxlength="200"><button type="submit" aria-label="Send">${ICON}</button></form>
      
    </section>`;
  document.body.appendChild(root);
  const launch = root.querySelector(".ac-launch"), panel = root.querySelector(".ac-panel"), log = root.querySelector(".ac-log"), form = root.querySelector(".ac-form"), input = root.querySelector("#ac-in");
  const START = ["Holiday packages", "Pay in installments", "School & university tours", "Talk to us"];

  const bot = r => {
    const el = document.createElement("div"); el.className = "ac-msg bot";
    el.innerHTML = r.html +
      (r.link || r.wa ? `<div class="ac-acts">${r.link && !r.wa ? `<a class="ac-btn" href="${r.link[0]}">${esc(r.link[1])} →</a>` : ""}${r.wa ? `<a class="ac-btn wa" href="${wa(IT.wa[r.wa[0]], r.wa[1])}" target="_blank" rel="noopener">${WAI}Continue on WhatsApp</a>` : ""}</div>` : "") +
      (r.chips && r.welcome ? `<div class="ac-chips">${r.chips.map(c => `<button type="button">${esc(c)}</button>`).join("")}</div>` : "");
    log.appendChild(el); log.scrollTop = log.scrollHeight;
  };
  const user = t => { const el = document.createElement("div"); el.className = "ac-msg me"; el.textContent = t; log.appendChild(el); };
  const ask = t => {
    t = t.trim(); if (!t) return; user(t);
    const typing = document.createElement("div"); typing.className = "ac-msg bot typing"; typing.innerHTML = "<i></i><i></i><i></i>"; log.appendChild(typing); log.scrollTop = log.scrollHeight;
    setTimeout(() => { typing.remove(); bot(answer(t)); }, 450);
  };
  const welcome = () => { log.innerHTML = ""; bot({ html: `<p>Hi! How can we help you today?</p>`, chips: START, welcome: true }); };
  const open = v => { panel.hidden = !v; launch.setAttribute("aria-expanded", v); root.classList.toggle("open", v); if (v) { if (!log.children.length) welcome(); setTimeout(() => input.focus(), 50); } };
  launch.addEventListener("click", () => open(panel.hidden));
  root.querySelector(".ac-x").addEventListener("click", () => { open(false); launch.focus(); });
  log.addEventListener("click", e => { const b = e.target.closest(".ac-chips button"); if (b) ask(b.textContent === "Talk to us" ? "contact" : b.textContent); });
  form.addEventListener("submit", e => { e.preventDefault(); ask(input.value); input.value = ""; });
  addEventListener("keydown", e => { if (e.key === "Escape" && !panel.hidden) open(false); });
  window.ITChat = { answer, open };
})();
