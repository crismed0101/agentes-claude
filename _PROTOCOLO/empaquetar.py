#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
EMPAQUETADOR ESTÁNDAR — Agentes Master Escala para alumnos.

Toma cada agente (skill limpia), le añade el instalador estándar + .env.example
(solo placeholders) y genera un ZIP listo para compartir. Antes de dar por bueno
un ZIP lo REESCANEA: si aparece cualquier llave/token real, ABORTA y no lo genera.

Uso:  python3 empaquetar.py
Salida: los ZIP quedan en la carpeta madre  AGENTES PARA ALUMNOS/
Reutilizable: para un agente nuevo (ej. editor de video) agrega una entrada a AGENTES.
"""
import os, re, shutil, zipfile, subprocess, sys, tempfile
from pathlib import Path

HOME = Path.home()
ROOT = Path("/Users/ivancaicedo/Desktop/CLAUDE")
SKILLS = HOME / ".claude" / "skills"
DEST = ROOT / "AGENTES PARA ALUMNOS"          # carpeta madre (una sola carpeta)
DEST.mkdir(parents=True, exist_ok=True)

# ─── Info de cada llave (para el .env.example y el instalador) ──────────────
KEY_INFO = {
    "KIE_AI_API_KEY":     ("Kie.ai (imágenes/video con IA)", "https://kie.ai/api-key"),
    "GEMINI_API_KEY":     ("Google Gemini (imágenes/texto)",  "https://aistudio.google.com/apikey"),
    "ELEVENLABS_API_KEY": ("ElevenLabs (voces / TTS)",        "https://elevenlabs.io/app/settings/api-keys"),
    "SHOPIFY_STORE_DOMAIN": ("Dominio de tu tienda (ej: mitienda.myshopify.com)", "tu panel de Shopify"),
    "SHOPIFY_CLIENT_ID":  ("Client ID de tu app Shopify",     "Shopify → Settings → Apps → Develop apps"),
    "SHOPIFY_CLIENT_SECRET": ("Client Secret de tu app Shopify", "Shopify → Settings → Apps → Develop apps"),
    "SHOPIFY_API_VERSION": ("Versión de API (déjala como está)", "2026-04"),
}

# ─── Registro de agentes (orden = número de paquete) ────────────────────────
AGENTES = [
 dict(n="01", pkg="Agente-de-Copy", nombre="Agente de Copy", skill="agente-de-copy",
      src=ROOT/"AGENTES/Agente-de-Copy-ESTUDIANTES.zip", keys=[], shopify=False,
      trigger='escribe "/agente-de-copy" o "genera copy para mi producto"',
      desc="Escribe copy publicitario Meta/TikTok a la medida de tu producto (COD LATAM)."),
 dict(n="02", pkg="Agente-Anuncios-Estaticos", nombre="Agente de Anuncios Estáticos", skill="ads-agent",
      src=SKILLS/"ads-agent", keys=["GEMINI_API_KEY","KIE_AI_API_KEY"], shopify=False,
      deps_pip=["requests"],
      trigger='escribe "/ads-agent" o "genera 10 anuncios para [producto]"',
      desc="Genera 10 anuncios estáticos 1:1 para Meta/Instagram desde una foto de producto."),
 dict(n="03", pkg="Agente-B-Rolls", nombre="Agente de B-Rolls", skill="brolls-agent",
      src=SKILLS/"brolls-agent", keys=["GEMINI_API_KEY","KIE_AI_API_KEY"], shopify=False,
      deps_brew=["ffmpeg","yt-dlp"], deps_pip=["google-genai","requests","Pillow"],
      trigger='escribe "/brolls-agent" o "genera b-rolls para [producto]"',
      desc="Genera 10 B-rolls de video para anuncios a partir de un anuncio + foto de producto."),
 dict(n="04", pkg="Agente-Hooks", nombre="Agente Generador de Hooks", skill="hooks-agent",
      src=SKILLS/"hooks-agent", keys=["GEMINI_API_KEY","KIE_AI_API_KEY","ELEVENLABS_API_KEY"], shopify=False,
      deps_brew=["ffmpeg"], deps_pip=["requests","Pillow"],
      trigger='escribe "/hooks-agent" o "genera 4 hooks para este anuncio"',
      desc="Crea 4 hooks (primeros 3-5s) distintos para A/B testing de tus videos."),
 dict(n="05", pkg="Agente-Pagina-Ventas-PDP", nombre="Agente Página de Ventas (PDP)", skill="build-pdp-shopify",
      src=SKILLS/"build-pdp-shopify", keys=["KIE_AI_API_KEY"], shopify=True,
      deps_brew=["webp"], deps_pip=["requests"],
      extra_note="⚠️ Este agente está pensado para tiendas creadas con el Constructor de Tienda de Master Escala (07), cuyo tema incluye el sistema de estilos que usan las secciones base. En otros temas, usa el patrón de secciones autocontenidas que describe el SKILL.md.",
      trigger='escribe "crea PDP" o "construye la página de venta de [producto]"',
      desc="Construye una página de producto Shopify premium y aislada, sin tocar tu tema."),
 dict(n="06", pkg="Setup-Shopify", nombre="Setup Shopify", skill="setup-shopify",
      src=SKILLS/"setup-shopify", keys=["GEMINI_API_KEY","SHOPIFY_STORE_DOMAIN","SHOPIFY_CLIENT_ID","SHOPIFY_CLIENT_SECRET","SHOPIFY_API_VERSION"], shopify=False,
      keys_ask=["GEMINI_API_KEY","SHOPIFY_STORE_DOMAIN"],
      keys_note="`SHOPIFY_CLIENT_ID` y `SHOPIFY_CLIENT_SECRET` NO se piden ahora: se obtienen DURANTE el setup (la skill guía al alumno a crear su app en el Dev Dashboard de Shopify). Déjalas vacías en el .env.",
      trigger='escribe "inicia el Setup Shopify"',
      desc="Conecta tu tienda Shopify + Gemini con Claude. Instálalo PRIMERO (los demás de Shopify lo necesitan)."),
 dict(n="07", pkg="Constructor-Tienda", nombre="Constructor de Tienda", skill="build-shopify-store",
      src=SKILLS/"build-shopify-store", keys=[], shopify=True,
      deps_brew=["jq","webp","exiftool"], deps_pip=["Pillow","numpy"],
      extra_note="Este agente usa las credenciales del `.env` de TU PROYECTO, creado por Setup Shopify (06) — incluida la GEMINI_API_KEY. No hay que configurar llaves aquí.",
      trigger='escribe "construye mi tienda"',
      desc="Genera una tienda Shopify COD completa (identidad, secciones, páginas legales)."),
 dict(n="08", pkg="Tienda-Completa", nombre="Tienda Completa", skill="master-escala-tienda-completa",
      src=SKILLS/"master-escala-tienda-completa", keys=[], shopify=True,
      extra_note="Este agente usa las credenciales del `.env` de TU PROYECTO, creado por Setup Shopify (06) — incluida la GEMINI_API_KEY. No hay que configurar llaves aquí.",
      trigger='escribe "arma la tienda completa"',
      desc="Homepage + 7 políticas legales + design system, integrando la PDP ya creada."),
 dict(n="09", pkg="Generador-Imagenes", nombre="Generador de Imágenes", skill="shopify-image-generator",
      src=SKILLS/"shopify-image-generator", keys=["GEMINI_API_KEY"], shopify=False,
      trigger='escribe "genera las imágenes del producto"',
      desc="Genera copy + imágenes + compliance TikTok + WebP para páginas de producto."),
]

# Docs internos que SÍ viajan al alumno (pasan por el mismo scrub/reja)
EXTRAS = {
 "ads-agent": [
   (ROOT/"AGENTES/Agente Static ADS/COMPLIANCE_GATE.md", "reference/COMPLIANCE_GATE.md"),
 ],
 "hooks-agent": [
   (ROOT/"AGENTES/Agente Generador de Hooks/00_CONTEXTO_MAESTRO.md", "00_CONTEXTO_MAESTRO.md"),
   (ROOT/"AGENTES/Agente Generador de Hooks/01_FRAMEWORK_4_ANGULOS.md", "01_FRAMEWORK_4_ANGULOS.md"),
   (ROOT/"AGENTES/Agente Generador de Hooks/02_FLUJO_Y_COSTEO.md", "02_FLUJO_Y_COSTEO.md"),
   (ROOT/"AGENTES/Agente Generador de Hooks/03_INVESTIGACION_HOOKS_2026.md", "03_INVESTIGACION_HOOKS_2026.md"),
   (ROOT/"AGENTES/Agente Generador de Hooks/04_TUTORIALES_DE_EXPERTOS.md", "04_TUTORIALES_DE_EXPERTOS.md"),
   (ROOT/"AGENTES/Agente Generador de Hooks/05_RESEARCH_AI_HOOKS_PRODUCTION.md", "05_RESEARCH_AI_HOOKS_PRODUCTION.md"),
   (ROOT/"AGENTES/Agente Generador de Hooks/referencias/trigger_words.json", "referencias/trigger_words.json"),
 ],
 "brolls-agent": [
   (ROOT/"AGENTES/Agente b-rolls/01_ESTUDIO_INVESTIGACION.md", "01_ESTUDIO_INVESTIGACION.md"),
   (ROOT/"AGENTES/Agente b-rolls/02_CATALOGO_MAESTRO_BROLLS.md", "02_CATALOGO_MAESTRO_BROLLS.md"),
   (ROOT/"AGENTES/Agente b-rolls/03_FRAMEWORK_STORYTELLING.md", "03_FRAMEWORK_STORYTELLING.md"),
   (ROOT/"AGENTES/Agente b-rolls/04_FLUJO_Y_COSTEO.md", "04_FLUJO_Y_COSTEO.md"),
 ],
}

# Archivos que NO deben viajar (por skill)
DELETES = {
 "agente-de-copy": ["INSTALAR.md"],   # instalador viejo dentro de la skill; el válido va en la raíz del ZIP
}

# ─── Reja anti-llaves ───────────────────────────────────────────────────────
JUNK_DIRS  = {".git","__pycache__",".venv","venv","node_modules",".pytest_cache",".mypy_cache",".idea",".vscode",".ruff_cache"}
JUNK_FILES = {".DS_Store","Thumbs.db",".mcp.json","credentials.json"}
KEEP_ENV_EXAMPLES = {".env.example",".env.template",".env.ejemplo",".env.sample"}
SKIP_EXT = {".png",".jpg",".jpeg",".webp",".gif",".mp4",".mov",".zip",".pdf",".woff",".woff2",".ttf",".otf",".ico",".mp3",".wav",".m4a"}
KEY_PATTERNS = [re.compile(p) for p in [
    r"AIzaSy[0-9A-Za-z_\-]{30,}",
    r"shpat_[a-f0-9]{24,}", r"shpss_[a-f0-9]{24,}", r"shpca_[a-f0-9]{24,}",
    r"\bsk-(ant-)?[A-Za-z0-9_\-]{20,}",
    r"xox[baprs]-[A-Za-z0-9\-]{10,}", r"ghp_[A-Za-z0-9]{30,}",
    r"KIE_AI_API_KEY\s*=\s*[A-Za-z0-9]{24,}",
    r"ELEVENLABS_API_KEY\s*=\s*[A-Za-z0-9]{32,}",
    r"META_(SYSTEM_USER_TOKEN|APP_SECRET|APP_ID)\s*=\s*[A-Za-z0-9]{20,}",
]]
PLACEHOLDER = ("your_","tu_","xxxx","<",">","aqui","example","placeholder","changeme","reemplaza","pega_")

def build_blocklist():
    """Lee TUS .env reales SOLO para la lista negra (no se guardan). Solo valores con
    FORMA DE SECRETO — nunca nombres de modelo/versión (que llevan puntos o palabras comunes)."""
    sources = [ROOT/"AGENTES/.env",
               ROOT/"AGENTES/AGENTE CREACION DE VIDEOS/extracted/video-ads-agent-skill/.env",
               ROOT/"AGENTES/.mcp.json",
               SKILLS/"landing-agent/.env"]
    shape = [re.compile(p) for p in [
        r"^AIzaSy[0-9A-Za-z_\-]{30,}$",
        r"^shp(at|ss|ca)_[a-f0-9]{20,}$",
        r"^sk-(ant-)?[A-Za-z0-9_\-]{20,}$",
        r"^xox[baprs]-[A-Za-z0-9\-]{10,}$",
        r"^ghp_[A-Za-z0-9]{30,}$",
        r"^[a-f0-9]{32}$",        # Kie
        r"^[a-f0-9]{40,}$",       # ElevenLabs / hex largo
        r"^[A-Za-z0-9_\-]{50,}$", # token opaco muy largo (Meta, etc.)
    ]]
    line_re = re.compile(r'\s*"?([A-Z0-9_]+)"?\s*[:=]\s*"?([^"\s#,]+)"?')
    COMMON = ("flash","image","preview","gemini","gpt","seedance","nano","banana",
              "text","speech","model","latest","version","dawn","http","true","false")
    bl = set()
    for s in sources:
        try: txt = Path(s).read_text(errors="ignore")
        except Exception: continue
        for line in txt.splitlines():
            m = line_re.match(line)
            if not m: continue
            name, val = m.group(1), m.group(2)
            if not any(t in name for t in ("KEY","TOKEN","SECRET","PASSWORD","ACCESS")): continue
            low = val.lower()
            if any(p in low for p in ("your_","tu_","xxxx","example","placeholder","changeme","aqui")): continue
            if "." in val or any(w in low for w in COMMON): continue   # nombres de modelo/versión
            if any(p.match(val) for p in shape): bl.add(val)
    return bl

def scan_tree(base: Path, blocklist):
    hits, homepaths = [], []
    for f in base.rglob("*"):
        if not f.is_file() or f.suffix.lower() in SKIP_EXT: continue
        try: txt = f.read_text(errors="ignore")
        except Exception: continue
        rel = f.relative_to(base)
        for val in blocklist:
            if val in txt: hits.append((str(rel), f"VALOR REAL {val[:6]}…"))
        for line in txt.splitlines():
            low = line.lower()
            if any(p in low for p in PLACEHOLDER): continue
            for pat in KEY_PATTERNS:
                if pat.search(line): hits.append((str(rel), f"patrón {pat.pattern[:22]}…"))
        if "/Users/ivancaicedo" in txt or "/Users/ivancho" in txt: homepaths.append(str(rel))
    return hits, homepaths

# ─── Portabilidad: arreglos puntuales de cargadores + neutralizar rutas ─────
PATCHES = {
 "ads-agent": [
   ("helpers/kie_client.py",
    'ENV_PATH = "/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/.env"',
    'import os as _os\nENV_PATH = _os.path.expanduser("~/.claude/skills/ads-agent/.env")'),
   ("helpers/select_refs.py",
    'REF_DIR = Path("/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/ADS EN IMAGEN DE REFERENCIA")',
    'REF_DIR = Path.home() / ".claude" / "skills" / "ads-agent" / "referencias"'),
 ],
 "brolls-agent": [
   ("helpers/load_env.sh",
    'ENV_PRIMARY="/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/.env"',
    'ENV_PRIMARY="$HOME/.claude/skills/brolls-agent/.env"'),
   ("helpers/load_env.sh",
    'ENV_FALLBACK="$HOME/.claude/skills/landing-agent/.env"',
    'ENV_FALLBACK="$HOME/.claude/skills/brolls-agent/.env"'),
 ],
 "build-pdp-shopify": [
   ("helpers/generate_images_kie.py",
    'API_KEY = open("/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/.env").read().split("KIE_AI_API_KEY=")[1].split("\\n")[0].strip()',
    'import os as _os\n'
    'def _load_key(name):\n'
    '    v = _os.environ.get(name)\n'
    '    if v: return v\n'
    '    p = _os.path.expanduser("~/.claude/skills/build-pdp-shopify/.env")\n'
    '    for line in open(p):\n'
    '        if line.startswith(name + "="): return line.split("=", 1)[1].strip()\n'
    '    raise RuntimeError(name + " no encontrada: ponla en " + p)\n'
    'API_KEY = _load_key("KIE_AI_API_KEY")'),
   ("helpers/generate_images_kie.py",
    'ASSETS = Path("/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/chimuelitos-faja/theme-live/assets")',
    'ASSETS = Path(_os.environ.get("PDP_ASSETS", "assets"))  # carpeta de tus imágenes de producto'),
 ],
}
ABSPREFIX = "/Users/ivancaicedo/Desktop/CLAUDE"

# ═══════════════════════════════════════════════════════════════════════════
#  EDICIÓN ALUMNO — pulido de la versión compartida (no toca tus skills)
# ═══════════════════════════════════════════════════════════════════════════

# 1) Archivos starter que se INYECTAN dentro de la skill del alumno
STARTER_ADS_MEMORIA = """# MEMORIA — Agente de Anuncios Estáticos (tu copia local)

> Este archivo es la memoria viva del agente EN TU COMPUTADOR.
> El agente la LEE antes de cada corrida y la ACTUALIZA después con lo que aprenda.
> Llega pre-cargada con las reglas universales probadas por Master Escala.

## Regla de oro
La fidelidad del producto es sagrada: el empaque NUNCA se redibuja. Se preserva con
img2img + cláusula rígida. Lo que se mejora es el PROMPT, no el modelo.

## Política de modelo
Modelo por defecto: `nano-banana-pro` (1K ≈ $0.04 USD/imagen; corrida de 10 ads ≈ $0.40).
NO cambiar de modelo para "resolver" fidelidad; mejorar el prompt (cláusula rígida + más
ángulos del producto + coordenadas).

## Gotchas técnicas (pre-cargadas — NO borrar)

### 1. Kie.ai nano-banana-pro NO acepta base64
Los jobs fallan con HTTP 500. Subir cada imagen a URL pública antes del batch
(catbox.moe funciona: `curl -F "reqtype=fileupload" -F "fileToUpload=@img.png" https://catbox.moe/user/api.php`).

### 2. Nombres de archivo
Renombrar imágenes de producto a `snake_case_ascii.png` (los espacios y paréntesis fallan).

### 3. Referencias .avif
Convertir a PNG con PIL antes de analizarlas.

### 4. Prompts largos SÍ funcionan
3000+ caracteres con bloques PRODUCT / COMPOSITION / ON-IMAGE COPY / BRAND IDENTITY / QUALITY
adhieren mejor que prompts cortos.

### 5. Texto on-image en español
Poner el texto exacto entre comillas dobles + "PERFECTLY legible, no spelling errors, Spanish only".

### 6. Compliance TikTok/Meta
Prohibido en headlines: "elimina", "100%", "garantizado", porcentajes inventados, antes/después absoluto.
Permitido: "ayuda a", "puede contribuir a", "muchas clientas reportan", "hasta", "pensado para".

### 7. Nada de fechas/códigos inventados
Ver la fecha actual antes de elegir formato (Black Friday solo 15 nov–5 dic, etc.).
Códigos promo SOLO si el estudiante los da explícitos; nunca inventarlos.

### 8. Fidelidad de packaging = problema del prompt
- Pasar 2–3 ángulos del producto en `image_urls[]` de cada job.
- NO describir el empaque en palabras; solo la escena alrededor.
- Cláusula `PRODUCT FIDELITY — STRICT RULE` al inicio del prompt.
- Posicionar el producto con coordenadas ("centered at 60% width, 40% height").
- Si el producto NO debe verse: decirlo explícito ("Do NOT show the product").

---
## Aprendizajes de MIS corridas (el agente agrega aquí)
<!-- [FECHA] — qué pasó → regla nueva -->
"""

STARTER_ADS_REFS_LEEME = """# 📁 Tu banco de referencias

Aquí van los ANUNCIOS GANADORES que quieres usar como referencia de composición.
El agente NO copia estos ads: solo extrae su estructura/composición y la aplica a TU producto.

## Cómo llenarlo (10-20 imágenes recomendadas)
1. Ve a Meta Ads Library (facebook.com/ads/library) y busca productos de tu vertical.
2. Guarda los anuncios de imagen que lleven MUCHO tiempo activos (= ganadores).
3. Nómbralos con este formato EXACTO:

   {formato}_{vertical}_{descripcion}.jpg

   Formatos (usa EXACTAMENTE estos — son los que entiende el selector):
   before-after, comparison, social-proof, testimonial, discount-offer,
   ingredients-focus, product-showcase, ugc-style
   Verticales: skincare, supplements, fashion, home, pets, fitness, tech, food-beverage

   Ejemplos:
   before-after_skincare_arrugas-4-semanas.jpg
   testimonial_supplements_energia-hombre-40.jpg
   product-showcase_fashion_faja-oferta.jpg

Mientras más referencias buenas tengas, mejores salen tus 10 anuncios.
"""

STARTER_BROLLS_APRENDIZAJES = """# APRENDIZAJES — Agente B-Rolls (tu copia local)

> El agente LEE la sección REGLAS ACTIVAS antes de planificar (Paso 0) y AGREGA
> entradas al LEDGER cuando descubre un error nuevo. Llega pre-cargado con las
> reglas universales probadas por Master Escala.

## REGLAS ACTIVAS (cargar SIEMPRE en pre-flight — Paso 0)

### A. TEXTO EN PANTALLA
1. Todo texto en pantalla se hace con `generate_text_card.py` (PIL), NUNCA con IA
   (la IA comete typos en español: "retonol", "líñas").
2. La text card auto-ajusta la fuente al ancho y se genera en 9:16.
3. Idioma de TODO el texto = idioma del Product Template. Sin labels sueltos en inglés.

### B. MARCA Y PRODUCTO (fidelidad)
4. La marca SIEMPRE se escribe con el string literal del Template vía overlay PIL —
   nunca dejar que la IA escriba la marca (la deforma). Tomar los acentos TAL CUAL.
5. Forma/color/material del envase salen del Template y no cambian entre shots.
6. Todo dato de marca/envase/paleta/claims sale del PRODUCT TEMPLATE, no de la
   memoria del modelo.
6b. Productos con contenido visible (crema/sérum/líquido): capturar color y
   consistencia REALES en la plantilla y usar foto real del contenido como img2img.

### C. MOVIMIENTO Y FÍSICA (Seedance)
7. Seedance NO simula bien líquido cayendo. Evitar vertidos: usar "gota YA en la
   palma + dedos esparciendo" o producto estático con ken-burns.
8. Prompts de movimiento con verbos de acción, no estéticos ("natural smartphone
   motion" produce zoom estático).

### D. CONTENIDO Y LOCALIZACIÓN
9. Cada shot VISUALIZA su beat exacto ("mi cara" = rostro en frame, no manos).
10. Carrier de los mockups de teléfono = el del país del Template (Colombia=Claro).
    UI del teléfono en idioma local.

### E. CONSISTENCIA Y REALISMO
11. Avatar siempre desde la Hoja 360°, nunca desde una sola foto cruda.
12. iPhone LUT inyectado por el helper para look UGC real.
13. QC frame-por-frame obligatorio antes de entregar. Claude es el revisor
    estricto, no el estudiante. Un 🔴 se regenera y se re-revisa.
13b. Ambientes ASPIRACIONALES-PERO-REALES: lindos, limpios, nivel medio-alto del
    target. Nunca pobres/desordenados ni "estudio de revista".

### F. ENTORNO
14. Los helpers PIL requieren un Python con Pillow (`pip install Pillow` si falta).

---
## LEDGER (histórico de errores y mejoras de MIS corridas)
<!-- ### [L-NNN] AAAA-MM-DD — título corto -->
"""

STARTER_BROLLS_POINTERS = """# Punteros del agente (tu instalación)

- **Skill y helpers:** `~/.claude/skills/brolls-agent/`
- **Credenciales:** `~/.claude/skills/brolls-agent/.env` (tus llaves)
- **Memoria/aprendizajes:** `~/.claude/skills/brolls-agent/APRENDIZAJES.md`
- **Outputs:** SIEMPRE en la carpeta del producto que estés trabajando
  (ej. `MI-PRODUCTO/b-rolls/`), nunca dentro de la skill.
"""

STARTER_HOOKS_MEMORIA = """# MEMORIA — Agente Generador de Hooks (tu copia local)

> El agente escribe aquí los aprendizajes UNIVERSALES (técnica, prompts, gotchas)
> y en `run-logs/` el detalle de cada corrida por producto.

## Reglas pre-cargadas (Master Escala)
- Personaje y producto son 2 assets SEPARADOS: el character sheet es
  product-agnostic y el producto se compone con img2img.
- El estudiante NO es el control de calidad: cada artefacto pasa por
  auto-verificación (qa_verify) y se regenera solo si falla.
- 3 reference images + character sheet 360° + DNA trait-locked para el avatar
  (una sola foto es insuficiente).
- TTS: si hay ELEVENLABS_API_KEY se usa ElevenLabs directo; si no, fallback Kie.

## CHANGELOG (el agente agrega aquí)
<!-- [AAAA-MM-DD] vX.Y — qué cambió y por qué -->
"""

STARTER_HOOKS_RUNLOGS = """Aquí el agente guarda un log por producto y corrida:
{producto}-{fecha}.md — qué se generó, decisiones, resultados del QA.
"""

STARTERS = {
 "ads-agent": {
    "MEMORIA_AGENTE.md": STARTER_ADS_MEMORIA,
    "referencias/LEEME.md": STARTER_ADS_REFS_LEEME,
 },
 "brolls-agent": {
    "APRENDIZAJES.md": STARTER_BROLLS_APRENDIZAJES,
    "reference/POINTERS.md": STARTER_BROLLS_POINTERS,   # overwrite del interno
 },
 "hooks-agent": {
    "MEMORIA_PROYECTO.md": STARTER_HOOKS_MEMORIA,
    "run-logs/LEEME.txt": STARTER_HOOKS_RUNLOGS,
 },
 "master-escala-tienda-completa": {
    # el flujo viejo de este doc (nombre de ZIP y conteo de archivos) quedó obsoleto
    "docs/CLAUDE_LEER_PRIMERO.md": (
      "# INSTRUCCIONES PARA CLAUDE — Leer primero\n\n"
      "Este paquete se instala con el **instalador estándar de Master Escala**:\n"
      "sigue los pasos de `INSTALAR.md` en la RAÍZ del ZIP (fuera de esta carpeta).\n\n"
      "No busques otros nombres de archivo ni valides conteos/checksums de versiones\n"
      "anteriores: `INSTALAR.md` es la única fuente de verdad para instalar.\n"
    ),
 },
}

# 2) Reescrituras puntuales por skill (find exacto → replace), ANTES de neutralizar rutas
STUDENT_EDITS = {
 "ads-agent": [
   ("SKILL.md",
    "Toma refs ganadoras de AGENTES/ADS EN IMAGEN DE REFERENCIA",
    "Toma refs ganadoras de tu banco local (~/.claude/skills/ads-agent/referencias/)"),
   ("SKILL.md",
    "(ej: SERUM ELEGANCE/ads/, chimuelitos-faja/ads/). La memoria del agente, los run-logs historicos y el dev workspace viven en AGENTES/Agente Static ADS/.",
    "(ej: MI-PRODUCTO/ads/). La memoria del agente vive en ~/.claude/skills/ads-agent/MEMORIA_AGENTE.md."),
   ("SKILL.md",
    "`/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/Agente Static ADS/MEMORIA_AGENTE.md`",
    "`~/.claude/skills/ads-agent/MEMORIA_AGENTE.md`"),
   ("SKILL.md",
    "- **Memoria + dev workspace + run-logs historicos:** `/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/Agente Static ADS/`",
    "- **Memoria del agente:** `~/.claude/skills/ads-agent/MEMORIA_AGENTE.md`"),
   ("SKILL.md",
    "(ej: `SERUM ELEGANCE/ads/`, `chimuelitos-faja/ads/`, `MARCAS/<producto>/ads/`)",
    "(ej: `MARCAS/<producto>/ads/`)"),
   ("SKILL.md",
    "2. **Banco de referencias** en `/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/ADS EN IMAGEN DE REFERENCIA/`",
    "2. **Banco de referencias** en `~/.claude/skills/ads-agent/referencias/` (guarda ahí tus ads ganadores — lee el LEEME de esa carpeta)"),
   ("SKILL.md",
    "(si el producto ya tiene proyecto en `Desktop/CLAUDE/`, usar esa)",
    "(si el producto ya tiene carpeta de proyecto, usar esa)"),
   ("SKILL.md",
    "- Si el nombre matchea `SERUM ELEGANCE`, usa `/Users/ivancaicedo/Desktop/CLAUDE/SERUM ELEGANCE/ads/`.\n",
    ""),
   ("SKILL.md",
    "- Si matchea `chimuelitos`, usa `/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/chimuelitos-faja/ads/`.\n",
    ""),
   ("SKILL.md",
    "- Si no hay match claro, **pregunta** la carpeta destino o crea `/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/ads-generados/{slug}/`.",
    "- **Pregunta** al estudiante la carpeta destino, o crea `~/ads-generados/{slug}/` (una carpeta por producto)."),
   # — unificar 10 vs 15 (el pipeline entero está construido para 10) —
   ("SKILL.md",
    "# Ads Agent — 15 anuncios estaticos por producto (5 TOFU + 5 MOFU + 5 BOFU)",
    "# Ads Agent — 10 anuncios estaticos por producto (mezcla TOFU/MOFU/BOFU)"),
   ("SKILL.md",
    "**REGLA OBLIGATORIA (instaurada por Ivan, 2026-05-26):** cada tanda son **15 anuncios** distribuidos por etapa del embudo:\n- **5 TOFU** (Top of Funnel — awareness, audiencia fria)\n- **5 MOFU** (Middle of Funnel — consideracion, audiencia warming)\n- **5 BOFU** (Bottom of Funnel — decision, audiencia caliente)",
    "**REGLA:** cada tanda son **10 anuncios** que mezclan etapas del embudo segun el `format_mix` del vertical:\n- **TOFU** (awareness, audiencia fria)\n- **MOFU** (consideracion, audiencia warming)\n- **BOFU** (decision, audiencia caliente)"),
   # — compliance gate local (el doc ahora viaja en reference/) —
   ("SKILL.md",
    "### Paso 7.4 — COMPLIANCE GATE bloqueante (lee `AGENTES/Agente Static ADS/COMPLIANCE_GATE.md`)",
    "### Paso 7.4 — COMPLIANCE GATE bloqueante (lee `reference/COMPLIANCE_GATE.md` de esta skill)"),
   ("SKILL.md",
    "(`COMPLIANCE_GATE.md` sección Catálogo)",
    "(`reference/COMPLIANCE_GATE.md` sección Catálogo)"),
   # — build_jobs.py no viaja: hablar de jobs.json —
   ("SKILL.md",
    "Reglas obligatorias en `build_jobs.py`:",
    "Reglas obligatorias al construir los prompts de `jobs.json`:"),
   ("SKILL.md",
    "corrige `build_jobs.py` y regenera `jobs.json`",
    "corrige los prompts y regenera `jobs.json`"),
   ("SKILL.md",
    "**Aplica el parche** modificando el dict del ad en `build_jobs.py` (o un script de override).",
    "**Aplica el parche** modificando el dict del ad en `jobs.json`."),
   # — skill externa de compliance = opcional, con fallback inline —
   ("SKILL.md",
    "1. Invoca la skill `tiktok-ad-compliance` pasandole, para cada uno de los 10 jobs:",
    "1. Aplica el filtro de compliance (con la skill `tiktok-ad-compliance` si esta instalada; si no, tu mismo con el checklist del Paso 7.4) a cada uno de los 10 jobs:"),
   ("SKILL.md",
    "El Paso 7.5 (filtro `tiktok-ad-compliance`) es obligatorio",
    "El Paso 7.5 (filtro de compliance) es obligatorio"),
   # — run-log en la carpeta del producto, no en la del profesor —
   ("SKILL.md",
    "Crea ademas `/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/Agente Static ADS/RUN_{YYYY-MM-DD}_{slug}.md`",
    "Crea ademas `{out_dir}/RUN_{YYYY-MM-DD}.md`"),
 ],
 "brolls-agent": [
   ("SKILL.md",
    "`/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/Agente b-rolls/`",
    "`~/.claude/skills/brolls-agent/`"),
   ("SKILL.md",
    "leer `AGENTES/Agente b-rolls/APRENDIZAJES.md`, sección",
    "leer `~/.claude/skills/brolls-agent/APRENDIZAJES.md`, sección"),
   ("SKILL.md",
    "`AGENTES/Agente b-rolls/APRENDIZAJES.md` → sección **LEDGER**",
    "`~/.claude/skills/brolls-agent/APRENDIZAJES.md` → sección **LEDGER**"),
   ("SKILL.md",
    "`/Users/ivancaicedo/Desktop/CLAUDE/{PRODUCTO}/b-rolls/`",
    "la carpeta del producto: `{PRODUCTO}/b-rolls/`"),
   ("SKILL.md",
    "→ `AGENTES/Agente b-rolls/MEMORIA_PROYECTO.md`",
    "→ `~/.claude/skills/brolls-agent/APRENDIZAJES.md`"),
   ("SKILL.md",
    "Reporte completo: `AGENTES/Agente b-rolls/research_seedance/SYNTHESIS_SEEDANCE.md`",
    "Las reglas de ese research ya están destiladas en `~/.claude/skills/brolls-agent/APRENDIZAJES.md`"),
   # — usar el helper con upload tmpfiles-first (catbox falla con Kie) —
   ("SKILL.md",
    "Usar `helpers/generate_videos.py` con Seedance 1.0 Pro image-to-video vía Kie.ai.",
    "Usar `helpers/generate_all_videos.py` con Seedance 1.0 Pro image-to-video vía Kie.ai."),
   ("SKILL.md",
    "Subir first-frame a catbox.moe (gratis, sin auth). Ya implementado en `helpers/generate_videos.py`.",
    "Subir first-frame a tmpfiles.org (URL con /dl/); catbox.moe falla con Kie. Ya implementado en `helpers/generate_all_videos.py`."),
 ],
 "hooks-agent": [
   ("SKILL.md",
    "`/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/Agente Generador de Hooks/`",
    "`~/.claude/skills/hooks-agent/`"),
   ("SKILL.md",
    "→ `AGENTES/Agente Generador de Hooks/MEMORIA_PROYECTO.md`",
    "→ `~/.claude/skills/hooks-agent/MEMORIA_PROYECTO.md`"),
 ],
 "agente-de-copy": [
   ("SKILL.md",
    "/Users/.../Desktop/CLAUDE/SERUM ELEGANCE/copys/anuncio-40s-2026-05-26.md",
    "MI-PRODUCTO/copys/anuncio-40s-2026-05-26.md"),
   # — cron/memoria del profesor fuera; via manual como default —
   ("SKILL.md",
    "**Opción B — Automatizado (Iván):**\nSkill `schedule` configurada para lunes 8am COT. Ver memoria del proyecto para el ID del cron.",
    "**Opción B — Automatizado (opcional):**\nSi tienes una skill de tareas programadas, puedes agendar el research para los lunes. Si no, la Opción A manual funciona perfecto."),
   ("SKILL.md",
    "Ver memoria: `~/.claude/projects/-Users-ivancaicedo-Desktop-CLAUDE/memory/agente_copy_project.md`",
    "La memoria del agente vive dentro de esta skill (`investigaciones/semanales/INDEX.md` + el changelog de abajo)."),
   ("README.md",
    "`~/.claude/projects/-Users-ivancaicedo-Desktop-CLAUDE/memory/agente_copy_project.md`",
    "La memoria del agente vive dentro de la skill (`investigaciones/semanales/`)."),
   # — research semanal: rutas del alumno ($HOME expande dentro de comillas) —
   ("investigaciones/PROMPT_RESEARCH_SEMANAL.md",
    "/Users/ivancaicedo/Desktop/CLAUDE/AGENTES/Agente de Copy/investigaciones/",
    "$HOME/.claude/skills/agente-de-copy/investigaciones/"),
   ("investigaciones/semanales/INDEX.md",
    "El research se ejecuta automaticamente via la skill schedule (Iván)",
    "Corre el prompt de `../PROMPT_RESEARCH_SEMANAL.md` cada lunes"),
 ],
 "setup-shopify": [
   ("steps/04-credenciales-env.md", "/ruta/a/setup-cod-stack", "$HOME/.claude/skills/setup-shopify"),
   ("steps/05-generar-token.md", "/ruta/a/setup-cod-stack", "$HOME/.claude/skills/setup-shopify"),
   ("steps/05-generar-token.md", "chmod +x setup-cod-stack/scripts", "chmod +x $HOME/.claude/skills/setup-shopify/scripts"),
   ("steps/08-tests-finales.md", "/ruta/a/setup-cod-stack", "$HOME/.claude/skills/setup-shopify"),
   ("scripts/generate-shopify-token.sh", "cp setup-cod-stack/assets/env.template .env", "cp $HOME/.claude/skills/setup-shopify/assets/env.template .env"),
 ],
 "build-shopify-store": [
   ("steps/06-theme-base.md",
    "cd /Users/ivancho/Desktop/Claude/[NOMBRE_PROYECTO]",
    "cd [CARPETA_DE_TU_PROYECTO]"),
   ("sections-ejemplos/footer.liquid",
    '"default": "ivancaicedoh@gmail.com"',
    '"default": ""'),
 ],
 "build-pdp-shopify": [
   ("SKILL.md",
    "shopify store auth --store=TIENDA.myshopify.com \\",
    "# Conexion a la tienda: usa el agente Setup Shopify (06) de Master Escala,\n   # que crea la app, los scopes y el token automaticamente. Comando de referencia:\n   # (no ejecutar) shopify store auth --store=TIENDA.myshopify.com \\"),
 ],
 "shopify-image-generator": [
   ("SKILL.md",
    "# Sistema Universal de Paginas de Producto para Shopify",
    "# Sistema Universal de Paginas de Producto para Shopify\n\n> **Credenciales:** antes de ejecutar cualquier script, carga tu llave:\n> `set -a && source \"$HOME/.claude/skills/shopify-image-generator/.env\" && set +a`"),
 ],
 "master-escala-tienda-completa": [
   ("docs/README_USUARIO.md",
    "~/Desktop/CLAUDE/[Nombre del producto]/",
    "~/MIS-PRODUCTOS/[Nombre del producto]/"),
 ],
}

# 3) Neutralización universal de nombres en .md (la doc habla al estudiante)
_UNIV = [
 (re.compile(r"Iv[áa]n Caicedo"), "Master Escala"),
 (re.compile(r"\bIv[áa]n\b"), "el usuario"),
]

# Arreglos regex por skill: (ruta-relativa, patrón, reemplazo)
RX_EDITS = {
 # copy: anotar en el árbol/README las carpetas que no viajan en la versión estudiantes
 "agente-de-copy": [
   ("SKILL.md", r"(?m)^(.*(?:frameworks/|referencias/|ejemplos/|transcripciones/).*)$",
    r"\1   ← (no incluido en esta versión; los destilados 00-05 traen lo accionable)"),
   ("README.md", r"(?m)^(.*(?:frameworks/|referencias/|ejemplos/).*)$",
    r"\1   ← (no incluido en esta versión)"),
   ("investigaciones/referentes/00-SINTESIS-MAESTRA.md",
    r"descargadas en `?referentes/transcripciones/`?",
    "destiladas en los documentos 00-05 de esta carpeta (las transcripciones crudas no viajan en esta versión)"),
 ],
 # pdp: tokens CSS utilizables sin build de Tailwind + URL de producto del profesor → placeholder
 "build-pdp-shopify": [
   ("assets-templates/SLUG-tokens.css", r"@theme\s*\{", ":root {"),
   ("helpers/generate_images_kie.py",
    r'PRODUCT_REF_URL\s*=\s*"https://[^"]+"',
    'PRODUCT_REF_URL = "PON_AQUI_LA_URL_PUBLICA_DE_LA_FOTO_REAL_DE_TU_PRODUCTO"'),
 ],
}

# Header de advertencia para helpers-plantilla con datos de un caso de ejemplo
TEMPLATE_HEADERS = {
 "brolls-agent": {
   "helpers/generate_images_nb2.py":
     "# ⚠️ PLANTILLA — Este helper contiene frases de fidelidad de avatar/producto de un\n"
     "# CASO DE EJEMPLO (skincare masculino). ANTES de correrlo con tu producto, reemplaza\n"
     "# esas frases (build_prompt) con los datos reales de tu product_template.json:\n"
     "# frasco_descripcion, rasgos del avatar (hoja 360°) y paleta. No las uses tal cual.\n",
 },
 "build-pdp-shopify": {
   "helpers/generate_images_kie.py":
     "# ⚠️ PLANTILLA — Edita PRODUCT_REF_URL (URL pública de la foto REAL de tu producto)\n"
     "# y la lista de JOBS antes de correr. Los prompts de ejemplo corresponden a un caso\n"
     "# de skincare masculino; adáptalos a tu producto.\n",
 },
}

def student_edition(skill_dir: Path, skill: str):
    # 0) extras que viajan + archivos que no
    for src, dest in EXTRAS.get(skill, []):
        if Path(src).exists():
            d = skill_dir / dest; d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, d)
    for rel in DELETES.get(skill, []):
        (skill_dir / rel).unlink(missing_ok=True)
    # 1) reescrituras exactas
    for rel, find, repl in STUDENT_EDITS.get(skill, []):
        f = skill_dir / rel
        if f.exists():
            t = f.read_text(errors="ignore")
            if find in t: f.write_text(t.replace(find, repl), encoding="utf-8")
    # 2) arreglos regex
    for rel, pat, repl in RX_EDITS.get(skill, []):
        f = skill_dir / rel
        if f.exists():
            t = f.read_text(errors="ignore")
            t2 = re.sub(pat, repl, t)
            if t2 != t: f.write_text(t2, encoding="utf-8")
    # 3) headers de plantilla en helpers con datos de ejemplo
    for rel, header in TEMPLATE_HEADERS.get(skill, {}).items():
        f = skill_dir / rel
        if f.exists():
            t = f.read_text(errors="ignore")
            if not t.startswith("# ⚠️ PLANTILLA"):
                lines = t.split("\n")
                ins = 1 if lines and lines[0].startswith("#!") else 0
                lines[ins:ins] = header.rstrip("\n").split("\n")
                f.write_text("\n".join(lines), encoding="utf-8")
    # 4) starters (van al final: pueden sobreescribir docs obsoletos)
    for rel, content in STARTERS.get(skill, {}).items():
        f = skill_dir / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(content, encoding="utf-8")
    # 5) neutralización de nombres en la doc
    for f in skill_dir.rglob("*.md"):
        try: t = f.read_text(errors="ignore")
        except Exception: continue
        t2 = t
        for pat, repl in _UNIV: t2 = pat.sub(repl, t2)
        if t2 != t: f.write_text(t2, encoding="utf-8")

def final_fixes(skill_dir: Path):
    """Post-portabilidad: gramática de la neutralización + tildes bash dentro de comillas."""
    for f in skill_dir.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in {".md",".sh",".txt",".py",".liquid",".json"}: continue
        try: t = f.read_text(errors="ignore")
        except Exception: continue
        t2 = (t.replace(' a el usuario',' al usuario').replace(' de el usuario',' del usuario')
                .replace('source "~/', 'source "$HOME/')
                .replace('ivancaicedoh@gmail.com','correo@tu-tienda.com'))
        if t2 != t: f.write_text(t2, encoding="utf-8")

def regen_manifest(skill_dir: Path):
    """Recalcula los checksums del MANIFEST.txt tras las ediciones (si existe)."""
    import hashlib
    mf = skill_dir / "MANIFEST.txt"
    if not mf.exists(): return
    out = []
    for line in mf.read_text(errors="ignore").splitlines():
        s = line.strip()
        if not s or s.startswith("#"): out.append(line); continue
        parts = s.split(None, 1)
        if len(parts) == 2 and (skill_dir / parts[1]).exists():
            h = hashlib.sha256((skill_dir / parts[1]).read_bytes()).hexdigest()
            out.append(f"{h}  {parts[1]}")
        # archivos que ya no existen: se omiten
    mf.write_text("\n".join(out) + "\n", encoding="utf-8")

def apply_portability(skill_dir: Path, skill: str):
    for rel, find, repl in PATCHES.get(skill, []):
        f = skill_dir / rel
        if f.exists():
            t = f.read_text(errors="ignore")
            if find in t: f.write_text(t.replace(find, repl), encoding="utf-8")
    for f in skill_dir.rglob("*"):
        if not f.is_file() or f.suffix.lower() in SKIP_EXT: continue
        try: t = f.read_text(errors="ignore")
        except Exception: continue
        if "/Users/ivancaicedo" not in t: continue
        t2 = t.replace(f"{ABSPREFIX}/AGENTES/.env", f"~/.claude/skills/{skill}/.env")
        t2 = t2.replace(f"{ABSPREFIX}/AGENTE CREACION DE VIDEOS/extracted/video-ads-agent-skill/.env", f"~/.claude/skills/{skill}/.env")
        t2 = t2.replace(ABSPREFIX, "~/MASTER-ESCALA")
        t2 = t2.replace("/Users/ivancaicedo", "~")
        t2 = t2.replace("/Users/ivancho/Desktop/Claude", "~/MIS-PRODUCTOS")
        t2 = t2.replace("/Users/ivancho", "~")
        if t2 != t: f.write_text(t2, encoding="utf-8")

def scrub(base: Path):
    for d in list(base.rglob("*")):
        if d.is_dir() and d.name in JUNK_DIRS: shutil.rmtree(d, ignore_errors=True)
    for f in list(base.rglob("*")):
        if not f.is_file(): continue
        nm = f.name
        if nm in JUNK_FILES or f.suffix in (".pyc",".pyo",".log"): f.unlink(missing_ok=True); continue
        if nm.startswith(".env") and nm not in KEEP_ENV_EXAMPLES: f.unlink(missing_ok=True)

def env_example(a):
    if not a["keys"]: return None
    L = ["# ═══════════════════════════════════════════════════════",
         f"#  {a['nombre']} — TUS llaves (nunca las de otra persona)",
         "#  Copia este archivo a  .env  y rellena tus valores.",
         "# ═══════════════════════════════════════════════════════",""]
    for k in a["keys"]:
        desc, url = KEY_INFO.get(k, (k, ""))
        L.append(f"# {desc}")
        if url: L.append(f"#   Consíguela en: {url}")
        default = "2024-10" if k=="SHOPIFY_API_VERSION" else ""
        L.append(f"{k}={default}"); L.append("")
    return "\n".join(L)

def instalar_md(a):
    skill=a["skill"]; keys=a["keys"]; keys_ask=a.get("keys_ask", keys)
    key_lines=""
    if keys_ask:
        rows=[]
        for k in keys_ask:
            desc,url=KEY_INFO.get(k,(k,""))
            rows.append(f"     - `{k}` → {desc}" + (f" (consíguela en {url})" if url else ""))
        key_lines="\n".join(rows)
    shopify_note = ("\n- ⚠️ IMPORTANTE: este agente necesita que el alumno ya haya instalado y corrido **Setup Shopify** "
                    "(su `.env` con la conexión de tienda). Si no lo ha hecho, guíalo a instalar primero `06-Setup-Shopify.zip`."
                    ) if a["shopify"] else ""
    knote = ("\n4. " + a["keys_note"]) if a.get("keys_note") else ""
    enote = ("\n\n> " + a["extra_note"]) if a.get("extra_note") else ""
    deps_brew=a.get("deps_brew") or []; deps_pip=a.get("deps_pip") or []
    paso_deps=""
    if deps_brew or deps_pip:
        checks=[]
        for d in deps_brew:
            binname = "yt-dlp" if d=="yt-dlp" else ("cwebp" if d=="webp" else d)
            checks.append(f"   - `command -v {binname} || brew install {d}`")
        if deps_pip:
            checks.append(f"   - `python3 -c \"import {', '.join(p.lower().replace('pillow','PIL').replace('google-genai','google.genai') for p in deps_pip)}\" 2>/dev/null || pip3 install --user {' '.join(deps_pip)}`")
        paso_deps = ("\n### PASO 2.5 — Verificar dependencias del computador\n"
                     "Ejecuta estas verificaciones e instala lo que falte (explícale al alumno qué es cada cosa; si no tiene Homebrew, guíalo a instalarlo desde https://brew.sh):\n"
                     + "\n".join(checks) + "\n")
    paso3 = "" if not keys else f"""
### PASO 3 — Configurar las llaves (.env)
1. `cp ~/.claude/skills/{skill}/.env.example ~/.claude/skills/{skill}/.env`
2. Pide al alumno **SUS PROPIAS** llaves, una por una (conversacional), y escríbelas en ese `.env`:
{key_lines}
3. Regla de oro: **NUNCA** uses llaves de otra persona ni las pegues tú. Si el alumno no tiene alguna, dale el link y explícale cómo sacarla.{knote}{shopify_note}
"""
    if not keys and (a.get("extra_note") or a["shopify"]):
        paso3 = f"""
### PASO 3 — Credenciales
Este agente NO configura llaves propias.{shopify_note}
"""
    return f"""# 🤖 AGENTE MASTER ESCALA · INSTALADOR AUTOMÁTICO v1
## {a['nombre']}

> {a['desc']}{enote}

---

### 👉 Para el alumno (haz esto)
1. Abre una **conversación NUEVA** en Claude Code.
2. **Adjunta este ZIP** al chat (sin descomprimirlo).
3. Escribe exactamente:  **`Instala este agente de Master Escala`**

Claude hace el resto. No necesitas saber nada técnico.

---

### 🛠️ INSTRUCCIONES PARA CLAUDE (seguir al pie de la letra)

Eres el instalador del **{a['nombre']}** de Master Escala. Deja la skill funcionando, en español, amable, sin exigir conocimientos técnicos.

### PASO 1 — Localizar el ZIP
Pregunta dónde guardó el ZIP (si dice "descargas" usa `~/Downloads`). Verifica con `ls` que existe.

### PASO 2 — Instalar la skill
1. `mkdir -p ~/.claude/skills`
2. `unzip -oq "<ruta-del-zip>" -d /tmp/me-inst-{skill}`
3. `mv "/tmp/me-inst-{skill}/{a['pkg']}/{skill}" ~/.claude/skills/{skill}`
4. `rm -rf /tmp/me-inst-{skill}`
5. Verifica: `ls ~/.claude/skills/{skill}/SKILL.md`
{paso_deps}{paso3}
### PASO {'4' if paso3 else '3'} — Listo
- Confirma: "✅ **{a['nombre']}** instalado y listo."
- Explica cómo usarlo: {a['trigger']}.
- Ofrece ayudarlo a arrancar su primer caso.

**FIN. No hagas nada fuera de estos pasos.**
"""

def leeme(a):
    return (f"{a['nombre']} — Master Escala\n\n"
            f"{a['desc']}\n\n"
            "CÓMO INSTALAR:\n"
            "1) Abre una conversación nueva en Claude Code.\n"
            "2) Adjunta este ZIP al chat (sin descomprimir).\n"
            '3) Escribe: "Instala este agente de Master Escala".\n\n'
            "Claude lo instala solo y te pide TUS propias llaves API si hacen falta.\n")

def stage_skill(a, tmp: Path):
    """Deja el contenido de la skill en tmp/<skill>/ ."""
    dst = tmp / a["skill"]; src = a["src"]
    if str(src).endswith(".zip"):
        ex = Path(tempfile.mkdtemp())          # FUERA del árbol que se comprime
        with zipfile.ZipFile(src) as z: z.extractall(ex)
        tops=[p for p in ex.iterdir() if p.is_dir()]
        shutil.copytree(tops[0], dst)
        shutil.rmtree(ex, ignore_errors=True)
    else:
        shutil.copytree(src, dst)
    return dst

def package(a, blocklist):
    pkg=a["pkg"]
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td); base=tmp/pkg; base.mkdir()
        skill_dir = stage_skill(a, base)          # base/<pkg>/<skill>/
        scrub(base)
        student_edition(skill_dir, a["skill"])    # pulido edición alumno (extras + starters + reescrituras)
        apply_portability(skill_dir, a["skill"])  # arregla cargadores + neutraliza rutas
        final_fixes(skill_dir)                    # gramática + bash quoting
        regen_manifest(skill_dir)                 # checksums coherentes tras editar
        # instalador estándar (reemplaza cualquiera viejo)
        (base/"INSTALAR.md").write_text(instalar_md(a), encoding="utf-8")
        (base/"LEEME.txt").write_text(leeme(a), encoding="utf-8")
        ee=env_example(a)
        if ee: (skill_dir/".env.example").write_text(ee, encoding="utf-8")
        # escaneo ANTES de comprimir
        hits, homepaths = scan_tree(base, blocklist)
        if hits:
            return dict(pkg=pkg, ok=False, reason="LLAVES DETECTADAS", hits=hits[:10])
        # comprimir
        outzip = DEST/f"{a['n']}-{pkg}.zip"
        if outzip.exists(): outzip.unlink()
        with zipfile.ZipFile(outzip,"w",zipfile.ZIP_DEFLATED) as z:
            for f in sorted(base.rglob("*")):
                if f.is_file(): z.write(f, f.relative_to(tmp))
        # RE-escaneo del zip ya hecho
        with tempfile.TemporaryDirectory() as td2:
            with zipfile.ZipFile(outzip) as z: z.extractall(td2)
            hits2,_ = scan_tree(Path(td2), blocklist)
        if hits2:
            outzip.unlink(missing_ok=True)
            return dict(pkg=pkg, ok=False, reason="LLAVES EN ZIP (abortado)", hits=hits2[:10])
        size=outzip.stat().st_size//1024
        return dict(pkg=pkg, ok=True, zip=str(outzip), size_kb=size, homepaths=homepaths)

def main():
    bl = build_blocklist()
    print(f"🔐 Lista negra: {len(bl)} valores reales a bloquear\n")
    results=[]
    for a in AGENTES:
        if not Path(a["src"]).exists():
            print(f"⚠️  {a['pkg']}: FUENTE NO EXISTE ({a['src']})"); results.append(dict(pkg=a['pkg'],ok=False,reason="fuente inexistente")); continue
        r=package(a, bl); results.append(r)
        if r["ok"]:
            hp = f"  · ⚠️ rutas /Users/ivancaicedo en {len(r['homepaths'])} archivo(s)" if r.get("homepaths") else ""
            print(f"✅ {a['n']}-{a['pkg']}.zip  ({r['size_kb']} KB){hp}")
        else:
            print(f"🔴 {a['pkg']}: {r['reason']}")
            for h in r.get("hits",[]): print("      ", h)
    ok=sum(1 for r in results if r.get("ok"))
    print(f"\n{ok}/{len(AGENTES)} paquetes generados en:\n  {DEST}")
    return results

if __name__=="__main__":
    main()
