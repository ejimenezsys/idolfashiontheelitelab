(function () {
  "use strict";

  var LOGIN_PATH = "/login/";
  var SESSION_KEY = "elitelab_session";

  function readSession() {
    try {
      var raw = sessionStorage.getItem(SESSION_KEY);
      if (!raw) return null;
      var parsed = JSON.parse(raw);
      if (!parsed || !parsed.email) return null;
      return parsed;
    } catch (e) {
      return null;
    }
  }

  var session = readSession();
  if (!session) {
    window.location.replace(LOGIN_PATH);
    return;
  }

  var I18N = {
    es: {
      pageTitle: "Portal Elite Lab | Dashboard — Idol Fashion",
      kicker: "NODE: MIAMI_LAB_01 // SESIÓN ACTIVA",
      brandTitle: "Idol Fashion · Portal Admin",
      langBtn: "ES / EN",
      logoutBtn: "Cerrar sesión",
      heroKicker: "Acceso Verificado // Elite Lab OS",
      heroTitle: "Panel Operativo Elite Lab",
      heroSub: "Control centralizado de campañas, registros de modelos NYFW 2027, portafolios y entrega de sesiones.",
      userLabel: "Sesión activa:",
      c1Kicker: "CRM Oficial // Subcuenta g24YqnAmmiDMXcQeY18r",
      c1Title: "CRM IDOL JOSE (GoHighLevel)",
      c1Desc: "Consulta los contactos entrantes de idolfashiontheelitelab.com en la subcuenta g24YqnAmmiDMXcQeY18r. Etiquetas aisladas por formulario: sitio-idolfashiontheelitelab, form-elitelab-home-aplicacion y form-elitelab-bootcamp-nyfw2027 (bootcamp-asisto / bootcamp-info).",
      c1Btn: "Abrir CRM IDOL JOSE →",
      c2Kicker: "Campaña Activa // 8–10 Feb 2027",
      c2Title: "NYFW Model Bootcamp 2027",
      c2Desc: "Landing bilingüe ES/EN con itinerario completo de 3 días en Nueva York, flyer oficial y formulario conectado al CRM con botones ASISTO e INFO.",
      c2Btn: "Ver /bootcamp →",
      c3Kicker: "Portafolios & Kits // $450 USD",
      c3Title: "Model Portfolios & Caso Valeria",
      c3Desc: "Vitrina de infraestructura digital para modelos y diseñadores, más el caso de estudio optimizado de Valeria Cannavó.",
      c3Btn1: "Abrir Portfolios →",
      c3Btn2: "Caso Valeria Cannavó →",
      c4Kicker: "Módulo Clientes // Download My Photos",
      c4Title: "Entrega de Fotos & Sesiones",
      c4Desc: "Módulo listo para conectar carpetas privadas por modelo (Drive/R2/galerías) tras completar la migración de Vercel. Soporte directo vía WhatsApp +1 (786) 647-5982.",
      c4Btn: "Soporte WhatsApp Lab →",
      footerCopy: "Idol Fashion: The Elite Lab · Portal Privado",
      footerHome: "Inicio Público"
    },
    en: {
      pageTitle: "Elite Lab Portal | Dashboard — Idol Fashion",
      kicker: "NODE: MIAMI_LAB_01 // ACTIVE SESSION",
      brandTitle: "Idol Fashion · Admin Portal",
      langBtn: "EN / ES",
      logoutBtn: "Sign Out",
      heroKicker: "Verified Access // Elite Lab OS",
      heroTitle: "Elite Lab Operations Dashboard",
      heroSub: "Central hub for NYFW 2027 Bootcamp intake, model portfolios, CRM routing, and client photo delivery.",
      userLabel: "Signed in as:",
      c1Kicker: "Official CRM // Subaccount g24YqnAmmiDMXcQeY18r",
      c1Title: "IDOL JOSE CRM (GoHighLevel)",
      c1Desc: "Review incoming idolfashiontheelitelab.com leads in subaccount g24YqnAmmiDMXcQeY18r. Isolated tags per form: sitio-idolfashiontheelitelab, form-elitelab-home-aplicacion, and form-elitelab-bootcamp-nyfw2027 (bootcamp-asisto / bootcamp-info).",
      c1Btn: "Open IDOL JOSE CRM →",
      c2Kicker: "Active Campaign // Feb 8–10, 2027",
      c2Title: "NYFW Model Bootcamp 2027",
      c2Desc: "Bilingual ES/EN landing with the 3-day New York itinerary, official flyer, and CRM-connected ASISTO / INFO intake form.",
      c2Btn: "Open /bootcamp →",
      c3Kicker: "Portfolios & Kits // $450 USD",
      c3Title: "Model Portfolios & Valeria Case",
      c3Desc: "Digital infrastructure showcase for models and designers, plus the WebP-optimized Valeria Cannavó case study.",
      c3Btn1: "Open Portfolios →",
      c3Btn2: "Valeria Case Study →",
      c4Kicker: "Client Delivery // Download My Photos",
      c4Title: "Photo Sessions & Delivery",
      c4Desc: "Ready to attach private per-model photo folders (Drive/R2) following the Vercel migration. Direct desk via WhatsApp +1 (786) 647-5982.",
      c4Btn: "WhatsApp Lab Desk →",
      footerCopy: "Idol Fashion: The Elite Lab · Private Portal",
      footerHome: "Public Home"
    }
  };

  var currentLang = "es";
  var userEl = document.getElementById("session-user");
  var logoutBtn = document.getElementById("logout-btn");
  var langToggle = document.getElementById("lang-toggle");
  var shell = document.getElementById("dashboard-shell");

  if (userEl) {
    userEl.textContent = (session.name || "Admin") + " (" + session.email + ")";
  }
  if (shell) {
    shell.hidden = false;
  }

  function applyLanguage(lang) {
    currentLang = lang === "en" ? "en" : "es";
    var dict = I18N[currentLang];
    document.documentElement.setAttribute("lang", currentLang);
    document.title = dict.pageTitle;
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var k = el.getAttribute("data-i18n");
      if (dict[k]) el.textContent = dict[k];
    });
    if (langToggle) {
      langToggle.setAttribute("aria-pressed", currentLang === "en" ? "true" : "false");
    }
  }

  if (logoutBtn) {
    logoutBtn.addEventListener("click", function () {
      try { sessionStorage.removeItem(SESSION_KEY); } catch (e) {}
      window.location.href = LOGIN_PATH;
    });
  }

  if (langToggle) {
    langToggle.addEventListener("click", function () {
      var next = currentLang === "es" ? "en" : "es";
      try { localStorage.setItem("idol_fashion_lang", next); } catch (e) {}
      applyLanguage(next);
    });
  }

  var initialDashLang = "es";
  try {
    var savedDashLang = localStorage.getItem("idol_fashion_lang");
    if (savedDashLang === "en" || savedDashLang === "es") initialDashLang = savedDashLang;
  } catch (e) {}
  applyLanguage(initialDashLang);
})();
