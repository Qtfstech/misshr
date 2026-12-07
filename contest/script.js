/* ==========================================================================
   I Love HR — National HR Excellence Pageant 2027
   Interactions: header, menu, reveal, nav state, countdown, registration form
   ========================================================================== */
(function () {
  "use strict";

  const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const body = document.body;
  const header = document.getElementById("siteHeader");
  const topbar = document.getElementById("topbar");
  const navToggle = document.getElementById("navToggle");
  const mobileMenu = document.getElementById("mobileMenu");
  const toTop = document.getElementById("toTop");
  const progress = document.getElementById("scrollProgress");

  /* ---------------- Header / scroll state ---------------- */
  let ticking = false;

  function onScroll() {
    const y = window.scrollY || window.pageYOffset;

    body.classList.toggle("is-scrolled", y > 24);

    if (progress) {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const pct = docHeight > 0 ? Math.min(1, y / docHeight) : 0;
      progress.style.width = (pct * 100).toFixed(2) + "%";
    }

    if (toTop) toTop.classList.toggle("is-visible", y > 760);

    ticking = false;
  }

  window.addEventListener(
    "scroll",
    function () {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(onScroll);
      }
    },
    { passive: true }
  );
  onScroll();

  /* ---------------- Mobile menu ---------------- */
  function setMenu(open) {
    if (!header || !navToggle) return;
    header.classList.toggle("menu-open", open);
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    body.classList.toggle("menu-locked", open);
  }

  if (navToggle) {
    navToggle.addEventListener("click", function () {
      setMenu(!header.classList.contains("menu-open"));
    });
  }

  if (mobileMenu) {
    mobileMenu.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenu(false);
    });
  }

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && header && header.classList.contains("menu-open")) {
      setMenu(false);
      if (navToggle) navToggle.focus();
    }
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 1080 && header && header.classList.contains("menu-open")) {
      setMenu(false);
    }
  });

  /* ---------------- Active nav link ---------------- */
  const navLinks = Array.prototype.slice.call(
    document.querySelectorAll('.nav a[href^="#"], .footer__nav a[href^="#"]')
  );
  const sectionIds = ["about", "objectives", "journey", "levels", "judging", "rewards", "benefits", "eligibility", "register"];
  const sections = sectionIds
    .map(function (id) {
      return document.getElementById(id);
    })
    .filter(Boolean);

  if ("IntersectionObserver" in window && sections.length) {
    const navObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          const id = entry.target.id;
          navLinks.forEach(function (link) {
            const matches = link.getAttribute("href") === "#" + id;
            link.classList.toggle("active", matches);
            if (matches) link.setAttribute("aria-current", "location");
            else link.removeAttribute("aria-current");
          });
        });
      },
      { rootMargin: "-42% 0px -52% 0px", threshold: 0 }
    );
    sections.forEach(function (section) {
      navObserver.observe(section);
    });
  }

  /* ---------------- Reveal on scroll ---------------- */
  const revealItems = Array.prototype.slice.call(document.querySelectorAll(".reveal"));

  // Stagger items that share a parent for a graceful cascade.
  const grouped = new Map();
  revealItems.forEach(function (el) {
    const parent = el.parentElement;
    if (!parent) return;
    if (!grouped.has(parent)) grouped.set(parent, 0);
    const index = grouped.get(parent);
    el.style.setProperty("--d", String(Math.min(index, 7)));
    grouped.set(parent, index + 1);
  });

  if (prefersReducedMotion || !("IntersectionObserver" in window)) {
    revealItems.forEach(function (el) {
      el.classList.add("is-in");
    });
  } else {
    const revealObserver = new IntersectionObserver(
      function (entries, observer) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-in");
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.12 }
    );
    revealItems.forEach(function (el) {
      revealObserver.observe(el);
    });
  }

  /* ---------------- Crown sparkles ---------------- */
  if (!prefersReducedMotion) {
    var sparkleHosts = document.querySelectorAll(".crown-wrap, .reward-crown-img");
    var sparkleSizes = ["sparkle--s", "sparkle--m", "sparkle--l"];
    function spawnSparkle(host) {
      var s = document.createElement("span");
      s.className = "sparkle " + sparkleSizes[Math.floor(Math.random() * sparkleSizes.length)];
      s.style.left = (15 + Math.random() * 70) + "%";
      s.style.top = (Math.random() * 70) + "%";
      s.style.animation = "sparklePop 1.4s ease-out forwards";
      var parent = host.classList.contains("reward-crown-img") ? host.parentElement : host;
      if (!parent) return;
      if (getComputedStyle(parent).position === "static") parent.style.position = "relative";
      parent.appendChild(s);
      s.addEventListener("animationend", function () { s.remove(); });
    }
    sparkleHosts.forEach(function (host, i) {
      setTimeout(function () {
        spawnSparkle(host);
        setInterval(function () { spawnSparkle(host); }, 1600 + Math.random() * 1400);
      }, i * 450);
    });
  }

  /* ---------------- Countdown ---------------- */
  const countdown = document.getElementById("countdown");
  if (countdown) {
    const deadline = new Date(countdown.getAttribute("data-deadline") || "2027-01-15T23:59:59+05:30").getTime();
    const units = {
      days: countdown.querySelector('[data-unit="days"]'),
      hours: countdown.querySelector('[data-unit="hours"]'),
      minutes: countdown.querySelector('[data-unit="minutes"]'),
      seconds: countdown.querySelector('[data-unit="seconds"]')
    };
    const label = countdown.querySelector(".countdown__label");
    let timerId = null;

    function pad(n) {
      return String(n).padStart(2, "0");
    }

    function updateCountdown() {
      const diff = deadline - Date.now();

      if (diff <= 0) {
        countdown.classList.add("is-closed");
        if (label) label.textContent = "Applications for the 2027 pageant are now closed";
        if (timerId) window.clearInterval(timerId);
        return;
      }

      const days = Math.floor(diff / 86400000);
      const hours = Math.floor((diff % 86400000) / 3600000);
      const minutes = Math.floor((diff % 3600000) / 60000);
      const seconds = Math.floor((diff % 60000) / 1000);

      if (units.days) units.days.textContent = pad(days);
      if (units.hours) units.hours.textContent = pad(hours);
      if (units.minutes) units.minutes.textContent = pad(minutes);
      if (units.seconds) units.seconds.textContent = pad(seconds);
    }

    updateCountdown();
    timerId = window.setInterval(updateCountdown, 1000);
  }

  /* ---------------- Back to top ---------------- */
  if (toTop) {
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: prefersReducedMotion ? "auto" : "smooth" });
    });
  }

  /* ---------------- Registration form ---------------- */
  const form = document.getElementById("regForm");
  const successPanel = document.getElementById("formSuccess");

  if (form && successPanel) {
    const fields = {
      fullName: document.getElementById("fullName"),
      email: document.getElementById("email"),
      phone: document.getElementById("phone"),
      city: document.getElementById("city"),
      category: document.getElementById("category"),
      organisation: document.getElementById("organisation"),
      designation: document.getElementById("designation"),
      linkedin: document.getElementById("linkedin"),
      consent: document.getElementById("consent")
    };

    function errorEl(name) {
      return form.querySelector('[data-error-for="' + name + '"]');
    }

    function setError(name, message) {
      const input = fields[name];
      const error = errorEl(name);
      if (!input) return;
      const field = input.closest(".field") || input.closest(".consent");
      if (field) field.classList.toggle("has-error", Boolean(message));
      if (error) {
        error.textContent = message || "";
        error.classList.toggle("is-shown", Boolean(message));
      }
      if (message) input.setAttribute("aria-invalid", "true");
      else input.removeAttribute("aria-invalid");
    }

    function clearError(name) {
      setError(name, "");
    }

    function isEmail(value) {
      return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value);
    }

    function isPhone(value) {
      const digits = value.replace(/[^\d]/g, "");
      return digits.length >= 10 && digits.length <= 13;
    }

    function validUrl(value) {
      try {
        const url = new URL(value);
        return url.protocol === "http:" || url.protocol === "https:";
      } catch (err) {
        return false;
      }
    }

    function validateField(name) {
      const input = fields[name];
      if (!input) return true;
      const value = (input.value || "").trim();

      switch (name) {
        case "fullName":
          if (value.length < 2) {
            setError(name, "Please enter your full name.");
            return false;
          }
          break;
        case "email":
          if (!isEmail(value)) {
            setError(name, "Please enter a valid email address.");
            return false;
          }
          break;
        case "phone":
          if (!isPhone(value)) {
            setError(name, "Please enter a valid mobile number (10 digits).");
            return false;
          }
          break;
        case "city":
          if (value.length < 2) {
            setError(name, "Please enter your city.");
            return false;
          }
          break;
        case "category":
          if (!value) {
            setError(name, "Please select your age category.");
            return false;
          }
          break;
        case "organisation":
          if (value.length < 2) {
            setError(name, "Please enter your organisation.");
            return false;
          }
          break;
        case "designation":
          if (value.length < 2) {
            setError(name, "Please enter your designation.");
            return false;
          }
          break;
        case "linkedin":
          if (value && !validUrl(value.startsWith("http") ? value : "https://" + value)) {
            setError(name, "Please enter a valid LinkedIn or profile URL.");
            return false;
          }
          break;
        case "consent":
          if (!input.checked) {
            setError(name, "Please confirm the details before submitting.");
            return false;
          }
          break;
        default:
          break;
      }

      clearError(name);
      return true;
    }

    // Clear errors as the applicant corrects a field.
    Object.keys(fields).forEach(function (name) {
      const input = fields[name];
      if (!input) return;
      const eventName = input.type === "checkbox" || input.tagName === "SELECT" ? "change" : "input";
      input.addEventListener(eventName, function () {
        if (input.getAttribute("aria-invalid") === "true") validateField(name);
      });
      input.addEventListener("blur", function () {
        if (name === "linkedin" && !(input.value || "").trim()) return;
        if ((input.value || "").trim() || name === "consent") validateField(name);
      });
    });

    function makeReference() {
      const n = Math.floor(1000 + Math.random() * 9000);
      return "ILH-2027-" + n;
    }

    function showSuccess(data) {
      const name = document.getElementById("successName");
      const email = document.getElementById("successEmail");
      const ref = document.getElementById("successRef");
      if (name) name.textContent = data.fullName.split(" ")[0];
      if (email) email.textContent = data.email;
      if (ref) ref.textContent = makeReference();

      form.hidden = true;
      successPanel.hidden = false;
      successPanel.scrollIntoView({
        behavior: prefersReducedMotion ? "auto" : "smooth",
        block: "center"
      });
    }

    form.addEventListener("submit", function (event) {
      event.preventDefault();

      const names = Object.keys(fields);
      let firstInvalid = null;

      names.forEach(function (name) {
        const ok = validateField(name);
        if (!ok && !firstInvalid) firstInvalid = fields[name];
      });

      if (firstInvalid) {
        firstInvalid.focus({ preventScroll: true });
        firstInvalid.scrollIntoView({
          behavior: prefersReducedMotion ? "auto" : "smooth",
          block: "center"
        });
        return;
      }

      const data = {
        fullName: fields.fullName.value.trim(),
        email: fields.email.value.trim(),
        phone: fields.phone.value.trim(),
        city: fields.city.value.trim(),
        category: fields.category.value,
        organisation: fields.organisation.value.trim(),
        designation: fields.designation.value.trim(),
        linkedin: fields.linkedin.value.trim(),
        submittedAt: new Date().toISOString()
      };

      const submitButton = form.querySelector('button[type="submit"]');
      const endpoint = form.getAttribute("data-endpoint");

      // If a backend endpoint is configured, post the application there.
      // Otherwise fall back to the on-page confirmation flow.
      if (endpoint) {
        if (submitButton) {
          submitButton.disabled = true;
          submitButton.dataset.label = submitButton.innerHTML;
          submitButton.textContent = "Submitting…";
        }

        fetch(endpoint, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(data)
        })
          .then(function (response) {
            if (!response.ok) throw new Error("Request failed");
            return response.json().catch(function () {
              return {};
            });
          })
          .then(function () {
            showSuccess(data);
          })
          .catch(function () {
            const error = errorEl("consent");
            if (error) {
              error.textContent = "We couldn't submit your application. Please try again or write to us on ilovehr.co.in.";
              error.classList.add("is-shown");
            }
          })
          .finally(function () {
            if (submitButton) {
              submitButton.disabled = false;
              if (submitButton.dataset.label) submitButton.innerHTML = submitButton.dataset.label;
            }
          });
      } else {
        // Demo / static deployment: show the confirmation state.
        // Connect an endpoint via <form data-endpoint="https://…"> when ready.
        showSuccess(data);
      }
    });

    const resetButton = document.getElementById("resetForm");
    if (resetButton) {
      resetButton.addEventListener("click", function () {
        form.reset();
        Object.keys(fields).forEach(clearError);
        successPanel.hidden = true;
        form.hidden = false;
        if (fields.fullName) fields.fullName.focus();
      });
    }
  }

  /* ---------------- Anchor focus management ---------------- */
  document.addEventListener("click", function (event) {
    const link = event.target.closest('a[href^="#"]');
    if (!link) return;
    const hash = link.getAttribute("href");
    if (!hash || hash === "#") return;
    const target = document.querySelector(hash);
    if (!target) return;
    setMenu(false);
    // Allow native smooth scrolling; move keyboard focus for accessibility.
    window.setTimeout(function () {
      target.setAttribute("tabindex", "-1");
      target.focus({ preventScroll: true });
    }, prefersReducedMotion ? 0 : 650);
  });
})();
