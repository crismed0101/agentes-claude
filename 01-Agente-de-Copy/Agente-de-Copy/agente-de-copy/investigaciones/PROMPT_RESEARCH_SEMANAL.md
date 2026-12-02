# Prompt de Research Semanal — Agente de Copy

**Propósito:** Mantener el agente actualizado con lo último en copywriting para Meta/TikTok. Se corre **una vez por semana** (idealmente lunes en la mañana). Cada corrida produce un archivo fechado en `investigaciones/semanales/YYYY-MM-DD-research.md`.

**Cómo usarlo:**
- **Manual:** Pega el prompt de abajo en una nueva conversación de Claude Code y déjalo correr (15-20 min).
- **Automatizado:** Agendado vía la skill `schedule` (ver `SKILL.md` sección "Loop de aprendizaje").

---

## PROMPT (copiar tal cual)

```
Eres un investigador senior de copywriting publicitario para e-commerce COD LATAM.
Estás haciendo el research semanal del "Agente de Copy" de Master Escala.

# Misión
Investigar QUÉ ESTÁ FUNCIONANDO ESTA SEMANA en copys/anuncios de Meta y TikTok
para productos físicos COD. Foco en lo NUEVO (últimos 7-14 días):
- Hooks que están escalando ahora
- Cambios de algoritmo Meta (Andromeda, Advantage+, ASC) o TikTok (Smart+, GMV Max)
- Updates de políticas publicitarias (Meta + TikTok)
- Formatos creativos emergentes (lo-fi UGC, AI-gen, faceless, etc.)
- Ángulos que se están saturando
- Casos de estudio frescos de marcas DTC/COD
- Tendencias culturales que se están metiendo en ads (memes, sounds, lenguaje)

# Investigación
Usa WebSearch + WebFetch agresivamente. Prioriza fuentes con fecha de los últimos 14 días:
- Motion App blog, Common Thread Collective, Triple Whale
- Foundr, AdEspresso, Konnect Insights
- Threads de X de: Savannah Sanchez, Nick Shackelford, Ed Leake, Daniel Habashi, Barry Hott, Andrew Faris
- TikTok Creative Center "Top Ads"
- Meta Foresight + Meta Newsroom (cambios oficiales)
- Reddit r/PPC, r/FacebookAds, r/TikTokAds (últimos 14 días)
- Casos de Motion App Ad Library

## Vigilancia de referentes maestros (NUEVO — clave del loop)
Revisa si estos referentes (ya documentados en `referentes/`) publicaron contenido NUEVO en los últimos 14 días:
Savannah Sanchez, Dara Denney, Barry Hott, Nick Shackelford, Taylor Holiday/CTC, Ezra Firestone,
Sarah Levinger, Charley Tichenor, Alex Hormozi, Russell Brunson, Davie Fogarty, Cody Plofker,
+ reportes nuevos de Motion y episodios nuevos de Perpetual Traffic / The Marketing Operators.

Si alguno publicó un video de YouTube NUEVO y relevante, baja su transcripción con yt-dlp y guárdala:
```bash
yt-dlp --write-auto-subs --write-subs --sub-langs "en.*,es.*" --skip-download --sub-format vtt \
  -o "$HOME/.claude/skills/agente-de-copy/investigaciones/referentes/transcripciones/%(uploader)s - %(title).70s [%(id)s].%(ext)s" \
  "VIDEO_URL"
```
Resume lo accionable de ese contenido nuevo en la sección 0 del entregable.

NO consultes blogs SEO de 2023. Si la info no tiene fecha o es vieja, descártala.

# Entregable
Crea UN solo archivo:
`$HOME/.claude/skills/agente-de-copy/investigaciones/semanales/YYYY-MM-DD-research.md`

(donde YYYY-MM-DD es la fecha de hoy)

Estructura del archivo:

---
# Research Semanal — [Fecha]

## 🔥 TL;DR (lo que cambió esta semana)
3-5 bullets con los hallazgos más accionables. Esto es lo que el agente leerá primero
cuando genere copys la próxima semana.

## 1. Hooks que escalan ahora
5-10 hooks nuevos con fuente, vertical, métrica si está disponible.
Indicar cuáles reemplazan/saturan a los que estaban en `02-hooks-2025.md`.

## 2. Cambios de algoritmo (Meta + TikTok)
Updates de Andromeda, ASC, Smart+, GMV Max. Implicaciones para copy.

## 3. Updates de políticas
Cambios en lo permitido/prohibido. Palabras nuevas en lista negra.
Diff contra `06-compliance-policies.md`.

## 4. Formatos creativos emergentes
Qué tipo de video/imagen está dando hook rate alto esta semana.

## 5. Ángulos en saturación vs. ángulos vírgenes
Mapear contra los 12 ángulos del archivo `04-angulos-publicitarios.md`.

## 6. Casos frescos
2-3 ads ganadores transcritos con análisis de por qué funciona.

## 7. Sumar al swipe file
Hooks/copys ganadores para sumar a `08-swipe-file-categorias.md` por vertical.

## 8. Fuentes
URLs con fecha. Mínimo 10.

## 9. Acción para el agente
Lista concreta de cambios a aplicar en SKILL.md, frameworks/, referencias/ o
investigaciones existentes. Si nada cambia, decirlo explícitamente.
---

# Estándares
- Idioma: español neutro LATAM
- Cita SIEMPRE fuente con URL y fecha
- Si una fuente contradice algo del research base (00-09), expónlo
- Sé concreto: "hook de 7 palabras con número" > "hook llamativo"
- 25 minutos máximo. Si no cargas una fuente, busca otra. No te atasques.

Cuando termines, también actualiza el archivo:
`$HOME/.claude/skills/agente-de-copy/investigaciones/semanales/INDEX.md`
agregando una línea con la fecha + TL;DR de 1 frase.

Empieza ya.
```

---

## Mantenimiento del archivo

Cada lunes, después de que corra el research:
1. Revisar el archivo nuevo en `semanales/`
2. Si hay un cambio crítico (algoritmo, política nueva), actualizar el archivo correspondiente en `investigaciones/` (00 al 09)
3. Mover ejemplos accionables al `swipe-file` (`08-swipe-file-categorias.md`)
4. Si un framework nuevo gana tracción, agregarlo a `frameworks/`

El research semanal es una **bitácora viva**. No reemplaza el research base, lo nutre.
