(function () {
  "use strict";
  var WA = "917895541126";
  var root = document.documentElement;
  var body = document.body;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Header: solid after scroll, hide on scroll down */
  var hdr = $(".hdr"), lastY = 0, small = window.matchMedia("(max-width: 900px)");
  function onScroll() {
    var y = window.scrollY;
    if (hdr) hdr.classList.toggle("solid", y > 40);
    if (!body.classList.contains("menu-open")) {
      root.classList.toggle("hdr-hidden", !small.matches && y > 400 && y > lastY + 4);
      if (y < lastY - 4) root.classList.remove("hdr-hidden");
    }
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Drawer menu */
  var burger = $(".burger");
  function setMenu(open) {
    body.classList.toggle("menu-open", open);
    if (burger) burger.setAttribute("aria-expanded", open ? "true" : "false");
    var d = $(".drawer"); if (d) d.setAttribute("aria-hidden", open ? "false" : "true");
  }
  if (burger) burger.addEventListener("click", function () { setMenu(!body.classList.contains("menu-open")); });
  $$(".drawer a").forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });

  /* Visit-day pickers: next 21 days in Indian style */
  $$("select[data-days]").forEach(function (sel) {
    var d = new Date();
    for (var i = 1; i <= 21; i++) {
      d.setDate(d.getDate() + 1);
      var t = d.toLocaleDateString("en-IN", { weekday: "short", day: "numeric", month: "short" });
      var o = document.createElement("option"); o.value = t; o.textContent = t; sel.appendChild(o);
    }
  });

  /* Images deferred until they come into view (e.g. swipeable project cards) */
  (function () {
    var imgs = $$("img[data-src]").filter(function (im) { return !im.closest(".slide"); });
    function load(im) { if (im.dataset.srcset) im.srcset = im.dataset.srcset; im.src = im.dataset.src; delete im.dataset.src; delete im.dataset.srcset; }
    if (!("IntersectionObserver" in window)) { imgs.forEach(load); return; }
    var io = new IntersectionObserver(function (es) { es.forEach(function (en) { if (en.isIntersecting) { load(en.target); io.unobserve(en.target); } }); }, { rootMargin: "200px 200px" });
    imgs.forEach(function (im) { io.observe(im); });
  })();

  /* Hero slideshow */
  var slides = $$(".slide"), tabs = $$(".tab-h"), cur = 0, timer = null, hero = $(".hero");
  function show(i) {
    if (!slides.length) return;
    cur = (i + slides.length) % slides.length;
    slides.forEach(function (s, k) { s.classList.toggle("on", k === cur); });
    [cur, (cur + 1) % slides.length].forEach(function (k) { var im = slides[k].querySelector("img[data-src]"); if (im) { if (im.dataset.srcset) im.srcset = im.dataset.srcset; im.src = im.dataset.src; im.removeAttribute("data-src"); im.removeAttribute("data-srcset"); } });
    tabs.forEach(function (t, k) {
      t.classList.remove("on"); t.setAttribute("aria-selected", k === cur ? "true" : "false");
      if (k === cur) { void t.offsetWidth; t.classList.add("on"); }
    });
  }
  function play() { clearInterval(timer); if (!reduce && slides.length > 1) timer = setInterval(function () { show(cur + 1); }, 7000); }
  tabs.forEach(function (t, k) { t.addEventListener("click", function () { show(k); play(); }); });
  if (slides.length) { show(0); play(); }
  document.addEventListener("visibilitychange", function () { if (document.hidden) clearInterval(timer); else play(); });

  /* Reveal on scroll */
  var rvs = $$(".rv, .img-rv");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { if (e.target._rv) e.target._rv.classList.add("in"); if (!e.target._rv || e.target.classList.contains("rv")) e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -10% 0px", threshold: 0.05 });
    /* clipped images report no intersection, so watch their parent instead */
    rvs.forEach(function (el) { if (el.classList.contains("img-rv")) { el.parentElement._rv = el; io.observe(el.parentElement); } else io.observe(el); });
  } else { rvs.forEach(function (el) { el.classList.add("in"); }); }

  /* Counters */
  var counters = $$("[data-count]");
  function runCount(el) {
    var to = parseFloat(el.getAttribute("data-count")), dec = (el.getAttribute("data-count").split(".")[1] || "").length;
    var fmt = function (v) { return v.toLocaleString("en-IN", { minimumFractionDigits: dec, maximumFractionDigits: dec }); };
    if (reduce) { el.textContent = fmt(to); return; }
    var t0 = null, dur = 1600;
    function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / dur, 1); el.textContent = fmt(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }
  if ("IntersectionObserver" in window) {
    var co = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { runCount(e.target); co.unobserve(e.target); } }); }, { threshold: 0.5 });
    counters.forEach(function (c) { co.observe(c); });
  } else counters.forEach(runCount);

  /* Project filters */
  $$("[data-filters]").forEach(function (bar) {
    var grid = document.getElementById(bar.getAttribute("data-filters"));
    $$(".filter", bar).forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".filter", bar).forEach(function (x) { x.classList.toggle("on", x === b); x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        var f = b.getAttribute("data-f");
        $$(bar.getAttribute("data-card") || ".pcard", grid).forEach(function (c) { c.hidden = !(f === "all" || (" " + c.getAttribute("data-tags") + " ").indexOf(" " + f + " ") > -1); });
      });
    });
  });

  /* FAQ accordions */
  $$(".faq button").forEach(function (b) {
    b.addEventListener("click", function () {
      var item = b.closest(".faq"), open = !item.classList.contains("open");
      item.classList.toggle("open", open); b.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  /* Read more */
  $$(".more-btn").forEach(function (b) {
    var t = document.getElementById(b.getAttribute("aria-controls"));
    b.addEventListener("click", function () {
      var open = !t.classList.contains("open"); t.classList.toggle("open", open);
      b.setAttribute("aria-expanded", open ? "true" : "false");
      b.firstChild.textContent = open ? "Read less " : "Read more ";
    });
  });

  /* Sticky section tabs: scroll-spy */
  var tabLinks = $$(".tabsbar a");
  if (tabLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tabLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var spy = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          tabLinks.forEach(function (a) { a.classList.remove("on"); });
          var a = map[e.target.id]; if (a) { a.classList.add("on"); var st = a.parentNode; while (st && st.scrollWidth <= st.clientWidth) st = st.parentNode; if (st && st !== document.body) { var r1 = a.getBoundingClientRect(), r0 = st.getBoundingClientRect(); var x = st.scrollLeft + r1.left - r0.left - (st.clientWidth - r1.width) / 2; if (st.scrollTo) st.scrollTo({ left: x, behavior: reduce ? "auto" : "smooth" }); else st.scrollLeft = x; } }
        }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    Object.keys(map).forEach(function (id) { var s = document.getElementById(id); if (s) spy.observe(s); });
  }

  /* Lightbox */
  var lb = $(".lb"), lbImg = lb && $("img", lb), lbCap = lb && $(".lb-cap", lb), group = [], gi = 0, lastFocus = null;
  function lbShow(i) { gi = (i + group.length) % group.length; var a = group[gi]; lbImg.src = a.getAttribute("href"); lbImg.alt = a.getAttribute("data-cap") || ""; lbCap.textContent = (a.getAttribute("data-cap") || "") + "  ·  " + (gi + 1) + " / " + group.length; }
  function lbOpen(a) { lastFocus = document.activeElement; group = $$('[data-lb="' + a.getAttribute("data-lb") + '"]'); lbShow(group.indexOf(a)); lb.classList.add("open"); lb.setAttribute("aria-hidden", "false"); $(".x", lb).focus(); }
  function lbClose() { lb.classList.remove("open"); lb.setAttribute("aria-hidden", "true"); if (lastFocus) lastFocus.focus(); }
  if (lb) {
    $$("[data-lb]").forEach(function (a) { a.addEventListener("click", function (e) { e.preventDefault(); lbOpen(a); }); });
    $(".x", lb).addEventListener("click", lbClose);
    $(".lb-prev", lb).addEventListener("click", function () { lbShow(gi - 1); });
    $(".lb-next", lb).addEventListener("click", function () { lbShow(gi + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) lbClose(); });
  }

  /* Enquiry modal */
  var modal = $(".modal");
  function mOpen(project) {
    lastFocus = document.activeElement;
    if (project) { var s = $("select[name=project]", modal); if (s) s.value = project; }
    modal.classList.add("open"); modal.setAttribute("aria-hidden", "false");
    setTimeout(function () { var f = $("input", modal); if (f) f.focus(); }, 60);
  }
  function mClose() { modal.classList.remove("open"); modal.setAttribute("aria-hidden", "true"); if (lastFocus) lastFocus.focus(); }
  if (modal) {
    $$("[data-enquire]").forEach(function (b) { b.addEventListener("click", function (e) { e.preventDefault(); setMenu(false); mOpen(b.getAttribute("data-enquire")); }); });
    $(".x", modal).addEventListener("click", mClose);
    modal.addEventListener("click", function (e) { if (e.target === modal) mClose(); });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { if (lb && lb.classList.contains("open")) lbClose(); else if (modal && modal.classList.contains("open")) mClose(); else if (body.classList.contains("menu-open")) setMenu(false); }
    if (lb && lb.classList.contains("open")) { if (e.key === "ArrowRight") lbShow(gi + 1); if (e.key === "ArrowLeft") lbShow(gi - 1); }
  });

  /* Forms -> WhatsApp */
  var MAIL = "https://formsubmit.co/ajax/info@qasswabuildtech.com";
  function wa(lines) { window.open("https://wa.me/" + WA + "?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener"); }
  $$("form[data-enquiry]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (n) { var f = form.elements[n]; return f ? String(f.value || "").trim() : ""; };
      var err = $(".ferr", form);
      if (!v("name") || v("phone").replace(/\D/g, "").length < 10) {
        err.textContent = "Please enter your name and a valid 10-digit phone number.";
        (v("name") ? form.elements.phone : form.elements.name).focus(); return;
      }
      err.textContent = "";
      var L = ["Hello Qasswa Buildtech, I'd like to enquire.", "", "Name: " + v("name"), "Phone: " + v("phone")];
      if (v("project")) L.push("Project: " + v("project"));
      if (v("visit")) L.push("Preferred site visit: " + v("visit"));
      if (v("message")) L.push("Message: " + v("message"));
      if (v("_honey")) return;
      var btn = form.querySelector("button[type=submit]"), btnHtml = btn.innerHTML;
      btn.disabled = true; btn.textContent = "Sending…";
      var data = { name: v("name"), phone: v("phone"), project: v("project") || "Not chosen", visit_day: v("visit") || "Any day", message: v("message") || "-",
        page: location.href, _subject: "New enquiry: " + v("name") + (v("project") ? " (" + v("project") + ")" : ""), _template: "table", _captcha: "false" };
      function done(ok) {
        btn.disabled = false; btn.innerHTML = btnHtml;
        if (!ok) { err.textContent = "Couldn't send right now. Opening WhatsApp instead…"; wa(L); return; }
        var box = document.createElement("div"); box.className = "fok"; box.setAttribute("role", "status");
        box.innerHTML = "<b>Thank you, " + v("name").replace(/[<>&"]/g, "") + "!</b><p>Your enquiry has reached our team. We'll call you back soon on " + v("phone").replace(/[<>&"]/g, "") + ".</p>";
        var w = document.createElement("a"); w.className = "btn btn--wa btn--block"; w.href = "#"; w.textContent = "Also chat on WhatsApp";
        w.addEventListener("click", function (ev) { ev.preventDefault(); wa(L); });
        box.appendChild(w); form.reset(); form.appendChild(box);
        Array.prototype.forEach.call(form.children, function (c) { if (c !== box && c.tagName !== "H3" && !c.classList.contains("x")) c.style.display = "none"; });
      }
      var settled = false, finish = function (ok) { if (!settled) { settled = true; done(ok); } };
      var ctl = window.AbortController ? new AbortController() : null;
      setTimeout(function () { if (ctl) ctl.abort(); finish(false); }, 20000);
      fetch(MAIL, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data), signal: ctl ? ctl.signal : undefined })
        .then(function (r) { return r.json().then(function (j) { finish(r.ok && String(j.success) === "true"); }); })
        .catch(function () { finish(false); });
    });
  });
  var finder = $("form.finder");
  if (finder) finder.addEventListener("submit", function (e) {
    e.preventDefault();
    var p = finder.elements.project.value, t = finder.elements.type.value, d = finder.elements.visit.value;
    var L = ["Hello Qasswa Buildtech, I'm looking for a home in Aligarh.", ""];
    L.push("Project: " + p); L.push("Home type: " + t); if (d) L.push("Preferred site visit: " + d);
    L.push("", "Please share price, availability and visit timings.");
    wa(L);
  });

  /* EMI calculator */
  $$("[data-emi]").forEach(function (box) {
    var amt = $("[name=amt]", box), rate = $("[name=rate]", box), yrs = $("[name=yrs]", box);
    var inr = function (n) { return "₹" + Math.round(n).toLocaleString("en-IN"); };
    var lakh = function (n) { return n >= 1e7 ? "₹" + (n / 1e7).toFixed(2) + " Cr" : "₹" + (n / 1e5).toFixed(1) + " L"; };
    function fill(i) { var p = (i.value - i.min) / (i.max - i.min) * 100; i.style.setProperty("--p", p + "%"); }
    function calc() {
      var P = +amt.value, r = +rate.value / 1200, n = +yrs.value * 12;
      var emi = r ? P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1) : P / n;
      $("[data-o=amt]", box).textContent = lakh(P);
      $("[data-o=rate]", box).textContent = (+rate.value).toFixed(1) + "%";
      $("[data-o=yrs]", box).textContent = yrs.value + " yrs";
      $("[data-o=emi]", box).textContent = inr(emi);
      $("[data-o=int]", box).textContent = lakh(emi * n - P);
      $("[data-o=tot]", box).textContent = lakh(emi * n);
      [amt, rate, yrs].forEach(fill);
    }
    [amt, rate, yrs].forEach(function (i) { i.addEventListener("input", calc); });
    calc();
  });

  var y = $("#year"); if (y) y.textContent = new Date().getFullYear();
})();
