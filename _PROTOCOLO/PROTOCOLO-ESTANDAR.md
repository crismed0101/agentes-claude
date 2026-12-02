# 📐 Protocolo estándar — Agentes Master Escala para alumnos

> Documento interno (Iván). Define **cómo se empaqueta y comparte** cualquier agente para que el alumno lo instale **siempre igual** y **jamás salga una llave**. Última actualización: 2026-07-29.

---

## 1. La regla de oro (seguridad)

**Nunca sale una llave, token, secret ni ruta personal en un archivo compartido.**

- Las llaves reales viven **solo** en tus archivos de trabajo (`AGENTES/.env`, `.mcp.json`, etc.), que **no** se empaquetan.
- Cada agente incluye un **`.env.example` con placeholders** (`your_kie_api_key_here`), nunca valores reales.
- El alumno pone **sus propias** llaves al instalar.

Esto no depende de acordarse: lo **fuerza el empaquetador** (ver §4).

---

## 2. Estructura estándar de cada paquete

Cada `NN-Nombre.zip` contiene **una sola carpeta** con esta forma:

```
Nombre-Agente/
├── INSTALAR.md         ← marca "AGENTE MASTER ESCALA · INSTALADOR v1" + pasos para Claude
├── LEEME.txt           ← 3 líneas para el alumno
└── <skill>/            ← la skill (nombre real, ej: ads-agent)
    ├── SKILL.md
    ├── .env.example    ← solo placeholders (si el agente usa llaves)
    └── ...archivos...
```

Al instalar, Claude mueve `<skill>/` a `~/.claude/skills/<skill>/`.

---

## 3. Cómo lo instala el alumno (universal)

1. Conversación nueva en Claude Code.
2. Adjunta el `.zip` (sin descomprimir).
3. Escribe: **“Instala este agente de Master Escala”.**

Claude lee `INSTALAR.md`, instala la skill, crea el `.env` desde `.env.example` y le pide **sus** llaves. Es idéntico para los 9 agentes y para cualquiera nuevo.

---

## 4. El empaquetador y su reja anti-llaves (`empaquetar.py`)

Un solo comando genera todos los ZIP:

```bash
python3 "_PROTOCOLO/empaquetar.py"
```

Para cada agente hace, en orden:

1. **Copia** la skill limpia (desde `~/.claude/skills/` o su ZIP curado).
2. **Limpia** basura y secretos: borra `.env` real, `.mcp.json`, `.git`, `venv`, `__pycache__`, `.DS_Store`, `*.log`, credenciales. Conserva solo `.env.example`.
3. **Portabilidad:** arregla los cargadores que leían tu `.env` por ruta absoluta (ahora leen el `.env` local de la skill) y **neutraliza toda ruta `/Users/ivancaicedo/...`**.
4. **Añade** el `INSTALAR.md` estándar + `.env.example` (con las llaves que ese agente pide) + `LEEME.txt`.
5. **Escanea** contra una *lista negra* (tus valores reales, leídos solo en memoria) + patrones de llave (AIza…, shpat_…, sk-…, hex de 32/64…). Si aparece algo → **aborta, no genera el ZIP**.
6. **Comprime** y **vuelve a escanear el ZIP ya hecho**. Si algo se coló → lo borra.

> Nada se comparte sin pasar esa reja **dos veces** (antes y después de comprimir).

### Verificación independiente
```bash
bash "_PROTOCOLO/verificar.sh"
```
Revisa cada ZIP final: cero llaves, cero rutas personales, cero `.env` real.

---

## 5. Cómo agregar un agente nuevo (ej. Editor de Video)

1. Deja la skill lista y **limpia** (sin `.env` real) en `~/.claude/skills/<skill>/` (o un ZIP curado).
2. Abre `empaquetar.py` y agrega una entrada a la lista `AGENTES`:
   ```python
   dict(n="10", pkg="Agente-Editor-de-Video", nombre="Agente Editor de Video",
        skill="editor-de-video", src=SKILLS/"editor-de-video",
        keys=[], shopify=False,
        trigger='escribe "/editor-de-video"',
        desc="Edita tus videos automáticamente (subtítulos, cortes, etc.)."),
   ```
   - `keys`: solo las llaves que use (usa los nombres de `KEY_INFO`).
   - Si el helper carga un `.env` por ruta absoluta, agrega un arreglo en `PATCHES` para hacerlo portable.
3. Corre `python3 empaquetar.py` y luego `bash verificar.sh`.
4. Listo: el nuevo `10-Agente-Editor-de-Video.zip` queda con el mismo instalador y la misma reja.

---

## 6. Pendiente de calidad (recomendado antes de escalar)

El empaquetado y la seguridad están **cerrados**. Falta una capa de **pulido por agente** para que corran redondo en la máquina del alumno:

- Algunas `SKILL.md` describen **tu flujo interno** (memorias, carpetas de proyecto). No rompen, pero conviene redactarlas “para alumno”.
- **Anuncios Estáticos** y **B-Rolls** dependen de **bancos de referencia** tuyos (imágenes/video) que no van en el ZIP. Hay que decidir: incluir un set inicial, o que el agente le pida sus archivos al alumno.
- Recomendado: **probar 1 agente de punta a punta** (instalar en limpio + correr un caso) antes de entregarlo masivamente. Empezar por el que enseñes primero.
