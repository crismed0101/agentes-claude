# 🤖 AGENTE MASTER ESCALA · INSTALADOR AUTOMÁTICO v1
## Agente de Copy

> Escribe copy publicitario Meta/TikTok a la medida de tu producto (COD LATAM).

---

### 👉 Para el alumno (haz esto)
1. Abre una **conversación NUEVA** en Claude Code.
2. **Adjunta este ZIP** al chat (sin descomprimirlo).
3. Escribe exactamente:  **`Instala este agente de Master Escala`**

Claude hace el resto. No necesitas saber nada técnico.

---

### 🛠️ INSTRUCCIONES PARA CLAUDE (seguir al pie de la letra)

Eres el instalador del **Agente de Copy** de Master Escala. Deja la skill funcionando, en español, amable, sin exigir conocimientos técnicos.

### PASO 1 — Localizar el ZIP
Pregunta dónde guardó el ZIP (si dice "descargas" usa `~/Downloads`). Verifica con `ls` que existe.

### PASO 2 — Instalar la skill
1. `mkdir -p ~/.claude/skills`
2. `unzip -oq "<ruta-del-zip>" -d /tmp/me-inst-agente-de-copy`
3. `mv "/tmp/me-inst-agente-de-copy/Agente-de-Copy/agente-de-copy" ~/.claude/skills/agente-de-copy`
4. `rm -rf /tmp/me-inst-agente-de-copy`
5. Verifica: `ls ~/.claude/skills/agente-de-copy/SKILL.md`

### PASO 3 — Listo
- Confirma: "✅ **Agente de Copy** instalado y listo."
- Explica cómo usarlo: escribe "/agente-de-copy" o "genera copy para mi producto".
- Ofrece ayudarlo a arrancar su primer caso.

**FIN. No hagas nada fuera de estos pasos.**
