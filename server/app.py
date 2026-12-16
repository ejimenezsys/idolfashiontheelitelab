"""IDOL AI Studio + Static Elite Lab Server (FastAPI + Gemini Image & Copy + SQLite)."""

import asyncio
import base64
from concurrent.futures import ThreadPoolExecutor
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formataddr, formatdate, make_msgid
import hashlib
import hmac
import io
import json
import mimetypes
import os
from pathlib import Path
import secrets
import smtplib
import sqlite3
import threading
import time
from typing import Any, Dict, List, Optional, Tuple
import urllib.error
import urllib.parse
import urllib.request
import uuid

from fastapi import BackgroundTasks, FastAPI, HTTPException, Query, Request
from fastapi.responses import FileResponse, JSONResponse, Response
from PIL import Image, ImageOps

APP_DIR = Path(__file__).resolve().parent.parent


def _resolve_data_dir() -> str:
    cand = os.environ.get("IDOL_DATA_DIR", "/data")
    try:
        os.makedirs(os.path.join(cand, "uploads"), exist_ok=True)
        os.makedirs(os.path.join(cand, "outputs"), exist_ok=True)
        return cand
    except OSError:
        fallback = "/tmp/idol_studio_data"
        os.makedirs(os.path.join(fallback, "uploads"), exist_ok=True)
        os.makedirs(os.path.join(fallback, "outputs"), exist_ok=True)
        return fallback


DATA_DIR = _resolve_data_dir()
UPLOADS_DIR = os.path.join(DATA_DIR, "uploads")
OUTPUTS_DIR = os.path.join(DATA_DIR, "outputs")
DB_PATH = os.path.join(DATA_DIR, "idol_studio.db")

_SESSION_COOKIE = "idol_studio_sid"
_SESSION_TTL_SEC = 30 * 24 * 3600
_MAX_IMAGE_BYTES = 8 * 1024 * 1024
_IMAGE_MODELS = ("gemini-3.1-flash-image", "gemini-2.5-flash-image")
_TEXT_MODEL = "gemini-2.5-flash"

_EXECUTOR = ThreadPoolExecutor(max_workers=6)
_RATE_LOCK = threading.Lock()
_RATE_BUCKETS: Dict[str, List[float]] = {}

_BLOCKED_PREFIXES = (
    "/server",
    "/data",
    "/.git",
    "/.env",
    "/dockerfile",
    "/requirements.txt",
    "/.dockerignore",
)
_BLOCKED_EXTS = (".py", ".pyc", ".db", ".sqlite", ".sqlite3", ".env")

_ALLOWED_SECRET_KEYS = {
    "GEMINI_API_KEY",
    "GHL_IDOLJOSE_LOCATION_ID",
    "GHL_IDOLJOSE_PRIVATE_TOKEN",
    "SMTP_HOST",
    "SMTP_PORT",
    "SMTP_USER",
    "SMTP_PASSWORD",
    "STRIPE_SECRET_KEY",
}

STUDIO_PRESETS: List[Dict[str, Any]] = [
    {
        "id": "nyfw_runway",
        "name_es": "NYFW Runway",
        "name_en": "NYFW Runway",
        "tag_es": "Alta Costura",
        "tag_en": "Haute Couture",
        "desc_es": "Pasarela de alta costura con iluminación dramática de Nueva York.",
        "desc_en": "High-fashion New York runway look with dramatic directional spotlighting.",
        "preview_url": "/studio/assets/case1-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: New York Fashion Week minimalist luxury runway with a sleek obsidian charcoal architectural "
            "catwalk, dramatic theatrical spotlighting and crisp rim highlights, subtle soft atmospheric depth in the background."
        ),
    },
    {
        "id": "doral_editorial",
        "name_es": "Doral Editorial",
        "name_en": "Doral Editorial",
        "tag_es": "Portada",
        "tag_en": "Cover Story",
        "desc_es": "Portada de revista de lujo en estudio arquitectónico cálido.",
        "desc_en": "Luxury fashion magazine cover portrait in a warm architectural studio.",
        "preview_url": "/studio/assets/hero-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Warm minimalist luxury fashion editorial studio with sculptural limestone walls, "
            "champagne golden-hour key light, refined editorial color grading, zero studio gear visible."
        ),
    },
    {
        "id": "atelier_couture",
        "name_es": "Atelier Couture",
        "name_en": "Atelier Couture",
        "tag_es": "Atelier",
        "tag_en": "Atelier",
        "desc_es": "Sesión íntima en atelier europeo con luz natural lateral.",
        "desc_en": "Intimate European couture atelier session with soft sculpted daylight.",
        "preview_url": "/studio/assets/hero-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Refined European haute couture atelier with tall cream linen drapes, parquet floor, "
            "soft natural window sidelight illuminating fabric drape and silhouette."
        ),
    },
    {
        "id": "studio_minimal",
        "name_es": "Estudio Minimal",
        "name_en": "Minimal Studio",
        "tag_es": "E-Commerce",
        "tag_en": "E-Commerce",
        "desc_es": "Ciclorama marfil limpio de alto lujo listo para tienda online.",
        "desc_en": "Clean warm-ivory seamless cyclorama for luxury e-commerce catalogs.",
        "preview_url": "/studio/assets/hero-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Ultra-clean warm ivory seamless studio cyclorama with commercial luxury e-commerce softbox lighting, "
            "true-to-life textile detail and natural subtle floor shadow."
        ),
    },
    {
        "id": "marble_luxury",
        "name_es": "Mármol Lujo",
        "name_en": "Marble Luxury",
        "tag_es": "Campaña VIP",
        "tag_en": "VIP Campaign",
        "desc_es": "Arquitectura en mármol travertino y acentos dorados cálidos.",
        "desc_en": "Sculptural travertine marble salon with warm champagne accents.",
        "preview_url": "/studio/assets/case2-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Opulent minimalist salon of honed cream travertine marble columns and warm brushed champagne stone, "
            "soft architectural sunlight casting crisp editorial shadows."
        ),
    },
    {
        "id": "miami_resort",
        "name_es": "Miami Resort",
        "name_en": "Miami Resort",
        "tag_es": "Resort & Sol",
        "tag_en": "Resort Sun",
        "desc_es": "Exterior luminoso mediterráneo de lujo con brisa cálida.",
        "desc_en": "Sunlit luxury Mediterranean terrace in Miami with golden breeze.",
        "preview_url": "/studio/assets/case2-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Sunlit private Miami luxury villa courtyard with pale limestone, serene resort pool reflection softly blurred, "
            "golden Mediterranean afternoon light."
        ),
    },
    {
        "id": "casual_model",
        "name_es": "Modelo Casual",
        "name_en": "Casual Lookbook",
        "tag_es": "Instagram",
        "tag_en": "Instagram",
        "desc_es": "Lookbook natural y cercano ideal para Instagram y WhatsApp.",
        "desc_en": "Effortless, approachable lookbook aesthetic built for Instagram and WhatsApp.",
        "preview_url": "/studio/assets/case3-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Chic boutique gallery interior with warm natural daylight, effortless candid editorial pose "
            "that feels authentic for luxury social commerce."
        ),
    },
    {
        "id": "flat_lay",
        "name_es": "Flat Lay Boutique",
        "name_en": "Boutique Flat Lay",
        "tag_es": "Sin Modelo",
        "tag_en": "No Model",
        "desc_es": "Composición cenital sobre piedra/lino con estilismo minimalista.",
        "desc_en": "Overhead editorial still life on textured linen and travertine without a model.",
        "preview_url": "/studio/assets/case1-before.webp",
        "is_product_only": True,
        "prompt": (
            "Setting: High-fashion overhead flat-lay still-life photography on raw ivory linen and travertine slab, "
            "soft natural directional studio light, subtle minimalist editorial styling shadow, NO human model."
        ),
    },
    {
        "id": "street_luxury",
        "name_es": "Street Luxury",
        "name_en": "Street Luxury",
        "tag_es": "Editorial Urbano",
        "tag_en": "Urban Editorial",
        "desc_es": "Editorial urbano frente a arquitectura clásica de Manhattan.",
        "desc_en": "Urban street-style editorial against classic Manhattan limestone architecture.",
        "preview_url": "/studio/assets/case3-after.webp",
        "is_product_only": False,
        "prompt": (
            "Setting: Luxury street-style editorial campaign photographed outside classic Manhattan limestone townhouses "
            "during soft golden hour, crisp medium-format shallow depth of field."
        ),
    },
]
_PRESET_MAP: Dict[str, Dict[str, Any]] = {p["id"]: p for p in STUDIO_PRESETS}


def _db_conn() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH, timeout=30, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def _init_db() -> None:
    with _db_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS studio_settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL DEFAULT '',
                updated_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS studio_users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                full_name TEXT NOT NULL DEFAULT '',
                brand_name TEXT NOT NULL DEFAULT '',
                password_hash TEXT NOT NULL,
                credits INTEGER NOT NULL DEFAULT 2,
                plan TEXT NOT NULL DEFAULT 'free',
                created_at INTEGER NOT NULL,
                updated_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS studio_sessions (
                token TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                expires_at INTEGER NOT NULL,
                created_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS studio_generations (
                id TEXT PRIMARY KEY,
                user_id INTEGER NOT NULL,
                preset_id TEXT NOT NULL,
                aspect_ratio TEXT NOT NULL,
                language TEXT NOT NULL,
                model_vibe TEXT NOT NULL,
                input_path TEXT NOT NULL,
                output_path TEXT NOT NULL,
                product_name TEXT NOT NULL DEFAULT '',
                description TEXT NOT NULL DEFAULT '',
                styling_notes TEXT NOT NULL DEFAULT '',
                social_caption TEXT NOT NULL DEFAULT '',
                hashtags_json TEXT NOT NULL DEFAULT '[]',
                model_used TEXT NOT NULL DEFAULT '',
                duration_ms INTEGER NOT NULL DEFAULT 0,
                created_at INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS studio_demo_leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL,
                country_code TEXT NOT NULL DEFAULT '+1',
                phone TEXT NOT NULL DEFAULT '',
                business_type TEXT NOT NULL DEFAULT '',
                notes TEXT NOT NULL DEFAULT '',
                created_at INTEGER NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_studio_sessions_user ON studio_sessions(user_id);
            CREATE INDEX IF NOT EXISTS idx_studio_gen_user_created ON studio_generations(user_id, created_at DESC);
            """
        )
        conn.commit()


_init_db()


def _cfg(key: str, default: str = "") -> str:
    env_val = (os.environ.get(key) or "").strip()
    if env_val:
        return env_val
    with _db_conn() as conn:
        row = conn.execute("SELECT value FROM studio_settings WHERE key = ?", (key,)).fetchone()
        if row and str(row["value"] or "").strip():
            return str(row["value"]).strip()
    return default


def _normalize_email(raw: str) -> str:
    return (raw or "").strip().lower()[:160]


def _client_ip(request: Request) -> str:
    cf = (request.headers.get("CF-Connecting-IP") or "").strip()
    if cf:
        return cf
    xff = (request.headers.get("X-Forwarded-For") or "").split(",")[0].strip()
    if xff:
        return xff
    return request.client.host if request.client else "unknown"


def _rate_limited(bucket_key: str, max_hits: int, window_sec: int) -> bool:
    now = time.time()
    cutoff = now - window_sec
    with _RATE_LOCK:
        arr = [ts for ts in _RATE_BUCKETS.get(bucket_key, []) if ts >= cutoff]
        if len(arr) >= max_hits:
            _RATE_BUCKETS[bucket_key] = arr
            return True
        arr.append(now)
        _RATE_BUCKETS[bucket_key] = arr
        return False


def _hash_password(password: str, salt: Optional[str] = None) -> str:
    use_salt = salt or secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), use_salt.encode("utf-8"), 120000)
    return f"pbkdf2_sha256${use_salt}${base64.b64encode(dk).decode('ascii')}"


def _verify_password(password: str, stored: str) -> bool:
    parts = (stored or "").split("$")
    if len(parts) != 3 or parts[0] != "pbkdf2_sha256":
        return False
    expected = _hash_password(password, parts[1])
    return hmac.compare_digest(expected, stored)


def _require_admin(request: Request) -> None:
    expected = _cfg("IDOL_STUDIO_ADMIN_KEY")
    provided = (request.headers.get("X-Admin-Key") or "").strip()
    if not expected or not hmac.compare_digest(expected, provided):
        raise HTTPException(status_code=403, detail="Unauthorized admin key")


def _extract_token(request: Request, query_token: str = "") -> str:
    if query_token.strip():
        return query_token.strip()
    auth = (request.headers.get("Authorization") or "").strip()
    if auth.lower().startswith("bearer "):
        return auth[7:].strip()
    return (request.cookies.get(_SESSION_COOKIE) or "").strip()


def _get_session_user(request: Request, query_token: str = "") -> Optional[Dict[str, Any]]:
    tok = _extract_token(request, query_token)
    if not tok:
        return None
    now = int(time.time())
    with _db_conn() as conn:
        row = conn.execute(
            """
            SELECT u.id, u.email, u.full_name, u.brand_name, u.credits, u.plan, u.created_at
            FROM studio_sessions s
            JOIN studio_users u ON u.id = s.user_id
            WHERE s.token = ? AND s.expires_at > ?
            """,
            (tok, now),
        ).fetchone()
    if not row:
        return None
    return {
        "id": int(row["id"]),
        "email": row["email"],
        "full_name": row["full_name"],
        "brand_name": row["brand_name"],
        "credits": int(row["credits"]),
        "plan": row["plan"],
        "created_at": int(row["created_at"]),
    }


def _create_session(user_id: int) -> str:
    tok = secrets.token_urlsafe(32)
    now = int(time.time())
    with _db_conn() as conn:
        conn.execute(
            "INSERT INTO studio_sessions (token, user_id, expires_at, created_at) VALUES (?, ?, ?, ?)",
            (tok, user_id, now + _SESSION_TTL_SEC, now),
        )
        conn.commit()
    return tok


def _set_session_cookie(resp: JSONResponse, token: str) -> None:
    resp.set_cookie(
        key=_SESSION_COOKIE,
        value=token,
        max_age=_SESSION_TTL_SEC,
        httponly=True,
        samesite="lax",
        secure=True,
        path="/",
    )


def _normalize_input_image(raw_b64: str) -> Tuple[bytes, str]:
    clean = raw_b64.strip()
    if "," in clean and clean.lower().startswith("data:"):
        clean = clean.split(",", 1)[1]
    try:
        raw_bytes = base64.b64decode(clean, validate=True)
    except Exception:
        raise HTTPException(status_code=400, detail="Formato base64 de imagen inválido.")
    if len(raw_bytes) == 0 or len(raw_bytes) > _MAX_IMAGE_BYTES:
        raise HTTPException(status_code=400, detail="La imagen debe pesar entre 1 KB y 8 MB.")
    try:
        with Image.open(io.BytesIO(raw_bytes)) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((1400, 1400), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=88, optimize=True)
            norm_bytes = buf.getvalue()
            return norm_bytes, "image/jpeg"
    except Exception:
        raise HTTPException(status_code=400, detail="No se pudo procesar la imagen. Usa JPG, PNG o WEBP válido.")


def _gemini_call_image_models(api_key: str, parts: List[Dict[str, Any]]) -> Tuple[bytes, str]:
    last_err = "No se pudo generar la imagen."
    for model in _IMAGE_MODELS:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        payload = {
            "contents": [{"parts": parts}],
            "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]},
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=95) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            for cand in body.get("candidates") or []:
                for part in cand.get("content", {}).get("parts", []):
                    inline = part.get("inlineData") or part.get("inline_data")
                    if inline and inline.get("data"):
                        raw_out = base64.b64decode(inline["data"])
                        with Image.open(io.BytesIO(raw_out)) as im:
                            im = im.convert("RGB")
                            out_buf = io.BytesIO()
                            im.save(out_buf, format="JPEG", quality=92, optimize=True)
                        return out_buf.getvalue(), model
            last_err = f"{model}: respuesta sin imagen"
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", "replace")
            try:
                err_json = json.loads(err_body)
                msg = err_json.get("error", {}).get("message", f"HTTP {e.code}")
            except Exception:
                msg = f"HTTP {e.code}"
            last_err = f"{model}: {msg}"
            if e.code in (400, 401, 403):
                continue
        except Exception as e:
            last_err = f"{model}: {type(e).__name__}"
    raise RuntimeError(last_err)


def _gemini_generate_image_sync(
    api_key: str,
    input_jpg: bytes,
    preset: Dict[str, Any],
    aspect_ratio: str,
    model_vibe: str,
    custom_prompt: str = "",
) -> Tuple[bytes, str]:
    b64_img = base64.b64encode(input_jpg).decode("ascii")
    ratio_hint = {
        "4:5": "vertical 4:5 Instagram fashion portrait framing",
        "9:16": "tall vertical 9:16 Reels/Stories fashion campaign framing",
        "1:1": "balanced square 1:1 luxury catalog lookbook framing",
    }.get(aspect_ratio, "vertical 4:5 Instagram fashion portrait framing")

    if preset.get("is_product_only") or model_vibe == "product_only":
        subject_instr = (
            "Present THIS EXACT garment as a museum-grade haute couture editorial still-life / boutique flat-lay "
            "composition with zero human model. Keep the exact garment silhouette, seams, buttons, embroidery, print, "
            "color palette, and fabric drape from the reference image."
        )
    elif model_vibe == "editorial_man":
        subject_instr = (
            "Dress a poised high-fashion male runway model wearing THIS EXACT garment from the input photo, "
            "fitted naturally on his tailored silhouette with complementary luxury trousers/footwear where needed. "
            "Strictly preserve every exact garment detail, color, cut, texture, lapel, and print."
        )
    else:
        subject_instr = (
            "Dress a poised high-fashion editorial runway female model wearing THIS EXACT garment from the input photo, "
            "styled effortlessly with tasteful minimalist luxury jewelry/footwear if exposed. "
            "Strictly preserve the exact garment silhouette, color, fabric sheen, embroidery, neckline, seams, and print."
        )

    custom_block = ""
    if custom_prompt:
        custom_block = (
            f"\nSpecific Creative Director Request: {custom_prompt}. "
            f"Apply this request faithfully while keeping the exact garment cut, fabric, and color from the reference image.\n"
        )

    full_prompt = (
        f"You are the Creative Director of IDOL José Haute Couture (New York & Miami).\n"
        f"{subject_instr}\n"
        f"{preset['prompt']}"
        f"{custom_block}\n"
        f"Composition: {ratio_hint}. Medium-format haute couture photography, natural skin texture, crisp fabric physics. "
        f"Pure clean borderless photograph only: strictly NO text, NO typography, NO titles, NO magazine headers, "
        f"NO watermarks, NO logos, NO lighting equipment visible inside the frame."
    )
    return _gemini_call_image_models(
        api_key,
        [{"inlineData": {"mimeType": "image/jpeg", "data": b64_img}}, {"text": full_prompt}],
    )


def _gemini_refine_image_sync(
    api_key: str,
    original_garment_jpg: bytes,
    current_editorial_jpg: bytes,
    instruction: str,
    aspect_ratio: str,
) -> Tuple[bytes, str]:
    ratio_hint = {
        "4:5": "vertical 4:5 Instagram fashion portrait framing",
        "9:16": "tall vertical 9:16 Reels/Stories fashion campaign framing",
        "1:1": "balanced square 1:1 luxury catalog lookbook framing",
    }.get(aspect_ratio, "vertical 4:5 Instagram fashion portrait framing")
    b64_orig = base64.b64encode(original_garment_jpg).decode("ascii")
    b64_curr = base64.b64encode(current_editorial_jpg).decode("ascii")
    prompt = (
        "Image 1 is the authentic original garment reference. Image 2 is the current editorial fashion photograph. "
        f"Edit Image 2 strictly according to this specific instruction from the fashion designer: '{instruction}'. "
        "Keep Image 1's exact garment silhouette, color, fabric texture, seams, and pattern completely faithful while "
        f"executing the requested change cleanly on background, lighting, pose, hair, makeup, footwear, accessories, or framing ({ratio_hint}). "
        "Pure clean borderless photograph only: strictly NO text, NO typography, NO watermarks, NO logos."
    )
    return _gemini_call_image_models(
        api_key,
        [
            {"inlineData": {"mimeType": "image/jpeg", "data": b64_orig}},
            {"inlineData": {"mimeType": "image/jpeg", "data": b64_curr}},
            {"text": prompt},
        ],
    )


def _gemini_transcribe_audio_sync(
    api_key: str,
    audio_bytes: bytes,
    mime_type: str,
    language: str,
) -> str:
    lang_hint = "Spanish or English" if language == "es" else "English or Spanish"
    b64_audio = base64.b64encode(audio_bytes).decode("ascii")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{_TEXT_MODEL}:generateContent?key={api_key}"
    payload = {
        "contents": [
            {
                "parts": [
                    {"inlineData": {"mimeType": mime_type, "data": b64_audio}},
                    {
                        "text": (
                            f"Transcribe this short voice instruction from a fashion designer in {lang_hint}. "
                            "Return ONLY the exact transcribed text cleanly punctuated, with zero quotes, "
                            "zero commentary, and zero prefixes. If silent or unintelligible, return empty string."
                        )
                    },
                ]
            }
        ],
        "generationConfig": {"temperature": 0.1},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=35) as resp:
        body = json.loads(resp.read().decode("utf-8"))
    txt = ""
    for cand in body.get("candidates") or []:
        for part in cand.get("content", {}).get("parts", []):
            if part.get("text"):
                txt += part["text"]
    return txt.strip().strip('"').strip()


def _gemini_generate_copy_sync(
    api_key: str,
    input_jpg: bytes,
    preset: Dict[str, Any],
    language: str,
) -> Dict[str, Any]:
    lang = "es" if language != "en" else "en"
    b64_img = base64.b64encode(input_jpg).decode("ascii")
    if lang == "es":
        prompt = (
            f"Actúa como directora editorial de moda de alta costura para la escena '{preset['name_es']}'. "
            "Analiza esta prenda y entrega ÚNICAMENTE un JSON válido con estas 5 claves en ESPAÑOL elegante de lujo: "
            "product_name (nombre comercial aspiracional corto), "
            "description (descripción persuasiva de 2-3 oraciones resaltando textura, caída y ocasión), "
            "styling_notes (recomendación breve de calzado, joyería y estilismo), "
            "social_caption (caption listo para copiar y pegar en Instagram/WhatsApp con gancho y llamado a la acción sutil), "
            "hashtags (array de 6 hashtags relevantes sin duplicados)."
        )
        fallback = {
            "product_name": f"Pieza Editorial · {preset['name_es']}",
            "description": "Silueta de colección confeccionada para destacar con elegancia arquitectónica y presencia de pasarela.",
            "styling_notes": "Combinar con tacones minimalistas en tono champaña o negro satinado y joyería escultórica sutil.",
            "social_caption": "Del atelier directo a tu próxima gran noche. Disponible bajo pedido y asesoría privada por DM o WhatsApp.",
            "hashtags": ["#IDOLJose", "#AltaCostura", "#TheEliteLab", "#ModaDeLujo", "#DoralFashionWeek", "#EditorialFashion"],
        }
    else:
        prompt = (
            f"Act as a luxury couture fashion editorial director for the '{preset['name_en']}' aesthetic. "
            "Analyze this garment and return ONLY valid JSON with these 5 keys in refined luxury ENGLISH: "
            "product_name (short aspirational commercial title), "
            "description (persuasive 2-3 sentence product copy highlighting drape, texture, and occasion), "
            "styling_notes (concise footwear, jewelry, and styling pairing notes), "
            "social_caption (ready-to-post Instagram/WhatsApp caption with luxury hook and subtle CTA), "
            "hashtags (array of 6 curated fashion hashtags)."
        )
        fallback = {
            "product_name": f"Atelier Piece · {preset['name_en']}",
            "description": "Statement silhouette tailored for effortless movement, elevated texture, and editorial presence.",
            "styling_notes": "Pair with minimalist champagne or obsidian heels and understated sculptural gold accents.",
            "social_caption": "From atelier to editorial spotlight. Private fittings and inquiries open via DM or WhatsApp.",
            "hashtags": ["#IDOLJose", "#HauteCouture", "#TheEliteLab", "#LuxuryFashion", "#NYFWStyle", "#EditorialLook"],
        }

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{_TEXT_MODEL}:generateContent?key={api_key}"
    payload = {
        "contents": [
            {
                "parts": [
                    {"inlineData": {"mimeType": "image/jpeg", "data": b64_img}},
                    {"text": prompt},
                ]
            }
        ],
        "generationConfig": {"responseMimeType": "application/json", "temperature": 0.65},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        txt = ""
        for cand in body.get("candidates") or []:
            for part in cand.get("content", {}).get("parts", []):
                if part.get("text"):
                    txt += part["text"]
        parsed = json.loads(txt.strip())
        if isinstance(parsed, dict) and parsed.get("product_name"):
            tags = parsed.get("hashtags")
            if not isinstance(tags, list):
                tags = fallback["hashtags"]
            return {
                "product_name": str(parsed.get("product_name") or fallback["product_name"])[:160],
                "description": str(parsed.get("description") or fallback["description"])[:900],
                "styling_notes": str(parsed.get("styling_notes") or fallback["styling_notes"])[:600],
                "social_caption": str(parsed.get("social_caption") or fallback["social_caption"])[:900],
                "hashtags": [str(t)[:40] for t in tags[:8]],
            }
    except Exception:
        pass
    return fallback


def _sync_ghl_async(email: str, full_name: str, phone: str, tags: List[str]) -> None:
    token = _cfg("GHL_IDOLJOSE_PRIVATE_TOKEN")
    loc_id = _cfg("GHL_IDOLJOSE_LOCATION_ID", "g24YqnAmmiDMXcQeY18r")
    if not token or not loc_id:
        return

    def _run() -> None:
        parts = (full_name or "").strip().split()
        first_name = parts[0] if parts else ""
        last_name = " ".join(parts[1:]) if len(parts) > 1 else ""
        payload: Dict[str, Any] = {
            "locationId": loc_id,
            "email": email,
            "firstName": first_name,
            "lastName": last_name,
            "tags": tags,
            "source": "idolfashiontheelitelab.com/studio",
        }
        if phone:
            payload["phone"] = phone
        req = urllib.request.Request(
            "https://services.leadconnectorhq.com/contacts/upsert",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {token}",
                "Version": "2021-07-28",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15):
                pass
        except Exception:
            pass

    threading.Thread(target=_run, daemon=True).start()


def _send_email_bg(to_email: str, subject: str, plain: str, html: str) -> None:
    host = _cfg("SMTP_HOST")
    port = int(_cfg("SMTP_PORT", "465") or 465)
    user = _cfg("SMTP_USER")
    password = _cfg("SMTP_PASSWORD")
    if not host or not user or not password or not to_email:
        return
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = formataddr(("IDOL AI Studio · The Elite Lab", user))
    msg["To"] = to_email
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid(domain=user.split("@")[-1])
    msg.attach(MIMEText(plain, "plain", "utf-8"))
    msg.attach(MIMEText(html, "html", "utf-8"))
    try:
        if port == 465:
            with smtplib.SMTP_SSL(host, port, timeout=15) as srv:
                srv.login(user, password)
                srv.sendmail(user, [to_email], msg.as_string())
        else:
            with smtplib.SMTP(host, port, timeout=15) as srv:
                srv.starttls()
                srv.login(user, password)
                srv.sendmail(user, [to_email], msg.as_string())
    except Exception:
        pass


app = FastAPI(title="IDOL Fashion: The Elite Lab + IDOL AI Studio", docs_url=None, redoc_url=None, openapi_url=None)


@app.middleware("http")
async def security_gate(request: Request, call_next):
    low = (request.url.path or "/").lower()
    if any(low == p or low.startswith(p + "/") for p in _BLOCKED_PREFIXES) or low.endswith(_BLOCKED_EXTS):
        return JSONResponse({"detail": "Not Found"}, status_code=404)
    return await call_next(request)


@app.get("/api/idol-studio/health")
async def studio_health():
    return {
        "ok": True,
        "gemini_configured": bool(_cfg("GEMINI_API_KEY")),
        "presets_count": len(STUDIO_PRESETS),
        "image_model": _IMAGE_MODELS[0],
        "text_model": _TEXT_MODEL,
    }


@app.get("/api/idol-studio/presets")
async def studio_presets():
    public_presets = [
        {k: v for k, v in p.items() if k != "prompt"}
        for p in STUDIO_PRESETS
    ]
    return {"ok": True, "presets": public_presets}


@app.post("/api/idol-studio/auth/register")
async def studio_register(request: Request):
    ip = _client_ip(request)
    if _rate_limited(f"reg:{ip}", max_hits=10, window_sec=600):
        raise HTTPException(status_code=429, detail="Demasiados registros desde esta IP. Intenta en unos minutos.")
    try:
        body = await request.json()
    except Exception:
        body = {}
    email = _normalize_email(str(body.get("email") or ""))
    password = str(body.get("password") or "")
    full_name = str(body.get("full_name") or "").strip()[:120]
    brand_name = str(body.get("brand_name") or "").strip()[:120]

    if not email or "@" not in email or "." not in email.split("@")[-1]:
        raise HTTPException(status_code=400, detail="Ingresa un correo electrónico válido.")
    if len(password) < 6:
        raise HTTPException(status_code=400, detail="La contraseña debe tener al menos 6 caracteres.")

    now = int(time.time())
    pw_hash = _hash_password(password)
    try:
        with _db_conn() as conn:
            cur = conn.execute(
                """
                INSERT INTO studio_users (email, full_name, brand_name, password_hash, credits, plan, created_at, updated_at)
                VALUES (?, ?, ?, ?, 2, 'free', ?, ?)
                """,
                (email, full_name, brand_name, pw_hash, now, now),
            )
            user_id = int(cur.lastrowid)
            conn.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Ese correo ya está registrado. Inicia sesión para entrar a tu estudio.")

    token = _create_session(user_id)
    _sync_ghl_async(email, full_name or brand_name or email, "", ["idol-jose", "sitio-idolfashiontheelitelab", "idol-ai-studio-signup"])
    resp = JSONResponse(
        {
            "ok": True,
            "token": token,
            "user": {
                "id": user_id,
                "email": email,
                "full_name": full_name,
                "brand_name": brand_name,
                "credits": 2,
                "plan": "free",
            },
        }
    )
    _set_session_cookie(resp, token)
    return resp


@app.post("/api/idol-studio/auth/login")
async def studio_login(request: Request):
    ip = _client_ip(request)
    if _rate_limited(f"login:{ip}", max_hits=15, window_sec=600):
        raise HTTPException(status_code=429, detail="Demasiados intentos. Espera unos minutos.")
    try:
        body = await request.json()
    except Exception:
        body = {}
    email = _normalize_email(str(body.get("email") or ""))
    password = str(body.get("password") or "")
    if not email or not password:
        raise HTTPException(status_code=400, detail="Ingresa tu correo y contraseña.")

    with _db_conn() as conn:
        row = conn.execute("SELECT * FROM studio_users WHERE email = ?", (email,)).fetchone()
    if not row or not _verify_password(password, row["password_hash"]):
        raise HTTPException(status_code=401, detail="Correo o contraseña incorrectos.")

    token = _create_session(int(row["id"]))
    resp = JSONResponse(
        {
            "ok": True,
            "token": token,
            "user": {
                "id": int(row["id"]),
                "email": row["email"],
                "full_name": row["full_name"],
                "brand_name": row["brand_name"],
                "credits": int(row["credits"]),
                "plan": row["plan"],
            },
        }
    )
    _set_session_cookie(resp, token)
    return resp


@app.post("/api/idol-studio/auth/logout")
async def studio_logout(request: Request):
    tok = _extract_token(request)
    if tok:
        with _db_conn() as conn:
            conn.execute("DELETE FROM studio_sessions WHERE token = ?", (tok,))
            conn.commit()
    resp = JSONResponse({"ok": True})
    resp.delete_cookie(_SESSION_COOKIE, path="/")
    return resp


@app.get("/api/idol-studio/auth/me")
async def studio_me(request: Request):
    user = _get_session_user(request)
    if not user:
        return JSONResponse({"ok": False, "authenticated": False, "user": None}, status_code=200)
    return {"ok": True, "authenticated": True, "user": user}


@app.post("/api/idol-studio/generate")
async def studio_generate(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Inicia sesión para generar campañas.")
    if _rate_limited(f"gen:{user['id']}", max_hits=12, window_sec=600):
        raise HTTPException(status_code=429, detail="Límite temporal de generaciones alcanzado. Espera unos minutos.")

    api_key = _cfg("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="Motor IA en mantenimiento temporal.")

    try:
        body = await request.json()
    except Exception:
        body = {}

    preset_id = str(body.get("preset_id") or "nyfw_runway").strip()
    preset = _PRESET_MAP.get(preset_id) or STUDIO_PRESETS[0]
    aspect_ratio = str(body.get("aspect_ratio") or "4:5").strip()
    if aspect_ratio not in ("4:5", "9:16", "1:1"):
        aspect_ratio = "4:5"
    language = "en" if str(body.get("language") or "es").strip().lower() == "en" else "es"
    model_vibe = str(body.get("model_vibe") or "editorial_woman").strip()
    if model_vibe not in ("editorial_woman", "editorial_man", "product_only"):
        model_vibe = "editorial_woman"
    custom_prompt = str(body.get("custom_prompt") or "").strip()[:600]

    raw_b64 = str(body.get("image_base64") or "")
    if not raw_b64:
        raise HTTPException(status_code=400, detail="Sube una foto de tu prenda primero.")
    input_jpg, _ = _normalize_input_image(raw_b64)

    with _db_conn() as conn:
        cur = conn.execute(
            "UPDATE studio_users SET credits = credits - 1, updated_at = ? WHERE id = ? AND credits >= 1",
            (int(time.time()), user["id"]),
        )
        conn.commit()
        if cur.rowcount == 0:
            raise HTTPException(
                status_code=402,
                detail="Sin créditos disponibles. Contáctanos por WhatsApp o elige un plan para continuar.",
            )

    t0 = time.time()
    loop = asyncio.get_running_loop()
    try:
        img_fut = loop.run_in_executor(
            _EXECUTOR,
            _gemini_generate_image_sync,
            api_key,
            input_jpg,
            preset,
            aspect_ratio,
            model_vibe,
            custom_prompt,
        )
        copy_fut = loop.run_in_executor(
            _EXECUTOR,
            _gemini_generate_copy_sync,
            api_key,
            input_jpg,
            preset,
            language,
        )
        out_jpg, copy_data = await asyncio.gather(img_fut, copy_fut)
        out_bytes, model_used = out_jpg
    except Exception as e:
        with _db_conn() as conn:
            conn.execute(
                "UPDATE studio_users SET credits = credits + 1, updated_at = ? WHERE id = ?",
                (int(time.time()), user["id"]),
            )
            conn.commit()
        raise HTTPException(status_code=502, detail=f"No pudimos completar la generación ({str(e)[:140]}). Crédito reembolsado.")

    gen_id = uuid.uuid4().hex[:16]
    in_path = os.path.join(UPLOADS_DIR, f"{gen_id}.jpg")
    out_path = os.path.join(OUTPUTS_DIR, f"{gen_id}.jpg")
    with open(in_path, "wb") as fh:
        fh.write(input_jpg)
    with open(out_path, "wb") as fh:
        fh.write(out_bytes)

    duration_ms = int((time.time() - t0) * 1000)
    now = int(time.time())
    hashtags_json = json.dumps(copy_data.get("hashtags", []), ensure_ascii=False)

    with _db_conn() as conn:
        conn.execute(
            """
            INSERT INTO studio_generations (
                id, user_id, preset_id, aspect_ratio, language, model_vibe,
                input_path, output_path, product_name, description, styling_notes,
                social_caption, hashtags_json, model_used, duration_ms, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                gen_id,
                user["id"],
                preset["id"],
                aspect_ratio,
                language,
                model_vibe,
                in_path,
                out_path,
                copy_data["product_name"],
                copy_data["description"],
                copy_data["styling_notes"],
                copy_data["social_caption"],
                hashtags_json,
                model_used,
                duration_ms,
                now,
            ),
        )
        row = conn.execute("SELECT credits FROM studio_users WHERE id = ?", (user["id"],)).fetchone()
        conn.commit()
    remaining = int(row["credits"]) if row else 0

    return {
        "ok": True,
        "credits": remaining,
        "generation": {
            "id": gen_id,
            "preset_id": preset["id"],
            "preset_name": preset["name_es"] if language == "es" else preset["name_en"],
            "aspect_ratio": aspect_ratio,
            "language": language,
            "model_vibe": model_vibe,
            "input_url": f"/api/idol-studio/media/{gen_id}/input",
            "output_url": f"/api/idol-studio/media/{gen_id}/output",
            "product_name": copy_data["product_name"],
            "description": copy_data["description"],
            "styling_notes": copy_data["styling_notes"],
            "social_caption": copy_data["social_caption"],
            "hashtags": copy_data.get("hashtags", []),
            "model_used": model_used,
            "duration_ms": duration_ms,
            "created_at": now,
        },
    }


@app.post("/api/idol-studio/transcribe")
async def studio_transcribe(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Inicia sesión para dictar instrucciones.")
    if _rate_limited(f"transcribe:{user['id']}", max_hits=20, window_sec=600):
        raise HTTPException(status_code=429, detail="Demasiados dictados seguidos. Intenta en unos minutos.")

    api_key = _cfg("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="Motor IA en mantenimiento temporal.")

    try:
        body = await request.json()
    except Exception:
        body = {}

    raw_b64 = str(body.get("audio_base64") or "").strip()
    if "," in raw_b64 and raw_b64.lower().startswith("data:"):
        raw_b64 = raw_b64.split(",", 1)[1]
    if not raw_b64:
        raise HTTPException(status_code=400, detail="Audio vacío. Intenta grabar de nuevo.")
    try:
        audio_bytes = base64.b64decode(raw_b64, validate=True)
    except Exception:
        raise HTTPException(status_code=400, detail="Formato de audio inválido.")
    if len(audio_bytes) == 0 or len(audio_bytes) > 6 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="El audio debe pesar menos de 6 MB.")

    raw_mime = str(body.get("mime_type") or "audio/webm").split(";")[0].strip().lower()
    allowed_audio = {
        "audio/webm",
        "audio/mp4",
        "audio/m4a",
        "audio/x-m4a",
        "audio/ogg",
        "audio/wav",
        "audio/mpeg",
        "audio/mp3",
    }
    if raw_mime not in allowed_audio:
        raw_mime = "audio/webm"
    if raw_mime in ("audio/m4a", "audio/x-m4a"):
        raw_mime = "audio/mp4"
    elif raw_mime == "audio/mp3":
        raw_mime = "audio/mpeg"

    language = "en" if str(body.get("language") or "es").strip().lower() == "en" else "es"
    loop = asyncio.get_running_loop()
    try:
        text = await loop.run_in_executor(
            _EXECUTOR,
            _gemini_transcribe_audio_sync,
            api_key,
            audio_bytes,
            raw_mime,
            language,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"No pudimos transcribir el audio ({type(e).__name__}).")
    return {"ok": True, "text": text}


@app.post("/api/idol-studio/refine")
async def studio_refine(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Inicia sesión para editar imágenes.")
    if _rate_limited(f"gen:{user['id']}", max_hits=12, window_sec=600):
        raise HTTPException(status_code=429, detail="Límite temporal de generaciones alcanzado. Espera unos minutos.")

    api_key = _cfg("GEMINI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="Motor IA en mantenimiento temporal.")

    try:
        body = await request.json()
    except Exception:
        body = {}

    parent_id = str(body.get("parent_gen_id") or "").strip()
    instruction = str(body.get("instruction") or "").strip()[:600]
    if not parent_id:
        raise HTTPException(status_code=400, detail="Falta la generación base a editar.")
    if len(instruction) < 3:
        raise HTTPException(status_code=400, detail="Escribe o dicta qué ajuste quieres hacerle a la foto.")

    with _db_conn() as conn:
        parent = conn.execute(
            "SELECT * FROM studio_generations WHERE id = ? AND user_id = ?",
            (parent_id, user["id"]),
        ).fetchone()
    if not parent:
        raise HTTPException(status_code=404, detail="No encontramos esa campaña en tu cuenta.")
    in_path = parent["input_path"]
    prev_out_path = parent["output_path"]
    if not in_path or not os.path.isfile(in_path) or not prev_out_path or not os.path.isfile(prev_out_path):
        raise HTTPException(status_code=404, detail="Los archivos de referencia ya no están disponibles.")

    with open(in_path, "rb") as fh1:
        orig_garment_jpg = fh1.read()
    with open(prev_out_path, "rb") as fh2:
        curr_editorial_jpg = fh2.read()

    aspect_ratio = str(body.get("aspect_ratio") or parent["aspect_ratio"] or "4:5").strip()
    if aspect_ratio not in ("4:5", "9:16", "1:1"):
        aspect_ratio = "4:5"
    language = "en" if str(body.get("language") or parent["language"] or "es").strip().lower() == "en" else "es"

    with _db_conn() as conn:
        cur = conn.execute(
            "UPDATE studio_users SET credits = credits - 1, updated_at = ? WHERE id = ? AND credits >= 1",
            (int(time.time()), user["id"]),
        )
        conn.commit()
        if cur.rowcount == 0:
            raise HTTPException(
                status_code=402,
                detail="Sin créditos disponibles. Contáctanos por WhatsApp o elige un plan para continuar.",
            )

    t0 = time.time()
    loop = asyncio.get_running_loop()
    try:
        out_bytes, model_used = await loop.run_in_executor(
            _EXECUTOR,
            _gemini_refine_image_sync,
            api_key,
            orig_garment_jpg,
            curr_editorial_jpg,
            instruction,
            aspect_ratio,
        )
    except Exception as e:
        with _db_conn() as conn:
            conn.execute(
                "UPDATE studio_users SET credits = credits + 1, updated_at = ? WHERE id = ?",
                (int(time.time()), user["id"]),
            )
            conn.commit()
        raise HTTPException(status_code=502, detail=f"No pudimos aplicar el ajuste ({str(e)[:140]}). Crédito reembolsado.")

    gen_id = uuid.uuid4().hex[:16]
    out_path = os.path.join(OUTPUTS_DIR, f"{gen_id}.jpg")
    with open(out_path, "wb") as fh:
        fh.write(out_bytes)

    duration_ms = int((time.time() - t0) * 1000)
    now = int(time.time())
    preset = _PRESET_MAP.get(parent["preset_id"]) or STUDIO_PRESETS[0]
    try:
        tags = json.loads(parent["hashtags_json"] or "[]")
    except Exception:
        tags = []

    with _db_conn() as conn:
        conn.execute(
            """
            INSERT INTO studio_generations (
                id, user_id, preset_id, aspect_ratio, language, model_vibe,
                input_path, output_path, product_name, description, styling_notes,
                social_caption, hashtags_json, model_used, duration_ms, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                gen_id,
                user["id"],
                parent["preset_id"],
                aspect_ratio,
                language,
                parent["model_vibe"],
                in_path,
                out_path,
                parent["product_name"],
                parent["description"],
                parent["styling_notes"],
                parent["social_caption"],
                parent["hashtags_json"],
                model_used,
                duration_ms,
                now,
            ),
        )
        row = conn.execute("SELECT credits FROM studio_users WHERE id = ?", (user["id"],)).fetchone()
        conn.commit()
    remaining = int(row["credits"]) if row else 0

    return {
        "ok": True,
        "credits": remaining,
        "generation": {
            "id": gen_id,
            "preset_id": parent["preset_id"],
            "preset_name": preset["name_es"] if language == "es" else preset["name_en"],
            "aspect_ratio": aspect_ratio,
            "language": language,
            "model_vibe": parent["model_vibe"],
            "input_url": f"/api/idol-studio/media/{gen_id}/input",
            "output_url": f"/api/idol-studio/media/{gen_id}/output",
            "product_name": parent["product_name"],
            "description": parent["description"],
            "styling_notes": parent["styling_notes"],
            "social_caption": parent["social_caption"],
            "hashtags": tags,
            "model_used": model_used,
            "duration_ms": duration_ms,
            "created_at": now,
        },
    }


@app.get("/api/idol-studio/generations")
async def studio_generations(request: Request):
    user = _get_session_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Inicia sesión para ver tu historial.")
    with _db_conn() as conn:
        rows = conn.execute(
            """
            SELECT id, preset_id, aspect_ratio, language, model_vibe,
                   product_name, description, styling_notes, social_caption, hashtags_json,
                   model_used, duration_ms, created_at
            FROM studio_generations
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT 30
            """,
            (user["id"],),
        ).fetchall()
    items = []
    for r in rows:
        preset = _PRESET_MAP.get(r["preset_id"]) or STUDIO_PRESETS[0]
        try:
            tags = json.loads(r["hashtags_json"] or "[]")
        except Exception:
            tags = []
        items.append(
            {
                "id": r["id"],
                "preset_id": r["preset_id"],
                "preset_name": preset["name_es"] if r["language"] == "es" else preset["name_en"],
                "aspect_ratio": r["aspect_ratio"],
                "language": r["language"],
                "model_vibe": r["model_vibe"],
                "input_url": f"/api/idol-studio/media/{r['id']}/input",
                "output_url": f"/api/idol-studio/media/{r['id']}/output",
                "product_name": r["product_name"],
                "description": r["description"],
                "styling_notes": r["styling_notes"],
                "social_caption": r["social_caption"],
                "hashtags": tags,
                "model_used": r["model_used"],
                "duration_ms": int(r["duration_ms"] or 0),
                "created_at": int(r["created_at"]),
            }
        )
    return {"ok": True, "generations": items}


@app.get("/api/idol-studio/media/{gen_id}/{kind}")
async def studio_media(gen_id: str, kind: str, request: Request, token: str = Query("")):
    user = _get_session_user(request, query_token=token)
    if not user:
        raise HTTPException(status_code=401, detail="Unauthorized")
    if kind not in ("input", "output"):
        raise HTTPException(status_code=404, detail="Not Found")
    with _db_conn() as conn:
        row = conn.execute("SELECT user_id, input_path, output_path FROM studio_generations WHERE id = ?", (gen_id,)).fetchone()
    if not row or int(row["user_id"]) != user["id"]:
        raise HTTPException(status_code=404, detail="Not Found")
    fpath = row["input_path"] if kind == "input" else row["output_path"]
    if not fpath or not os.path.isfile(fpath):
        raise HTTPException(status_code=404, detail="Not Found")
    return FileResponse(
        path=fpath,
        media_type="image/jpeg",
        headers={"Cache-Control": "private, max-age=86400"},
    )


@app.post("/api/idol-studio/demo-lead")
async def studio_demo_lead(request: Request, background_tasks: BackgroundTasks):
    ip = _client_ip(request)
    if _rate_limited(f"lead:{ip}", max_hits=10, window_sec=600):
        raise HTTPException(status_code=429, detail="Demasiadas solicitudes. Intenta en unos minutos.")
    try:
        body = await request.json()
    except Exception:
        body = {}

    full_name = str(body.get("full_name") or "").strip()[:120]
    email = _normalize_email(str(body.get("email") or ""))
    country_code = str(body.get("country_code") or "+1").strip()[:12]
    phone = str(body.get("phone") or "").strip()[:40]
    business_type = str(body.get("business_type") or "").strip()[:80]
    notes = str(body.get("notes") or "").strip()[:800]

    if not full_name or not email or "@" not in email or not phone:
        raise HTTPException(status_code=400, detail="Completa tu nombre, correo válido y número de WhatsApp.")

    now = int(time.time())
    with _db_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO studio_demo_leads (full_name, email, country_code, phone, business_type, notes, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (full_name, email, country_code, phone, business_type, notes, now),
        )
        lead_id = int(cur.lastrowid or 0)
        conn.commit()

    full_phone = f"{country_code} {phone}".strip()
    _sync_ghl_async(email, full_name, full_phone, ["idol-jose", "sitio-idolfashiontheelitelab", "idol-ai-studio-demo"])

    desk_email = _cfg("SMTP_USER")
    if desk_email:
        subj = f"[IDOL AI Studio Demo] {full_name} ({business_type or 'Boutique / Marca'})"
        plain = (
            f"Nueva solicitud de Demo — IDOL AI Studio:\n"
            f"Nombre: {full_name}\nEmail: {email}\nWhatsApp: {full_phone}\n"
            f"Tipo de negocio: {business_type or 'N/A'}\nNotas: {notes or 'N/A'}\n"
        )
        html = (
            f"<h3>Nueva solicitud de Demo — IDOL AI Studio</h3>"
            f"<p><strong>Nombre:</strong> {full_name}<br>"
            f"<strong>Email:</strong> {email}<br>"
            f"<strong>WhatsApp:</strong> {full_phone}<br>"
            f"<strong>Tipo de negocio:</strong> {business_type or 'N/A'}<br>"
            f"<strong>Notas:</strong> {notes or 'N/A'}</p>"
        )
        background_tasks.add_task(_send_email_bg, desk_email, subj, plain, html)

    return {"ok": True, "id": lead_id}


@app.post("/api/idol-studio/admin/sync-secrets")
async def admin_sync_secrets(request: Request):
    _require_admin(request)
    try:
        body = await request.json()
    except Exception:
        body = {}
    if not isinstance(body, dict):
        raise HTTPException(status_code=400, detail="Invalid JSON object")

    now = int(time.time())
    updated = []
    with _db_conn() as conn:
        for k, v in body.items():
            if k in _ALLOWED_SECRET_KEYS and str(v or "").strip():
                conn.execute(
                    """
                    INSERT INTO studio_settings (key, value, updated_at)
                    VALUES (?, ?, ?)
                    ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at
                    """,
                    (k, str(v).strip(), now),
                )
                updated.append(k)
        conn.commit()
    return {"ok": True, "updated_keys": sorted(updated)}


@app.post("/api/idol-studio/admin/grant-credits")
async def admin_grant_credits(request: Request):
    _require_admin(request)
    try:
        body = await request.json()
    except Exception:
        body = {}
    email = _normalize_email(str(body.get("email") or ""))
    amount = int(body.get("credits") or 0)
    plan = str(body.get("plan") or "").strip()[:40]
    if not email or amount <= 0 or amount > 5000:
        raise HTTPException(status_code=400, detail="Provide valid email and credits (1..5000).")
    now = int(time.time())
    with _db_conn() as conn:
        if plan:
            cur = conn.execute(
                "UPDATE studio_users SET credits = credits + ?, plan = ?, updated_at = ? WHERE email = ?",
                (amount, plan, now, email),
            )
        else:
            cur = conn.execute(
                "UPDATE studio_users SET credits = credits + ?, updated_at = ? WHERE email = ?",
                (amount, now, email),
            )
        row = conn.execute("SELECT email, credits, plan FROM studio_users WHERE email = ?", (email,)).fetchone()
        conn.commit()
    if cur.rowcount == 0 or not row:
        raise HTTPException(status_code=404, detail="User not found")
    return {"ok": True, "email": row["email"], "credits": int(row["credits"]), "plan": row["plan"]}


@app.get("/api/idol-studio/admin/config-status")
async def admin_config_status(request: Request):
    _require_admin(request)
    with _db_conn() as conn:
        users_count = int(conn.execute("SELECT COUNT(*) FROM studio_users").fetchone()[0])
        gens_count = int(conn.execute("SELECT COUNT(*) FROM studio_generations").fetchone()[0])
        leads_count = int(conn.execute("SELECT COUNT(*) FROM studio_demo_leads").fetchone()[0])
    return {
        "ok": True,
        "has_gemini_key": bool(_cfg("GEMINI_API_KEY")),
        "has_ghl_token": bool(_cfg("GHL_IDOLJOSE_PRIVATE_TOKEN")),
        "has_smtp_password": bool(_cfg("SMTP_PASSWORD")),
        "has_stripe_key": bool(_cfg("STRIPE_SECRET_KEY")),
        "users_count": users_count,
        "generations_count": gens_count,
        "leads_count": leads_count,
    }


@app.api_route("/{full_path:path}", methods=["GET", "HEAD"])
async def serve_static(full_path: str):
    rel = urllib.parse.unquote(full_path or "").lstrip("/")
    if not rel:
        target = APP_DIR / "index.html"
    else:
        cand = (APP_DIR / rel).resolve()
        if APP_DIR.resolve() not in cand.parents and cand != APP_DIR.resolve():
            return JSONResponse({"detail": "Not Found"}, status_code=404)
        if cand.is_dir():
            target = cand / "index.html"
        elif cand.is_file():
            target = cand
        elif (APP_DIR / f"{rel}.html").is_file():
            target = (APP_DIR / f"{rel}.html").resolve()
        else:
            return Response(status_code=404)

    if not target.is_file():
        return Response(status_code=404)

    low_name = target.name.lower()
    if low_name.endswith(_BLOCKED_EXTS):
        return Response(status_code=404)

    mime, _ = mimetypes.guess_type(str(target))
    if not mime:
        if low_name.endswith(".webp"):
            mime = "image/webp"
        elif low_name.endswith(".woff2"):
            mime = "font/woff2"
        elif low_name.endswith(".otf"):
            mime = "font/otf"
        elif low_name.endswith(".ttf"):
            mime = "font/ttf"
        else:
            mime = "application/octet-stream"
    return FileResponse(path=str(target), media_type=mime)
