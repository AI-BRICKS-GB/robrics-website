// robrics.ai: phone menu, back to top, gentle reveal, and the contact form. Every page works without this file.
(function () {
  var root = document.documentElement;
  root.classList.remove("no-js");
  root.classList.add("js");

  // Phone menu
  var btn = document.querySelector(".menu-btn");
  var menu = document.getElementById("mobile-menu");
  if (btn && menu) {
    var setOpen = function (open) {
      menu.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    };
    btn.addEventListener("click", function () { setOpen(!menu.classList.contains("open")); });
    menu.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.classList.contains("open")) { setOpen(false); btn.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (menu.classList.contains("open") && !menu.contains(e.target) && !btn.contains(e.target)) setOpen(false);
    });
  }

  // Floating back-to-top button, shown once the reader has scrolled down
  var floatTop = document.querySelector(".to-top-float");
  if (floatTop) {
    var onScroll = function () { floatTop.classList.toggle("show", window.scrollY > 700); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Sections rise in as they come into view (skipped when the reader prefers less motion)
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var reveals = document.querySelectorAll(".reveal");
  if (reveals.length) {
    if (reduce || !("IntersectionObserver" in window)) {
      reveals.forEach(function (el) { el.classList.remove("reveal"); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
        });
      }, { rootMargin: "0px 0px -8% 0px" });
      reveals.forEach(function (el) { io.observe(el); });
    }
  }

  // Contact form
  var form = document.getElementById("contact-form");
  if (!form) return;

  // A link such as /contact/?topic=agents picks a topic
  var topic = new URLSearchParams(window.location.search).get("topic");
  if (topic) {
    var pick = form.querySelector('input[name="topic"][data-key="' + topic.replace(/[^a-z-]/g, "") + '"]');
    if (pick) pick.checked = true;
  }

  var alertBox = document.getElementById("form-alert");
  var thanks = document.getElementById("form-thanks");
  var sendBtn = form.querySelector('button[type="submit"]');
  var emailRe = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
  var checks = [
    ["name", "your name", function (v) { return v.trim() !== ""; }],
    ["email", "a valid work email", function (v) { return emailRe.test(v.trim()); }],
    ["organisation", "your organisation", function (v) { return v.trim() !== ""; }],
    ["country", "your country", function (v) { return v !== ""; }],
    ["sector", "your sector", function (v) { return v !== ""; }]
  ];

  var showAlert = function (text) {
    alertBox.textContent = text;
    alertBox.hidden = false;
    alertBox.focus();
  };

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var missing = [];
    var first = null;
    checks.forEach(function (c) {
      var el = form.elements[c[0]];
      var ok = c[2](el.value);
      el.setAttribute("aria-invalid", ok ? "false" : "true");
      if (!ok) { missing.push(c[1]); if (!first) first = el; }
    });
    var consent = form.elements.consent;
    if (!consent.checked) { missing.push("a tick in the consent box"); if (!first) first = consent; }
    if (missing.length) {
      showAlert("Please add " + missing.join(", ") + ".");
      return;
    }
    alertBox.hidden = true;
    sendBtn.disabled = true;
    sendBtn.textContent = "Sending…";

    fetch(form.action, {
      method: "POST",
      body: new FormData(form),
      headers: { "Accept": "application/json" }
    }).then(function (res) {
      return res.json().catch(function () { return {}; }).then(function (body) { return { ok: res.ok, body: body }; });
    }).then(function (r) {
      if (r.ok && r.body.ok) {
        form.hidden = true;
        thanks.hidden = false;
        thanks.focus({ preventScroll: true });
        thanks.scrollIntoView({ block: "center", behavior: reduce ? "auto" : "smooth" });
      } else {
        showAlert(r.body.error || "Your message could not be sent. Please try again in a few minutes.");
      }
    }).catch(function () {
      showAlert("Your message could not be sent. Check your connection and try again.");
    }).then(function () {
      sendBtn.disabled = false;
      sendBtn.textContent = "Send";
    });
  });

  var again = document.getElementById("send-another");
  if (again) {
    again.addEventListener("click", function () {
      form.reset();
      thanks.hidden = true;
      form.hidden = false;
      form.elements.name.focus();
    });
  }
})();
