(function () {
  "use strict";

  var STORAGE_KEY = "idol_fashion_lang";

  // Exact English -> Spanish dictionary (whitespace-normalized keys)
  var EN_TO_ES = {
    // Common / HUD / Footer / Pills
    "Internal Protocol V.2.0.26": "Protocolo Interno V.2.0.26",
    "© 2026 ALL RIGHTS RESERVED | MEDICAL PRECISION IN FASHION": "© 2026 TODOS LOS DERECHOS RESERVADOS | PRECISIÓN MÉDICA EN MODA",
    "NYFW BOOTCAMP 2027 · FEB 8–10 →": "BOOTCAMP NYFW 2027 · 8–10 FEB →",
    "Processing...": "Procesando...",

    // Home (/) lower sections
    "Infrastructure Upgrade": "Actualización de Infraestructura",
    "THE NEXT EVOLUTION": "LA PRÓXIMA EVOLUCIÓN",
    "Go beyond the static profile. Own your domain, your data, and your professional future. Precision-engineered portfolios for models who demand more than a link in bio.":
      "Ve más allá del perfil estático. Sé dueño de tu dominio, tus datos y tu futuro profesional. Portafolios diseñados con precisión para modelos que exigen más que un enlace en la bio.",
    "Brand ROI": "ROI de Marca",
    "Demonstrate your market value with integrated tracking and verified reach data.":
      "Demuestra tu valor en el mercado con seguimiento integrado y datos de alcance verificados.",
    "Global Status": "Estatus Global",
    "Establish a professional business entity that agencies and luxury brands respect.":
      "Establece una entidad profesional que las agencias y marcas de lujo respetan.",
    "Explore Digital Kits": "Explorar Kits Digitales",

    // /model-portfolios/
    "Professional Infrastructure": "Infraestructura Profesional",
    "OWN YOUR IDENTITY.": "DOMINA TU IDENTIDAD.",
    "SCALE YOUR CAREER.": "ESCALA TU CARRERA.",
    "TECHNICAL INFRASTRUCTURE FOR THE ELITE MODEL.": "INFRAESTRUCTURA TÉCNICA PARA MODELOS DE ÉLITE.",
    "SCALE YOUR BRAND WITH SURGICAL PRECISION.": "ESCALA TU MARCA CON PRECISIÓN QUIRÚRGICA.",
    "OWN YOUR DATA, OWN YOUR FUTURE.": "DOMINA TUS DATOS, DOMINA TU FUTURO.",
    "Launch Your Elite Identity": "Lanza Tu Identidad Elite",
    "View Live Case Study": "Ver Caso de Estudio en Vivo",
    "Cross-Platform Technical Architecture": "Arquitectura Técnica Multiplataforma",
    "THE ELITE": "LA VENTAJA",
    "ADVANTAGE": "ELITE",
    "Six layers of professional infrastructure": "Seis capas de infraestructura profesional",
    "Professional Domain": "Dominio Profesional",
    "Move from a shared link to yourname.com. A dedicated domain that establishes you as a business entity, not just talent.":
      "Pasa de un enlace compartido a tunombre.com. Un dominio propio que te posiciona como entidad profesional y no solo como talento.",
    "Elite Communications": "Comunicaciones Elite",
    "Stop using gmail. Get your professional email (contact@yourname.com) that fits the standard of high-end agencies.":
      "Deja de usar Gmail. Obtén tu correo profesional (contacto@tunombre.com) a la altura de las agencias de primer nivel.",
    "Self-Managed Portal": "Portal Autogestionable",
    "No developers needed. Our dashboard allows you to upload your latest sessions, update measurements, and sync your portfolio in real-time.":
      "Sin programadores. Nuestro panel te permite subir tus últimas sesiones, actualizar medidas y sincronizar tu portafolio en tiempo real.",
    "Meta Pixel Integration": "Integración Meta Pixel",
    "We embed tracking tech in your page. Show brands exactly how much traffic you drive, proving your value with hard data.":
      "Integramos tecnología de rastreo en tu página. Muestra a las marcas exactamente cuánto tráfico generas con datos reales.",
    "SEO Indexing": "Indexación SEO",
    "We optimize your site so when agencies search for you, your professional landing page is the first thing they see.":
      "Optimizamos tu sitio para que cuando las agencias te busquen, tu página profesional sea el primer resultado.",
    "Advanced Analytics": "Analítica Avanzada",
    "Track where your visitors come from. Understand your global reach and target markets with surgical precision.":
      "Rastrea de dónde llegan tus visitantes. Comprende tu alcance global y mercados clave con precisión quirúrgica.",
    "The Conversion Edge": "Ventaja de Conversión",
    "Convert Views": "Convierte Vistas",
    "Into Contracts.": "En Contratos.",
    "Your portfolio is no longer just a gallery; it's your personal sales engine. With Meta Pixel integration, you prove your market value to brands with hard data, securing high-end bookings and consistent ROI.":
      "Tu portafolio deja de ser una simple galería y se convierte en tu motor personal de ventas. Con Meta Pixel demuestras tu valor con datos reales, asegurando contrataciones de alto nivel y ROI constante.",
    "Meta Pixel Optimization": "Optimización Meta Pixel",
    "Your traffic converted into actionable data. Brands hire you because you prove reach and ROI.":
      "Tu tráfico convertido en datos accionables. Las marcas te contratan porque demuestras alcance y ROI.",
    "SEO Visibility": "Visibilidad SEO",
    "Appear on the radar of international agencies. Be the first result when they search for elite talent.":
      "Aparece en el radar de agencias internacionales. Sé el primer resultado cuando busquen talento de élite.",
    "Brand Conversion": "Conversión de Marca",
    "Engineered to convert views into high-end bookings. Your digital identity working 24/7.":
      "Diseñado para convertir visitas en bookings de alto nivel. Tu identidad digital trabajando 24/7.",
    "Identity Performance": "Rendimiento de Identidad",
    "Live ROI Tracking": "Rastreo de ROI en Vivo",
    "Total Digital Reach": "Alcance Digital Total",
    "↑ 24% THIS MONTH": "↑ 24% ESTE MES",
    "Booking Conversion": "Conversión de Bookings",
    "OPTIMIZED BY PIXEL": "OPTIMIZADO CON PIXEL",
    "Verified Elite Profile ID": "ID de Perfil Elite Verificado",
    "Pixel Engine": "Motor Pixel",
    "ACTIVE / COLLECTING ROI DATA": "ACTIVO / RECOPILANDO DATOS ROI",
    "Elite Service Tier": "Nivel de Servicio Elite",
    "Elite Model": "Desarrollo",
    "Development": "Modelo Elite",
    "Our ultra-premium development kits are engineered to scale your professional identity with precision assets and a global industry placement strategy.":
      "Nuestros kits de desarrollo ultra-premium están diseñados para escalar tu identidad profesional con activos de precisión y posicionamiento global.",
    "Model Digital Kit": "Kit Digital Modelo",
    "Two Installment Plan Available": "Plan disponible en 2 cuotas",
    "We provide the strategic infrastructure required to secure high-tier bookings and establish a permanent, verified presence in the global fashion ecosystem.":
      "Te brindamos la infraestructura estratégica necesaria para asegurar contrataciones de alto nivel y consolidar una presencia verificada en la industria global de la moda.",
    "Elite Digitals (Head/Body)": "Digitals Elite (Rostro y Cuerpo)",
    "Designer High-End Garments": "Vestuario de Alta Costura",
    "Comp Card Professional Update": "Actualización Profesional de Comp Card",
    "Advanced Posing Guidance": "Dirección Avanzada de Pose",
    "Elite Make-up Service": "Servicio de Maquillaje Elite",
    "48h Fast Turnaround": "Entrega Express en 48h",
    "Personal Portfolio Website": "Sitio Web de Portafolio Personal",
    "Media-Press Professional EPK": "EPK Profesional de Prensa y Medios",
    "Bonus Inclusion": "Bono Incluido",
    "Complete \"Become a Professional DJ\" track included": "Curso completo \"Become a Professional DJ\" incluido",
    "Initialize Application": "Iniciar Aplicación",
    "DESIGN": "DISEÑO",
    "Couture Scale": "Escala Alta Costura",
    "International Placement": "Posicionamiento Internacional",
    "Full Production Ecosystem": "Ecosistema Completo de Producción",
    "We provide the manufacturing infrastructure and media placement required to launch and scale a globally recognized fashion house.":
      "Brindamos la infraestructura de manufactura y posicionamiento en medios necesaria para lanzar y escalar una casa de moda reconocida internacionalmente.",
    "Garment Manufacturing (Maquilado)": "Manufactura de Prendas (Maquilado)",
    "Fabric & Pattern Development": "Desarrollo de Telas y Patronaje",
    "VOGUE & Harper's BAZAAR Placement": "Presencia en VOGUE y Harper's BAZAAR",
    "NYFW & Denver Fashion Week Access": "Acceso a NYFW y Denver Fashion Week",
    "E-commerce Infrastructure Setup": "Implementación de Infraestructura E-commerce",
    "Targeted High-Fashion Advertising": "Publicidad Segmentada de Alta Moda",
    "Strategic Social Media Management": "Gestión Estratégica de Redes Sociales",
    "Content Production Strategy": "Estrategia de Producción de Contenido",
    "Certified": "Certificado",
    "Elite Program": "Programa Elite",
    "Precision Success Engineering": "Ingeniería de Éxito de Precisión",
    "Ready to revolutionize your status?": "¿Listo para revolucionar tu estatus?",
    "Idol Fashion © 2026 // The Elite Lab // Miami HQ": "Idol Fashion © 2026 // The Elite Lab // Sede Miami",

    // /models/valeria-cannavo/
    "Status": "Estado",
    "Verified_Elite_Identity": "Identidad_Elite_Verificada",
    "Nodes": "Nodos",
    "Encryption": "Cifrado",
    "Creative Director // Model // Designer": "Directora Creativa // Modelo // Diseñadora",
    "Outreach Intelligence": "Inteligencia de Alcance",
    "Global": "Impacto",
    "Impact": "Global",
    "Engineering high-conversion brand partnerships through surgical audience targeting and elite digital identity.":
      "Alianzas de marca de alta conversión mediante segmentación quirúrgica de audiencia e identidad digital de élite.",
    "Connect / Secure Identity": "Conectar / Asegurar Identidad",
    "Monthly Reach": "Alcance Mensual",
    "Global Engagement": "Interacción Global",
    "Engagement Rate": "Tasa de Interacción",
    "Active Audience": "Audiencia Activa",
    "Core Demographic": "Demografía Principal",
    "Premium Segment": "Segmento Premium",
    "Conversion Index": "Índice de Conversión",
    "ROI Performance": "Rendimiento ROI",
    "Biometric Identity Card": "Ficha Biométrica de Identidad",
    "height": "estatura",
    "bust": "busto",
    "waist": "cintura",
    "hips": "cadera",
    "eyes": "ojos",
    "hair": "cabello",
    "Hazelnut": "Avellana",
    "Brunette": "Castaño",
    "Expand Asset": "Ampliar Foto",
    "Infinite Motion": "Movimiento Continuo",
    "Continuous Digital Asset Stream": "Flujo Continuo de Activos Digitales",
    "The Collection": "La Colección",
    "Curated Editorial Selection // 2024": "Selección Editorial Curada // 2024",
    "Email": "Correo",
    "Portfolio PDF": "Portafolio PDF",
    "Explore NYFW Bootcamp 2027": "Explorar Bootcamp NYFW 2027",
    "← Back to Elite Lab": "← Volver a Elite Lab",
    "Stop using gmail. Get your professional email (": "Deja de usar Gmail. Obtén tu correo profesional (",
    ") that fits the standard of high-end agencies.": ") a la altura de las agencias de primer nivel.",
    "Infrastructure by Idol Fashion Lab": "Infraestructura por Idol Fashion Lab",
    "All Rights Reserved 2026": "Todos los Derechos Reservados 2026",

    // /login/ and /register/
    "ELITE ACCESS": "ACCESO ELITE",
    "INITIALIZE IDENTITY": "INICIALIZAR IDENTIDAD",
    "Secure Lab Portal // Session Init": "Portal Seguro del Lab // Inicio de Sesión",
    "Lab Protocol // Member Registration": "Protocolo Lab // Registro de Miembro",
    "01 // Login": "01 // Iniciar Sesión",
    "02 // Register": "02 // Registrarse",
    "Full Name": "Nombre Completo",
    "FULL NAME": "NOMBRE COMPLETO",
    "Email Address": "Correo Electrónico",
    "Identity (Email)": "Identidad (Correo)",
    "Passkey": "Contraseña",
    "Secure Passkey": "Contraseña Segura",
    "Authorize Login": "Autorizar Acceso",
    "Register Identity": "Registrar Identidad",
    "Don't have lab access?": "¿Aún no tienes acceso al Lab?",
    "Register as Talent": "Regístrate como Talento",
    "Already have access?": "¿Ya tienes acceso?",
    "Log into the Lab": "Inicia sesión en el Lab",
    "LOADING_SECURE_PORTAL...": "CARGANDO_PORTAL_SEGURO...",
    "Redirecting to secure terminal...": "Redirigiendo a la terminal segura..."
  };

  var origTextMap = typeof WeakMap !== "undefined" ? new WeakMap() : null;
  var origPlaceholderMap = typeof WeakMap !== "undefined" ? new WeakMap() : null;
  var isApplying = false;
  var pendingScan = false;
  var hydrationReady = false;
  var observerAttached = false;

  function hasReactHydrated() {
    var roots = [
      document.body,
      document.body && document.body.firstElementChild,
      document.querySelector("main"),
      document.querySelector("section")
    ];
    for (var i = 0; i < roots.length; i++) {
      var el = roots[i];
      if (!el) continue;
      var keys = Object.keys(el);
      for (var k = 0; k < keys.length; k++) {
        if (
          keys[k].indexOf("__reactFiber$") === 0 ||
          keys[k].indexOf("__reactProps$") === 0 ||
          keys[k].indexOf("__reactContainer$") === 0
        ) {
          return true;
        }
      }
    }
    return false;
  }

  function startI18nAfterHydration() {
    if (hydrationReady) return;
    hydrationReady = true;
    applyTranslations();
    if (!observerAttached && typeof MutationObserver !== "undefined" && document.body) {
      observerAttached = true;
      var observer = new MutationObserver(function () {
        if (!isApplying) scheduleApply();
      });
      observer.observe(document.body, { childList: true, subtree: true, characterData: true });
    }
  }

  function norm(str) {
    return (str || "").replace(/\s+/g, " ").trim();
  }

  function getLang() {
    try {
      var qs = new URLSearchParams(window.location.search).get("lang");
      if (qs === "es" || qs === "en") return qs;
      var saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "es" || saved === "en") return saved;
    } catch (e) {}
    return "en";
  }

  function translateTextNode(node, lang) {
    if (!node || !node.parentNode) return;
    var parentTag = node.parentNode.nodeName;
    if (parentTag === "SCRIPT" || parentTag === "STYLE" || parentTag === "NOSCRIPT") return;

    var raw = node.nodeValue || "";
    var key = origTextMap ? origTextMap.get(node) : null;
    if (!key) {
      var trimmed = norm(raw);
      if (!trimmed || !Object.prototype.hasOwnProperty.call(EN_TO_ES, trimmed)) return;
      key = trimmed;
      if (origTextMap) origTextMap.set(node, key);
    }

    var targetCore = lang === "es" ? EN_TO_ES[key] : key;
    if (!targetCore) return;
    var leadMatch = raw.match(/^\s*/);
    var trailMatch = raw.match(/\s*$/);
    var nextVal = (leadMatch ? leadMatch[0] : "") + targetCore + (trailMatch ? trailMatch[0] : "");
    if (node.nodeValue !== nextVal) {
      node.nodeValue = nextVal;
    }
  }

  function translateElementAttrs(el, lang) {
    if (!el || el.nodeType !== 1) return;
    if (el.hasAttribute && el.hasAttribute("placeholder")) {
      var rawPh = el.getAttribute("placeholder") || "";
      var key = origPlaceholderMap ? origPlaceholderMap.get(el) : null;
      if (!key) {
        var trimmed = norm(rawPh);
        if (trimmed && Object.prototype.hasOwnProperty.call(EN_TO_ES, trimmed)) {
          key = trimmed;
          if (origPlaceholderMap) origPlaceholderMap.set(el, key);
        }
      }
      if (key) {
        var nextPh = lang === "es" ? EN_TO_ES[key] : key;
        if (rawPh !== nextPh) el.setAttribute("placeholder", nextPh);
      }
    }
  }

  function updateFloatingControls(lang) {
    var langPill = document.getElementById("elitelab-lang-pill");
    if (langPill) {
      langPill.textContent = lang === "es" ? "ESPAÑOL · SWITCH TO EN" : "ENGLISH · CAMBIAR A ES";
      langPill.setAttribute("aria-pressed", lang === "es" ? "true" : "false");
    }
    var backPill = document.getElementById("elitelab-back-pill");
    if (backPill) {
      backPill.textContent = lang === "es" ? "← Volver a Elite Lab" : "← Back to Elite Lab";
    }
    var bootPill = document.getElementById("elitelab-bootcamp-pill");
    if (bootPill) {
      var nextBoot = lang === "es" ? "BOOTCAMP NYFW 2027 · 8–10 FEB →" : "NYFW BOOTCAMP 2027 · FEB 8–10 →";
      if (bootPill.textContent !== nextBoot) bootPill.textContent = nextBoot;
    }
  }

  function applyTranslations() {
    if (isApplying || !document.body) return;
    isApplying = true;
    try {
      var lang = getLang();
      document.documentElement.setAttribute("lang", lang);

      var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null, false);
      var node;
      while ((node = walker.nextNode())) {
        translateTextNode(node, lang);
      }

      document.querySelectorAll("input[placeholder], textarea[placeholder]").forEach(function (el) {
        translateElementAttrs(el, lang);
      });

      updateFloatingControls(lang);
    } finally {
      isApplying = false;
    }
  }

  function scheduleApply() {
    if (!hydrationReady) {
      updateFloatingControls(getLang());
      return;
    }
    if (pendingScan) return;
    pendingScan = true;
    var raf = window.requestAnimationFrame || function (cb) { return setTimeout(cb, 16); };
    raf(function () {
      pendingScan = false;
      applyTranslations();
    });
  }

  function setLanguageAndApply(nextLang) {
    var clean = nextLang === "es" ? "es" : "en";
    try {
      origSetItem.call(window.localStorage, STORAGE_KEY, clean);
    } catch (e) {}
    // Also trigger native React HUD button if present so React-controlled strings sync too
    document.querySelectorAll("button").forEach(function (btn) {
      var txt = norm(btn.textContent);
      if ((clean === "es" && (txt === "ES" || txt.indexOf("Español") === 0)) ||
          (clean === "en" && (txt === "EN" || txt.indexOf("English") === 0))) {
        try { btn.click(); } catch (e) {}
      }
    });
    if (!hydrationReady) {
      startI18nAfterHydration();
    } else {
      scheduleApply();
    }
  }

  function mountFallbackLangPill() {
    var path = window.location.pathname || "/";
    if (path.indexOf("/models/") !== -1 && !document.getElementById("elitelab-back-pill")) {
      var back = document.createElement("a");
      back.id = "elitelab-back-pill";
      back.href = "/model-portfolios/";
      back.setAttribute(
        "style",
        "position:fixed;top:16px;left:16px;z-index:9999;display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;background:rgba(10,10,12,0.9);color:#ffffff;font-family:monospace;font-size:11px;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;text-decoration:none;border:1px solid rgba(255,255,255,0.28);box-shadow:0 8px 24px rgba(0,0,0,0.45);backdrop-filter:blur(10px);"
      );
      document.documentElement.appendChild(back);
    }
    var needsPill = path.indexOf("/models/") !== -1 || path.indexOf("/login") !== -1 || path.indexOf("/register") !== -1;
    if (!needsPill) {
      updateFloatingControls(getLang());
      return;
    }
    if (!document.getElementById("elitelab-lang-pill")) {
      var btn = document.createElement("button");
      btn.id = "elitelab-lang-pill";
      btn.type = "button";
      btn.setAttribute(
        "style",
        "position:fixed;top:16px;right:16px;z-index:9999;display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;background:rgba(10,10,12,0.9);color:#ffffff;font-family:monospace;font-size:11px;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;cursor:pointer;border:1px solid #e831e3;box-shadow:0 8px 24px rgba(0,0,0,0.55);backdrop-filter:blur(10px);"
      );
      btn.addEventListener("click", function () {
        var cur = getLang();
        setLanguageAndApply(cur === "es" ? "en" : "es");
      });
      document.documentElement.appendChild(btn);
    }
    updateFloatingControls(getLang());
  }

  // Intercept localStorage.setItem to react instantly when React toggles idol_fashion_lang
  var origSetItem = window.Storage && window.Storage.prototype && window.Storage.prototype.setItem;
  if (origSetItem) {
    window.Storage.prototype.setItem = function (k, v) {
      origSetItem.apply(this, arguments);
      if (k === STORAGE_KEY && (v === "en" || v === "es")) {
        scheduleApply();
      }
    };
  }

  window.addEventListener("storage", function (ev) {
    if (ev && ev.key === STORAGE_KEY) scheduleApply();
  });

  // Also observe React DOM updates (e.g., Login <-> Register tabs or hydrated content)
  document.addEventListener("DOMContentLoaded", function () {
    try {
      var qs = new URLSearchParams(window.location.search).get("lang");
      if ((qs === "es" || qs === "en") && origSetItem) {
        origSetItem.call(window.localStorage, STORAGE_KEY, qs);
      }
    } catch (e) {}

    mountFallbackLangPill();

    var started = false;
    function finishHydrationWait() {
      if (started) return;
      started = true;
      setTimeout(function () {
        startI18nAfterHydration();
      }, 100);
    }

    function beginHydrationPoll() {
      var pollDeadline = Date.now() + 1500;
      var pollTimer = setInterval(function () {
        if (hasReactHydrated() || Date.now() >= pollDeadline) {
          clearInterval(pollTimer);
          finishHydrationWait();
        }
      }, 50);
    }

    // Hard fallback cap from DOMContentLoaded in case load event stalls
    setTimeout(finishHydrationWait, 2500);

    if (document.readyState === "complete") {
      beginHydrationPoll();
    } else {
      window.addEventListener("load", beginHydrationPoll, { once: true });
    }
  });
})();
