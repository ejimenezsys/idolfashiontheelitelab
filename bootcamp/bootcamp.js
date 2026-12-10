(function () {
  "use strict";

  var CRM_ENDPOINT = "https://agenciaprosperia.com/api/idoljose/forms/submit";
  var WHATSAPP_PHONE = "17866475982";

  var I18N = {
    es: {
      pageTitle: "NYFW Model Bootcamp 2027 | Idol Fashion: The Elite Lab",
      navPortfolios: "Portafolios",
      navHome: "Inicio",
      langBtn: "ES / EN",
      badgeSpots: "Cupos Limitados",
      badgeLocation: "New York City · 8–10 Feb 2027",
      heroEyebrow: "Idol Fashion: The Elite Lab presenta",
      heroTitleMain: "NYFW Model",
      heroTitleAccent: "Bootcamp 2027",
      heroSubtitle:
        "3 días intensivos de formación profesional y pasarela internacional en Nueva York. Desfiles con diseñadores exclusivos de trayectoria en la industria.",
      pillar1: "Runway",
      pillar2: "Posing",
      pillar3: "Compcards",
      ctaAsisto: "ASISTO · Asegurar mi cupo",
      ctaInfo: "INFO · Conocer planes",
      sealNote: "Con el sello de calidad de Idol Jose Group · Doral HQ / NYC",
      flyerAlt:
        "Flyer oficial de Idol Fashion Elite Lab: Intensive Modeling Bootcamp en New York City, del 8 al 10 de febrero de 2027.",
      itineraryKicker: "Programa Oficial // 8 al 10 de Febrero de 2027",
      itineraryTitle: "Itinerario de 3 Días en Nueva York",
      day1Label: "Día 01 // 8 de Febrero",
      day1Title: "Llegada & Producción",
      day1Item1Time: "8 / FEB",
      day1Item1Name: "Check-in oficial y sesión de fotografía",
      day2Label: "Día 02 // 9 de Febrero",
      day2Title: "Jornada Intensiva",
      day2Item1Time: "10:00 AM",
      day2Item1Name: "Masterclass de maquillaje",
      day2Item2Time: "12:00 PM",
      day2Item2Name: "Clase de pasarela",
      day2Item3Time: "2:00 PM",
      day2Item3Name: "Break / Refrigerio",
      day2Item4Time: "3:00 PM",
      day2Item4Name: "Clase de foto-pose",
      day2Item5Time: "5:00 PM",
      day2Item5Name: "Fitting oficial",
      day2Item6Time: "9:00 PM",
      day2Item6Name: "Gran Runway Show NYFW",
      day3Label: "Día 03 // 10 de Febrero",
      day3Title: "Networking & Cierre",
      day3Item1Time: "10:00 AM",
      day3Item1Name: "Conversatorio y Meet & Greet",
      day3Item2Time: "1:00 PM",
      day3Item2Name: "Check-out",
      formKicker: "Registro Oficial // NYFW 2027",
      formTitle: "Asegura tu Cupo o Solicita los Planes",
      formIntro:
        "¿Te gustaría conocer los planes disponibles para asegurar tu cupo? Elige ASISTO o INFO y nuestro equipo recibe tu ficha de inmediato.",
      legendIntent: "Selecciona tu opción (Obligatorio)",
      intentAsistoTitle: "ASISTO · Quiero asegurar mi cupo",
      intentAsistoDesc: "Listo para reservar lugar y recibir confirmación de planes.",
      intentInfoTitle: "INFO · Conocer planes disponibles",
      intentInfoDesc: "Quiero detalles de inversión, requisitos e itinerario.",
      labelFullName: "Nombre completo",
      hintFullName: "Tal como aparecerá en tu acreditación y compcard.",
      phFullName: "Escribe tu nombre y apellido...",
      errFullName: "Error: Ingresa tu nombre y apellido completo (mínimo 2 caracteres).",
      labelEmail: "Correo electrónico",
      hintEmail: "Formato: tu@correo.com",
      phEmail: "tu@correo.com",
      errEmail: "Error: Ingresa un correo electrónico válido con formato tu@correo.com.",
      labelPhone: "WhatsApp / Teléfono",
      hintPhone: "Incluye código de país, ej. +1 786 647 5982.",
      phPhone: "+1 786 647 5982",
      errPhone: "Error: Ingresa un número de WhatsApp válido (mínimo 7 dígitos).",
      labelInstagram: "Instagram o Portafolio",
      hintInstagram: "Ejemplo: @tuusuario o enlace web.",
      phInstagram: "@tuusuario o enlace de portafolio",
      errInstagram: "Error: Ingresa tu usuario de Instagram o enlace de portafolio.",
      labelCity: "Ciudad y País",
      hintCity: "Ejemplo: Miami, FL / New York / Caracas.",
      phCity: "Miami, FL / New York / Caracas",
      errCity: "Error: Indica tu ciudad y país de origen.",
      labelLevel: "Nivel actual en modelaje (Opcional)",
      levelOptDefault: "Selecciona una opción",
      levelOptBeginner: "Principiante / Iniciando carrera",
      levelOptIntermediate: "Intermedio (sesiones o pasarelas locales)",
      levelOptPro: "Profesional / Agencia",
      submitBtn: "Enviar Registro Bootcamp",
      submittingBtn: "Registrando en Elite Lab...",
      quickWaLabel:
        "¿Prefieres escribir directo por WhatsApp? Responde con INFO o ASISTO:",
      waInfoBtn: "Enviar INFO por WhatsApp",
      waAsistoBtn: "Enviar ASISTO por WhatsApp",
      waInfoMsg:
        "INFO - Hola Idol Fashion: The Elite Lab, quiero conocer los planes disponibles para el NYFW Model Bootcamp 2027 (8-10 Feb).",
      waAsistoMsg:
        "ASISTO - Hola Idol Fashion: The Elite Lab, quiero asegurar mi cupo para el NYFW Model Bootcamp 2027 (8-10 Feb).",
      successTitle: "Registro recibido en Idol Fashion: The Elite Lab",
      successBody:
        "Tu solicitud quedó guardada con código {code}. Si quieres acelerar la asignación de tu plan, pulsa el botón para abrir WhatsApp con tu mensaje listo.",
      successWaBtn: "Continuar por WhatsApp ({intent})",
      errorTitle: "No se pudo completar el envío automático",
      errorBody:
        "Verifica tu conexión e intenta de nuevo, o escríbenos directo por WhatsApp con tu palabra clave.",
      footerCopy: "Idol Fashion: The Elite Lab · Idol Jose Group · New York / Miami",
      footerPortfolios: "Model Portfolios",
      footerCaseStudy: "Caso Valeria Cannavó",
      footerLogin: "Portal Clientes"
    },
    en: {
      pageTitle: "NYFW Model Bootcamp 2027 | Idol Fashion: The Elite Lab",
      navPortfolios: "Portfolios",
      navHome: "Home",
      langBtn: "EN / ES",
      badgeSpots: "Limited Spots Available",
      badgeLocation: "New York City · Feb 8–10, 2027",
      heroEyebrow: "Idol Fashion: The Elite Lab presents",
      heroTitleMain: "NYFW Model",
      heroTitleAccent: "Bootcamp 2027",
      heroSubtitle:
        "3 intensive days of professional model training and international runway in New York. Runway shows with exclusive, long-established industry designers.",
      pillar1: "Runway",
      pillar2: "Posing",
      pillar3: "Compcards",
      ctaAsisto: "ATTENDING · Lock my spot",
      ctaInfo: "INFO · Request plans",
      sealNote: "Backed by Idol Jose Group quality standard · Doral HQ / NYC",
      flyerAlt:
        "Official Idol Fashion Elite Lab flyer: Intensive Modeling Bootcamp in New York City, February 8-10, 2027.",
      itineraryKicker: "Official Schedule // February 8–10, 2027",
      itineraryTitle: "3-Day New York Intensive Itinerary",
      day1Label: "Day 01 // February 8",
      day1Title: "Arrival & Shoot",
      day1Item1Time: "FEB 8",
      day1Item1Name: "Official Check-in & Photo Session",
      day2Label: "Day 02 // February 9",
      day2Title: "Intensive Training Day",
      day2Item1Time: "10:00 AM",
      day2Item1Name: "Makeup Masterclass",
      day2Item2Time: "12:00 PM",
      day2Item2Name: "Runway Class",
      day2Item3Time: "2:00 PM",
      day2Item3Name: "Break / Refreshments",
      day2Item4Time: "3:00 PM",
      day2Item4Name: "Photo-Posing Class",
      day2Item5Time: "5:00 PM",
      day2Item5Name: "Official Fitting",
      day2Item6Time: "9:00 PM",
      day2Item6Name: "Grand NYFW Runway Show",
      day3Label: "Day 03 // February 10",
      day3Title: "Networking & Wrap",
      day3Item1Time: "10:00 AM",
      day3Item1Name: "Industry Talk & Meet & Greet",
      day3Item2Time: "1:00 PM",
      day3Item2Name: "Check-out",
      formKicker: "Official Intake // NYFW 2027",
      formTitle: "Reserve Your Spot or Request Plans",
      formIntro:
        "Would you like to see available plans to lock in your spot? Choose ASISTO or INFO and our team receives your profile right away.",
      legendIntent: "Select your option (Required)",
      intentAsistoTitle: "ASISTO · I'm attending / Lock spot",
      intentAsistoDesc: "Ready to secure my seat and receive available plans.",
      intentInfoTitle: "INFO · Request available plans",
      intentInfoDesc: "Send me investment details, requirements, and schedule.",
      labelFullName: "Full Name",
      hintFullName: "As it will appear on your accreditation and compcard.",
      phFullName: "Enter your full name...",
      errFullName: "Error: Enter your full name (at least 2 characters).",
      labelEmail: "Email Address",
      hintEmail: "Format: you@example.com",
      phEmail: "you@example.com",
      errEmail: "Error: Enter a valid email address in the format you@example.com.",
      labelPhone: "WhatsApp / Mobile",
      hintPhone: "Include country code, e.g. +1 786 647 5982.",
      phPhone: "+1 786 647 5982",
      errPhone: "Error: Enter a valid WhatsApp number (at least 7 digits).",
      labelInstagram: "Instagram or Portfolio",
      hintInstagram: "Example: @handle or portfolio URL.",
      phInstagram: "@yourhandle or portfolio link",
      errInstagram: "Error: Enter your Instagram handle or portfolio URL.",
      labelCity: "City & Country",
      hintCity: "Example: Miami, FL / New York / Madrid.",
      phCity: "Miami, FL / New York / Madrid",
      errCity: "Error: Enter your city and country.",
      labelLevel: "Current modeling level (Optional)",
      levelOptDefault: "Select an option",
      levelOptBeginner: "Beginner / Starting career",
      levelOptIntermediate: "Intermediate (local shoots or runways)",
      levelOptPro: "Professional / Agency-signed",
      submitBtn: "Submit Bootcamp Registration",
      submittingBtn: "Registering in Elite Lab...",
      quickWaLabel:
        "Prefer WhatsApp directly? Message us with INFO or ASISTO:",
      waInfoBtn: "Send INFO via WhatsApp",
      waAsistoBtn: "Send ASISTO via WhatsApp",
      waInfoMsg:
        "INFO - Hi Idol Fashion: The Elite Lab, I would like to receive available plans for the NYFW Model Bootcamp 2027 (Feb 8-10).",
      waAsistoMsg:
        "ASISTO - Hi Idol Fashion: The Elite Lab, I want to secure my spot for the NYFW Model Bootcamp 2027 (Feb 8-10).",
      successTitle: "Registration received by Idol Fashion: The Elite Lab",
      successBody:
        "Your application is saved under code {code}. To fast-track your plan assignment, open WhatsApp with your prefilled message.",
      successWaBtn: "Continue on WhatsApp ({intent})",
      errorTitle: "Could not complete submission",
      errorBody:
        "Check your connection and try again, or message us directly on WhatsApp.",
      footerCopy: "Idol Fashion: The Elite Lab · Idol Jose Group · New York / Miami",
      footerPortfolios: "Model Portfolios",
      footerCaseStudy: "Valeria Cannavó Case",
      footerLogin: "Client Portal"
    }
  };

  var currentLang = "es";
  var form = document.getElementById("bootcamp-form");
  var submitBtn = document.getElementById("bootcamp-submit");
  var statusBox = document.getElementById("form-status");
  var langToggle = document.getElementById("lang-toggle");
  var flyerImg = document.getElementById("flyer-img");
  var waInfoLink = document.getElementById("wa-info-link");
  var waAsistoLink = document.getElementById("wa-asisto-link");

  function buildWaHref(message) {
    return "https://wa.me/" + WHATSAPP_PHONE + "?text=" + encodeURIComponent(message);
  }

  function applyLanguage(lang) {
    currentLang = lang === "en" ? "en" : "es";
    var dict = I18N[currentLang];
    document.documentElement.setAttribute("lang", currentLang);
    document.title = dict.pageTitle;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      if (dict[key]) el.textContent = dict[key];
    });

    document.querySelectorAll("[data-i18n-placeholder]").forEach(function (el) {
      var key = el.getAttribute("data-i18n-placeholder");
      if (dict[key]) el.setAttribute("placeholder", dict[key]);
    });

    if (flyerImg) flyerImg.setAttribute("alt", dict.flyerAlt);
    if (waInfoLink) waInfoLink.setAttribute("href", buildWaHref(dict.waInfoMsg));
    if (waAsistoLink) waAsistoLink.setAttribute("href", buildWaHref(dict.waAsistoMsg));
    if (langToggle) {
      langToggle.setAttribute("aria-pressed", currentLang === "en" ? "true" : "false");
    }
  }

  // Single polite live region for screen-reader error announcements
  var announcer = document.createElement("div");
  announcer.setAttribute("aria-live", "polite");
  announcer.className = "visually-hidden";
  document.body.appendChild(announcer);
  var announceTimer = null;
  var announcedField = null;
  var flagged = new WeakSet();
  var announced = new WeakSet();
  var dirtyState = new WeakMap();
  var supportsUserInvalid = typeof CSS !== "undefined" && CSS.supports && CSS.supports("selector(:user-invalid)");

  function linkError(el, shown) {
    var errorId = el.getAttribute("data-error");
    if (!errorId) return;
    var ids = (el.getAttribute("aria-describedby") || "")
      .split(/\s+/)
      .filter(function (id) { return id && id !== errorId; });
    if (shown) ids.push(errorId);
    if (ids.length) el.setAttribute("aria-describedby", ids.join(" "));
    else el.removeAttribute("aria-describedby");
  }

  function spokenText(node) {
    var copy = node.cloneNode(true);
    copy.querySelectorAll('[aria-hidden="true"]').forEach(function (n) { n.remove(); });
    copy.querySelectorAll('[role="img"][aria-label]').forEach(function (n) {
      n.replaceWith(n.getAttribute("aria-label") + ": ");
    });
    return (copy.textContent || "").replace(/\s+/g, " ").trim();
  }

  function announceError(el) {
    var errorEl = document.getElementById(el.getAttribute("data-error") || "");
    if (!errorEl) return;
    var labelText = el.labels && el.labels[0] ? spokenText(el.labels[0]) + ": " : "";
    clearTimeout(announceTimer);
    announcer.textContent = "";
    announcedField = el;
    announceTimer = setTimeout(function () {
      announcer.textContent = labelText + spokenText(errorEl);
    }, 500);
  }

  function isFieldInvalid(el) {
    if (supportsUserInvalid) {
      try {
        return el.matches(":user-invalid");
      } catch (e) {}
    }
    return el.classList.contains("user-invalid-fallback");
  }

  function syncAria(el, shouldAnnounce) {
    if (!el || !el.matches || !el.matches("input, select, textarea")) return;
    if (el.type === "radio" || el.name === "website") return;
    var invalid = isFieldInvalid(el);
    if (invalid) {
      if (shouldAnnounce && !announced.has(el)) {
        announceError(el);
        announced.add(el);
      }
      el.setAttribute("aria-invalid", "true");
      linkError(el, true);
      flagged.add(el);
    } else if (flagged.has(el) || el.getAttribute("aria-invalid") !== "true") {
      el.setAttribute("aria-invalid", "false");
      linkError(el, false);
      flagged.delete(el);
      announced.delete(el);
      if (announcedField === el) {
        clearTimeout(announceTimer);
        announcer.textContent = "";
      }
    }
  }

  function validateCustomField(el) {
    if (!el || el.name === "website") return;
    var val = (el.value || "").trim();
    if (el.id === "phone" && val) {
      var digits = val.replace(/\D/g, "");
      if (digits.length < 7) {
        el.setCustomValidity(I18N[currentLang].errPhone);
        return;
      }
    }
    el.setCustomValidity("");
  }

  function updateFallbackState(el) {
    if (supportsUserInvalid || !el.checkValidity) return;
    validateCustomField(el);
    var ok = el.validity.valid;
    el.classList.toggle("user-invalid-fallback", !ok);
    el.classList.toggle("user-valid-fallback", ok);
  }

  if (form) {
    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      if (el.name === "website" || el.type === "radio") return;
      el.setAttribute("aria-invalid", "false");
    });

    form.addEventListener("blur", function (e) {
      var el = e.target;
      if (!el || el.name === "website" || el.type === "radio") return;
      validateCustomField(el);
      var st = dirtyState.get(el) || { hasInteracted: false, hasBlurred: false };
      st.hasBlurred = true;
      dirtyState.set(el, st);
      if (st.hasInteracted) updateFallbackState(el);
      syncAria(el, true);
    }, true);

    form.addEventListener("input", function (e) {
      var el = e.target;
      if (!el || el.name === "website" || el.type === "radio") return;
      validateCustomField(el);
      var st = dirtyState.get(el) || { hasInteracted: false, hasBlurred: false };
      st.hasInteracted = true;
      dirtyState.set(el, st);
      if (st.hasBlurred) updateFallbackState(el);
      if (el.hasAttribute("aria-invalid")) syncAria(el, false);
    });

    form.addEventListener("change", function (e) {
      var el = e.target;
      if (!el || el.name === "website" || el.type === "radio") return;
      validateCustomField(el);
      updateFallbackState(el);
      syncAria(el, true);
    }, true);

    form.addEventListener("invalid", function (e) {
      var el = e.target;
      announced.add(el);
      if (!supportsUserInvalid && el.checkValidity) {
        el.classList.add("user-invalid-fallback");
        el.classList.remove("user-valid-fallback");
      }
      syncAria(el, false);
    }, true);

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var dict = I18N[currentLang];
      var controls = Array.prototype.slice.call(form.querySelectorAll("input, select, textarea"));
      controls.forEach(function (el) {
        if (el.name === "website" || el.type === "radio") return;
        validateCustomField(el);
      });

      if (!form.checkValidity()) {
        var firstInvalid = null;
        controls.forEach(function (el) {
          if (el.name === "website" || el.type === "radio") return;
          if (!el.validity.valid) {
            if (!supportsUserInvalid) {
              el.classList.add("user-invalid-fallback");
              el.classList.remove("user-valid-fallback");
            }
            syncAria(el, false);
            if (!firstInvalid) firstInvalid = el;
          }
        });
        if (firstInvalid) firstInvalid.focus();
        return;
      }

      var honeypot = (form.elements["website"] && form.elements["website"].value) || "";
      var intentEl = form.querySelector('input[name="intent"]:checked');
      var intent = intentEl ? intentEl.value : "ASISTO";
      var fullName = (form.elements["fullName"].value || "").trim();
      var email = (form.elements["email"].value || "").trim();
      var phone = (form.elements["phone"].value || "").trim();
      var instagram = (form.elements["instagram"].value || "").trim();
      var cityState = (form.elements["cityState"].value || "").trim();
      var level = (form.elements["level"].value || "").trim() || "No especificado";
      var contractId = "BOOTCAMP-NYFW27-" + Math.floor(1000 + Math.random() * 9000);
      var intentTag = intent === "ASISTO" ? "bootcamp-asisto" : "bootcamp-info";

      if (honeypot.trim()) {
        renderStatus(true, dict.successTitle, dict.successBody.replace("{code}", contractId), intent);
        return;
      }

      submitBtn.disabled = true;
      submitBtn.textContent = dict.submittingBtn;
      statusBox.hidden = true;

      var details = [
        "NYFW MODEL BOOTCAMP 2027 (8-10 Feb 2027, New York City)",
        "Palabra clave / Intencion: " + intent,
        "Idioma formulario: " + currentLang.toUpperCase(),
        "Nivel: " + level,
        "Instagram/Portafolio: " + instagram,
        "Ciudad/Pais: " + cityState
      ].join(" | ");

      fetch(CRM_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sourceSite: "idolfashiontheelitelab.com",
          sourceHost: "idolfashiontheelitelab.com",
          formName: "elitelab_bootcamp_nyfw2027",
          siteLabel: "Idol Fashion: The Elite Lab — NYFW Bootcamp 2027",
          role: "model",
          extraTags: ["sitio-idolfashiontheelitelab", "form-elitelab-bootcamp-nyfw2027", intentTag],
          contractId: contractId,
          fullName: fullName,
          email: email,
          phone: phone,
          portfolio: instagram,
          instagram: instagram,
          cityState: cityState,
          experience: level,
          experienceDetails: details
        })
      })
        .then(function (resp) {
          if (!resp.ok) throw new Error("HTTP " + resp.status);
          return resp.json();
        })
        .then(function () {
          renderStatus(true, dict.successTitle, dict.successBody.replace("{code}", contractId), intent);
          form.reset();
          controls.forEach(function (el) {
            if (el.name === "website" || el.type === "radio") return;
            el.classList.remove("user-invalid-fallback", "user-valid-fallback");
            syncAria(el, false);
          });
        })
        .catch(function () {
          renderStatus(false, dict.errorTitle, dict.errorBody, intent);
        })
        .finally(function () {
          submitBtn.disabled = false;
          submitBtn.textContent = I18N[currentLang].submitBtn;
        });
    });
  }

  function renderStatus(isSuccess, titleText, bodyText, intent) {
    if (!statusBox) return;
    statusBox.className = isSuccess ? "status-box" : "status-box status-box--error";
    statusBox.textContent = "";

    var h = document.createElement("p");
    h.className = "status-title";
    h.textContent = titleText;

    var p = document.createElement("p");
    p.className = "status-text";
    p.textContent = bodyText;

    var dict = I18N[currentLang];
    var waMsg = intent === "ASISTO" ? dict.waAsistoMsg : dict.waInfoMsg;
    var a = document.createElement("a");
    a.className = "btn btn-primary";
    a.href = buildWaHref(waMsg);
    a.target = "_blank";
    a.rel = "noopener noreferrer";
    a.textContent = dict.successWaBtn.replace("{intent}", intent);

    statusBox.appendChild(h);
    statusBox.appendChild(p);
    statusBox.appendChild(a);
    statusBox.hidden = false;
  }

  // Hero CTA buttons select radio intent and focus form cleanly without inline handlers
  document.querySelectorAll("[data-select-intent]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var intentVal = btn.getAttribute("data-select-intent");
      var radio = document.querySelector('input[name="intent"][value="' + intentVal + '"]');
      if (radio) radio.checked = true;
      var targetForm = document.getElementById("registro");
      if (targetForm) targetForm.scrollIntoView({ behavior: "smooth" });
      var nameInput = document.getElementById("fullName");
      if (nameInput) {
        setTimeout(function () { nameInput.focus(); }, 350);
      }
    });
  });

  if (langToggle) {
    langToggle.addEventListener("click", function () {
      var next = currentLang === "es" ? "en" : "es";
      try { localStorage.setItem("idol_fashion_lang", next); } catch (e) {}
      applyLanguage(next);
    });
  }

  // Honor ?lang=en|es if passed in query string, otherwise shared idol_fashion_lang (default "es" on /bootcamp)
  var initialLang = "es";
  try {
    var qsLang = new URLSearchParams(window.location.search).get("lang");
    if (qsLang && (qsLang.toLowerCase() === "en" || qsLang.toLowerCase() === "es")) {
      initialLang = qsLang.toLowerCase();
      localStorage.setItem("idol_fashion_lang", initialLang);
    } else {
      var savedLang = localStorage.getItem("idol_fashion_lang");
      if (savedLang === "en" || savedLang === "es") initialLang = savedLang;
    }
  } catch (e) {}
  applyLanguage(initialLang);
})();
