# Auditoría Pre-DNS y Guía de Migración — `idolfashiontheelitelab.com`

**Fecha de escaneo y respaldo:** 7 de diciembre de 2026  
**Origen escaneado:** `https://www.idolfashiontheelitelab.com/` (Vercel · Next.js App Router + Turbopack · Deployment `dpl_4YD9DaX4XGHg3rjGoSPzEJduo1zV`)  
**Repositorio destino:** `https://github.com/ejimenezsys/idolfashiontheelitelab` (rama `main`)

---

## 1. Snapshot DNS y WHOIS (Antes del cambio de DNS)

| Campo | Valor observado |
|---|---|
| **Registrar** | `GoDaddy.com, LLC` (IANA ID `146`) |
| **Creación / Expiración** | `2026-05-05` → `2027-05-05` |
| **DNSSEC** | `unsigned` |
| **Nameservers actuales** | `ns1.vercel-dns.com`, `ns2.vercel-dns.com` |
| **SOA** | `ns1.vercel-dns.com. hostmaster.nsone.net. 1778212724 43200 7200 1209600 600` |
| **Registro `A` (`@` raíz)** | `216.150.1.1`, `216.150.1.129` |
| **Registro `A` (`www`)** | `216.150.16.193`, `216.150.16.129` |
| **Registros `AAAA` / `CNAME` (`@`)** | Ninguno |
| **Registros `MX` / `TXT` (SPF/DMARC)** | Ninguno en raíz ni subdominios estándar (`mail`, `webmail`, `smtp`, `imap`, `pop`, `_dmarc`, `autodiscover`, `cpanel`, `ftp`) |
| **Registros `CAA`** | `0 issue "sectigo.com"`, `0 issue "pki.goog"`, `0 issue "letsencrypt.org"` |

> **Nota de seguridad DNS:** No se detectaron registros `MX` ni correo corporativo activo en DNS público. Antes de cambiar los Nameservers en GoDaddy a Cloudflare, confirma visualmente en el panel de Vercel DNS que no exista ningún registro oculto o personalizado que quieras conservar.

---

## 2. Inventario del Sitio Respaldado

### Páginas HTML (6 páginas públicas + redirección `/dashboard`)
- `/` → `index.html` (Home, System Intake bilingüe EN/ES, formulario de aplicación con firma digital y acceso directo a `/bootcamp/`)
- `/bootcamp` → `bootcamp/index.html` (Landing bilingüe ES/EN NYFW Model Bootcamp 2027, 8–10 feb 2027 en Nueva York, conectada al CRM IDOL JOSE `g24YqnAmmiDMXcQeY18r`)
- `/model-portfolios` → `model-portfolios/index.html` (Portafolios de modelos, paquetes y showcase)
- `/models/valeria-cannavo` → `models/valeria-cannavo/index.html` (Caso de estudio Valeria Cannavó)
- `/login` → `login/index.html` (Portal de acceso / login + registro)
- `/register` → `register/index.html` (Portal de acceso en pestaña de registro)
- `/dashboard` → `dashboard/index.html` (En Vercel devolvía `307` → `/login`; se configuró redirección limpia a `/login/`)

### Assets, Media y Chunks Respaldados
- **Chunks Next.js (`_next/static/chunks/`):** 18 archivos (16 `.js` + 2 `.css`), limpios de `?dpl=...`.
- **Fuentes (`_next/static/media/`):** 20 archivos `.woff2` y `.ttf` (incluyendo `Domica Sauvage_Regular-s.p.0a7xwtgj8wdo~.ttf`).
- **Imágenes y SVG:** `noise.svg`, `opengraph-image.png`, `assets/logo.png`, `assets/og-image.png`.
- **Videos (`videos/`):**
  - `videos/fashion-idol.mp4` (~17.19 MB)
  - `videos/hero-model-portfolios.mp4` (~5.08 MB)
  - `videos/los-angeles.mp4` (~16.36 MB)
- **Galería Valeria Cannavó (`assets/models/valeria-cannavo/`):**
  - Optimizada de `36.72 MB` (`.jpg`) a **`0.92 MB`** en `.webp` (`<300 KB` por imagen): `hero.webp`, `gallery-2.webp` a `gallery-8.webp`.
- **Poster Hero:** `assets/20250913_154417.jpg` (`107.7 KB`, extraído de `videos/fashion-idol.mp4`).

### Archivos que devolvían HTTP 404 en el origen Vercel (ya reparados)
Los 9 enlaces rotos heredados de Vercel fueron corregidos en los HTML y chunks JS:
- `/assets/models/valeria-cannavo/gallery-1.jpg` → mapeado a `/assets/models/valeria-cannavo/hero.webp`
- `/assets/20250913_154417.jpg` → generado y optimizado (`107.7 KB`)
- `/assets/DFW_9TH_PROMO_1304_b.mp4`, `_c.mp4`, `/assets/lv_0_20251013183505.mp4` → mapeados a `/videos/fashion-idol.mp4`, `/videos/hero-model-portfolios.mp4` y `/videos/los-angeles.mp4`
- `/assets/VID_20260415_193956_845.mp4`, `194015_223.mp4`, `VID-20260413-WA0050.mp4`, `WA0012.mp4` → mapeados a los videos activos `/videos/hero-model-portfolios.mp4`, `/videos/fashion-idol.mp4` y `/videos/los-angeles.mp4`

---

## 3. Endpoints Backend Detectados y Comportamiento en Hosting Estático

El código compilado en Vercel llamaba a 4 rutas `/api/*`. Mediante `<script id="elitelab-static-shim">` inyectado en los 5 HTML, cada uno quedó resuelto así:

| Endpoint original | Qué hacía en Vercel | Cómo opera ahora |
|---|---|---|
| `POST /api/forms/submit` | Guardaba aplicaciones + firma PNG (`ELITE-LAB-2026-...`) | Redirige al endpoint aislado `https://agenciaprosperia.com/api/idoljose/forms/submit` hacia la subcuenta `g24YqnAmmiDMXcQeY18r` con etiquetas `idol-jose`, `sitio-idolfashiontheelitelab`, `form-elitelab-home-aplicacion` (o `form-elitelab-bootcamp-nyfw2027`), sin mezclar `doral-fw`. |
| `POST /api/checkout` | Usaba Stripe **en modo prueba** (`pk_test_51TOkPM...`) | Redirige al WhatsApp Concierge (`https://wa.me/17866475982`) con el nombre y monto del paquete prellenado hasta conectar Stripe Live. |
| `POST /api/auth/login` | Login de portal cliente (`/dashboard`) | Responde JSON limpio (`503`) indicando migración de infraestructura y contacto WhatsApp `+1 (786) 647-5982`. |
| `POST /api/auth/register` | Registro de portal cliente | Responde JSON limpio (`503`) invitando a usar el formulario principal o WhatsApp `+1 (786) 647-5982`. |

> **Regla `BRIEF_IDOL_JOSE.md`:** Se dejó `<!-- PENDIENTE DE PERMISO: Analítica GA4, Crédito Agencia Prosper IA y Sitebot -->` en las páginas sin agregar GA4, Sitebot ni crédito en footer hasta tener permiso escrito de IDOL José.

---

## 4. Estado Actual de Producción (GoDaddy → Cloudflare → Coolify)

- **GoDaddy Nameservers:** `andy.ns.cloudflare.com`, `joyce.ns.cloudflare.com` (propagado).
- **Cloudflare DNS (`8` de `200` registros):**
  - Se eliminaron `194` registros basura de Vercel (`193` `A` `216.150.*` + `1` `CNAME` `_domainconnect.vercel-dns.com`).
  - Se configuraron `A` `@` → `147.79.74.42` (`proxied=True`) y `A` `www` → `147.79.74.42` (`proxied=True`).
  - Se conservaron los `3` `CAA` y los `3` registros de correo saliente Resend/SES (`send.`).
- **Coolify (`147.79.74.42`):** Recurso estático conectado a `https://github.com/ejimenezsys/idolfashiontheelitelab` (rama `main`, Publish Directory `/`, dominios `https://idolfashiontheelitelab.com,https://www.idolfashiontheelitelab.com`).
