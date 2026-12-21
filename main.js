/* Emryq site settings: change these lines once the number and email are final. */
const EMRYQ = {
  whatsapp: "254187105760",          // international format, digits only (no +, no spaces)
  whatsappDisplay: "+254 187 105 760",
  email: "mwaieric@gmail.com",
  linkedin: "",                      // full LinkedIn page URL; the LinkedIn icon stays hidden until this is filled in
  // Web3Forms access key (free, from web3forms.com): every quote-form enquiry is also emailed to the address
  // the key was created with. Leave empty to turn email copies off. The key is safe to publish.
  web3formsKey: "bf17db37-9019-4681-aa9f-6f2b365f482c",
};

(function () {
  const waBase = "https://wa.me/" + EMRYQ.whatsapp;
  const greeting = "Hi Emryq, I'd like to talk about a website or marketing for my business.";

  document.querySelectorAll("[data-wa-link]").forEach((a) => {
    a.href = waBase + "?text=" + encodeURIComponent(a.getAttribute("data-wa-text") || greeting);
  });
  document.querySelectorAll("[data-wa-display]").forEach((el) => (el.textContent = EMRYQ.whatsappDisplay));
  document.querySelectorAll("[data-email-link]").forEach((a) => (a.href = "mailto:" + EMRYQ.email));
  document.querySelectorAll("[data-email-display]").forEach((el) => (el.textContent = EMRYQ.email));
  document.querySelectorAll("[data-linkedin]").forEach((a) => {
    if (EMRYQ.linkedin) { a.href = EMRYQ.linkedin; a.hidden = false; }
  });
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  const form = document.getElementById("quote-form");
  if (!form) return; // service pages have no quote form

  // Package links preselect the service in the quote form
  const service = document.getElementById("q-service");
  const pick = (want) => [...service.options].forEach((o) => { if (o.text === want) service.value = o.value; });
  const fromUrl = new URLSearchParams(location.search).get("service");
  if (fromUrl) pick(fromUrl);
  document.querySelectorAll("[data-pick]").forEach((a) => {
    a.addEventListener("click", () => pick(a.getAttribute("data-pick")));
  });

  const err = document.getElementById("q-error");
  const done = document.getElementById("q-done");
  const sent = document.getElementById("q-sent");

  // Emails a copy of the enquiry, so it isn't lost if the visitor never presses send in WhatsApp
  const emailCopy = (f) => {
    if (!EMRYQ.web3formsKey || f.botcheck) return;
    const data = {
      access_key: EMRYQ.web3formsKey,
      subject: "New enquiry: " + f.service + " for " + f.business,
      from_name: "Emryq website",
      Name: f.name,
      Business: f.business,
      Phone: f.phone,
      Service: f.service,
      Budget: f.budget,
      Message: f.message || "(none)",
      Page: location.href,
    };
    if (f.email) { data.email = f.email; data["Email"] = f.email; }
    fetch("https://api.web3forms.com/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(data),
      keepalive: true,
    })
      .then((r) => r.json())
      .then((r) => { if (r && r.success && sent) sent.hidden = false; })
      .catch(() => {});
  };

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const f = Object.fromEntries(new FormData(form).entries());
    const required = ["name", "business", "phone"];
    let ok = true;
    required.forEach((k) => {
      const input = form.elements[k];
      const bad = !String(f[k] || "").trim();
      input.setAttribute("aria-invalid", bad ? "true" : "false");
      if (bad) ok = false;
    });
    err.hidden = ok;
    if (!ok) return;

    const lines = [
      "Hi Emryq, I'd like a quote.",
      "",
      "Name: " + f.name,
      "Business: " + f.business,
      "Phone: " + f.phone,
      f.email ? "Email: " + f.email : null,
      "Service: " + f.service,
      "Budget: " + f.budget,
      f.message ? "\n" + f.message : null,
    ].filter((l) => l !== null);
    const text = lines.join("\n");

    const waHref = waBase + "?text=" + encodeURIComponent(text);
    const mailHref = "mailto:" + EMRYQ.email +
      "?subject=" + encodeURIComponent("Quote request: " + f.business) +
      "&body=" + encodeURIComponent(text);

    document.getElementById("q-wa").href = waHref;
    document.getElementById("q-mail").href = mailHref;
    done.hidden = false;
    emailCopy(f);
    window.open(waHref, "_blank", "noopener");
  });
})();

/* Services carousel: slides one card at a time, loops, pauses while the visitor is using it */
(function () {
  const root = document.getElementById("services-carousel");
  if (!root) return;
  const track = root.querySelector(".carousel-track");
  const cards = [...track.children];
  const bar = root.querySelector(".carousel-progress span");
  const filters = [...root.querySelectorAll("[data-jump]")];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const DELAY = 4500;
  let timer = null;
  let pausedUntil = 0;
  let hovering = false;

  const step = () => (cards[1] ? cards[1].offsetLeft - cards[0].offsetLeft : track.clientWidth);
  const atEnd = () => track.scrollLeft + track.clientWidth >= track.scrollWidth - 4;
  const go = (dir) => {
    if (dir > 0 && atEnd()) track.scrollTo({ left: 0 });
    else if (dir < 0 && track.scrollLeft <= 4) track.scrollTo({ left: track.scrollWidth });
    else track.scrollBy({ left: dir * step() });
  };

  const update = () => {
    const max = track.scrollWidth - track.clientWidth;
    const visible = track.clientWidth / track.scrollWidth;
    const pos = max > 0 ? track.scrollLeft / max : 0;
    bar.style.width = Math.min(100, (visible + pos * (1 - visible)) * 100) + "%";
    const first = cards.find((c) => c.offsetLeft >= track.scrollLeft - 10) || cards[0];
    filters.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.jump === first.dataset.group)));
  };

  const tick = () => {
    if (hovering || Date.now() < pausedUntil || document.hidden) return;
    go(1);
  };
  const pause = (ms) => { pausedUntil = Date.now() + ms; };

  root.querySelectorAll(".carousel-btn").forEach((b) =>
    b.addEventListener("click", () => { pause(10000); go(Number(b.dataset.dir)); })
  );
  filters.forEach((b) =>
    b.addEventListener("click", () => {
      pause(10000);
      const target = cards.find((c) => c.dataset.group === b.dataset.jump);
      if (target) track.scrollTo({ left: target.offsetLeft });
    })
  );
  root.addEventListener("mouseenter", () => (hovering = true));
  root.addEventListener("mouseleave", () => (hovering = false));
  root.addEventListener("focusin", () => pause(15000));
  track.addEventListener("touchstart", () => pause(10000), { passive: true });
  track.addEventListener("wheel", (e) => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) pause(10000); }, { passive: true });
  track.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
  });
  track.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();

  if (!reduceMotion) timer = setInterval(tick, DELAY);
})();

/* Logo goes back to the very top of the page */
document.querySelectorAll('a.brand[href="#top"]').forEach((a) =>
  a.addEventListener("click", (e) => {
    e.preventDefault();
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    if (location.hash) history.replaceState(null, "", location.pathname + location.search);
  })
);

/* Case studies: horizontal slider with arrows, keys and progress, plus a parallax background */
(function () {
  const section = document.getElementById("work");
  const track = document.getElementById("work-track");
  if (!section || !track) return;
  const cards = [...track.children];
  const bar = section.querySelector(".work-progress span");
  const step = () => (cards[1] ? cards[1].offsetLeft - cards[0].offsetLeft : track.clientWidth);
  const go = (dir) => {
    const max = track.scrollWidth - track.clientWidth;
    if (dir > 0 && track.scrollLeft >= max - 4) track.scrollTo({ left: 0 });
    else if (dir < 0 && track.scrollLeft <= 4) track.scrollTo({ left: max });
    else track.scrollBy({ left: dir * step() });
  };
  section.querySelectorAll("[data-work-dir]").forEach((b) => b.addEventListener("click", () => go(Number(b.dataset.workDir))));
  track.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") { e.preventDefault(); go(1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); go(-1); }
  });
  const update = () => {
    if (!bar) return;
    const max = track.scrollWidth - track.clientWidth;
    const visible = track.clientWidth / track.scrollWidth;
    const pos = max > 0 ? track.scrollLeft / max : 0;
    bar.style.width = Math.min(100, (visible + pos * (1 - visible)) * 100) + "%";
  };
  track.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();

})();

/* Parallax: swirl layers in featured bands, and photos that drift inside their frames */
(function () {
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const items = [];
  document.querySelectorAll(".work-layer").forEach((el) => items.push({ el, box: el.closest("section"), speed: Number(el.dataset.speed), base: "" }));
  document.querySelectorAll("[data-parallax-img]").forEach((el) => {
    const scale = el.closest(".city-band") ? " scale(1.22)" : " scale(1.15)";
    items.push({ el, box: el.parentElement, speed: Number(el.dataset.parallaxImg), base: scale });
  });
  if (!items.length) return;
  let ticking = false;
  const run = () => {
    ticking = false;
    const vh = window.innerHeight;
    items.forEach((it) => {
      const r = it.box.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      const offset = r.top + r.height / 2 - vh / 2;
      it.el.style.transform = "translate3d(0," + (offset * it.speed).toFixed(1) + "px,0)" + it.base;
    });
  };
  const req = () => { if (!ticking) { ticking = true; requestAnimationFrame(run); } };
  window.addEventListener("scroll", req, { passive: true });
  window.addEventListener("resize", req);
  run();
})();

/* Reveal step cards as they scroll into view */
(function () {
  const els = [...document.querySelectorAll(".reveal")];
  if (!els.length) return;
  els.forEach((el, i) => el.style.setProperty("--d", (i % 5) * 0.08 + "s"));
  if (!("IntersectionObserver" in window)) { els.forEach((el) => el.classList.add("is-in")); return; }
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } });
  }, { threshold: 0.2 });
  els.forEach((el) => io.observe(el));
})();
