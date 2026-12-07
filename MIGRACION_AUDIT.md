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

### Páginas HTML (5 páginas públicas + redirección `/dashboard`)
- `/` → `index.html` (Home, System Intake bilingüe EN/ES, formulario de aplicación con firma digital)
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
  - `hero.jpg`, `gallery-2.jpg`, `gallery-3.jpg`, `gallery-4.jpg`, `gallery-5.jpg`, `gallery-6.jpg`, `gallery-7.jpg`, `gallery-8.jpg`.

### Archivos que ya devolvían HTTP 404 en el origen Vercel
Estos archivos estaban referenciados en el código compilado de Vercel pero ya devolvían `404` en el sitio original:
- `/assets/models/valeria-cannavo/gallery-1.jpg`
- `/assets/20250913_154417.jpg`
- `/assets/DFW_9TH_PROMO_1304_b.mp4`
- `/assets/DFW_9TH_PROMO_1304_c.mp4`
- `/assets/lv_0_20251013183505.mp4`
- `/assets/VID-20260413-WA0012.mp4`
- `/assets/VID-20260413-WA0050.mp4`
- `/assets/VID_20260415_193956_845.mp4`
- `/assets/VID_20260415_194015_223.mp4`

---

## 3. Endpoints Backend Detectados y Comportamiento en Hosting Estático

El código compilado en Vercel llamaba a 4 rutas `/api/*`. Mediante `<script id="elitelab-static-shim">` inyectado en los 5 HTML, cada uno quedó resuelto así:

| Endpoint original | Qué hacía en Vercel | Cómo opera ahora |
|---|---|---|
| `POST /api/forms/submit` | Guardaba aplicaciones + firma PNG (`ELITE-LAB-2026-...`) | Redirige automáticamente a `https://agenciaprosperia.com/api/doralfashionweek/forms/submit` (activo con CORS). |
| `POST /api/checkout` | Usaba Stripe **en modo prueba** (`pk_test_51TOkPM...`) | Redirige al WhatsApp Concierge (`https://wa.me/17866475982`) con el nombre y monto del paquete prellenado hasta conectar Stripe Live. |
| `POST /api/auth/login` | Login de portal cliente (`/dashboard`) | Responde JSON limpio (`503`) indicando migración de infraestructura y contacto WhatsApp `+1 (786) 647-5982`. |
| `POST /api/auth/register` | Registro de portal cliente | Responde JSON limpio (`503`) invitando a usar el formulario principal o WhatsApp `+1 (786) 647-5982`. |

> **Regla `BRIEF_IDOL_JOSE.md`:** Se dejó `<!-- PENDIENTE DE PERMISO: Analítica GA4, Crédito Agencia Prosper IA y Sitebot -->` en las páginas sin agregar GA4, Sitebot ni crédito en footer hasta tener permiso escrito de IDOL José.

---

## 4. Pasos para Completar el Cambio (GoDaddy → Cloudflare → Coolify)

### Paso A — Agregar dominio en Cloudflare
1. En Cloudflare, haz clic en **Add a site** → `idolfashiontheelitelab.com` (plan Free).
2. Configura los registros DNS apuntando a la IP pública de tu servidor Coolify:
   - `A` | `@` | `<IP_SERVIDOR_COOLIFY>` | Proxy **Activado (Nube naranja)**
   - `A` (o `CNAME`) | `www` | `<IP_SERVIDOR_COOLIFY>` (o `idolfashiontheelitelab.com`) | Proxy **Activado (Nube naranja)**
3. En **SSL/TLS → Overview**, selecciona **Full (strict)** (o **Full** mientras Coolify emite el certificado Let's Encrypt).

### Paso B — Cambiar Nameservers en GoDaddy
1. Entra a **GoDaddy → My Domains → `idolfashiontheelitelab.com` → DNS → Nameservers**.
2. Cambia `ns1.vercel-dns.com` / `ns2.vercel-dns.com` por los **2 Nameservers asignados por Cloudflare** (ej. `*.ns.cloudflare.com`).
3. Guarda y espera la propagación (normalmente 5–30 minutos).

### Paso C — Crear el proyecto en Coolify
1. En Coolify: **+ Add Resource → Public Repository**.
2. URL del repositorio: `https://github.com/ejimenezsys/idolfashiontheelitelab`
3. Rama: `main`
4. **Build Pack:** `Static` (o Nginx estático) · **Publish Directory:** `/`
5. **Domains:** `https://idolfashiontheelitelab.com,https://www.idolfashiontheelitelab.com`
6. Haz clic en **Deploy** y verifica que `https://www.idolfashiontheelitelab.com/` cargue con SSL válido desde Coolify.
