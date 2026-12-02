# 📦 Manifiesto — Agentes Master Escala para alumnos

Actualizado: 2026-07-29 · Protocolo v1.1 (pulido edición alumno) · Empaquetados con `_PROTOCOLO/empaquetar.py`

Todos los ZIP están **verificados sin llaves ni rutas personales** (`_PROTOCOLO/verificar.sh` → ✅) y pasaron una **auditoría adversarial** (9 revisores independientes simulando la máquina de un alumno) cuyos hallazgos fueron corregidos (29/29 fixes verificados).

| # | ZIP | Skill destino | Llaves que pide | Requiere | Estado |
|---|-----|---------------|-----------------|----------|--------|
| 01 | `01-Agente-de-Copy.zip` | `agente-de-copy` | — | — | ✅ listo |
| 02 | `02-Agente-Anuncios-Estaticos.zip` | `ads-agent` | Gemini · Kie | su banco de refs (trae guía) | ✅ listo |
| 03 | `03-Agente-B-Rolls.zip` | `brolls-agent` | Gemini · Kie | ffmpeg/yt-dlp (instalador los verifica) | ✅ listo |
| 04 | `04-Agente-Hooks.zip` | `hooks-agent` | Gemini · Kie · ElevenLabs | ffmpeg (instalador lo verifica) | ✅ listo |
| 05 | `05-Agente-Pagina-Ventas-PDP.zip` | `build-pdp-shopify` | Kie | Setup Shopify (06) + tienda del Constructor (07)* | ✅ listo* |
| 06 | `06-Setup-Shopify.zip` | `setup-shopify` | Gemini · dominio tienda | — (instalar 1º) | ✅ listo |
| 07 | `07-Constructor-Tienda.zip` | `build-shopify-store` | — (usa el .env del proyecto) | Setup Shopify (06) | ✅ listo |
| 08 | `08-Tienda-Completa.zip` | `master-escala-tienda-completa` | — (usa el .env del proyecto) | Setup Shopify (06) | ✅ listo |
| 09 | `09-Generador-Imagenes.zip` | `shopify-image-generator` | Gemini | — | ✅ listo |

\* **05-PDP:** sus 15 secciones base usan el sistema de estilos del tema que crea el **Constructor de Tienda (07)**. En un tema ajeno (Dawn puro, etc.) hay que usar el patrón de secciones autocontenidas que el propio SKILL.md documenta. La nota va en su INSTALAR.md.

## Qué incluye el pulido "edición alumno" (v1.1)
- **Conocimiento que viaja:** memorias/aprendizajes curados pre-cargados (gotchas Kie, reglas de fidelidad, compliance), docs de framework de Hooks (00-05 + trigger_words) y B-Rolls (01-04), COMPLIANCE_GATE de Ads.
- **Instaladores con dependencias:** verifican/instalan ffmpeg, yt-dlp, jq, webp, pip packages según el agente.
- **Cero flujo del profesor:** sin rutas personales, sin memorias externas, sin crons ajenos, sin emails/URLs de tiendas del profesor; helpers-plantilla marcados con header ⚠️ PLANTILLA.
- **Coherencia interna:** 10 anuncios en todo el pipeline de Ads, vocabulario de formatos alineado a `taxonomy.json`, MANIFEST con checksums válidos, versión de API Shopify unificada (2026-04).

### Cómo regenerar todo
```bash
python3 "_PROTOCOLO/empaquetar.py"   # reconstruye los 9 ZIP (reja anti-llaves incluida)
bash    "_PROTOCOLO/verificar.sh"    # verificación independiente
```

### Agentes que faltan (en progreso)
- **Editor de Video** — al estar listo se agrega a `empaquetar.py` (una entrada) y sale con el mismo protocolo (§5 del protocolo).
- Adaptador de Anuncios — scaffold, aún no shippable.
