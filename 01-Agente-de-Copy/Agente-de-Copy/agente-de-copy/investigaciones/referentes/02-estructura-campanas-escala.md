# Referentes — Estructura de Campañas, Testing & Escala

> Investigación construida encima de `05-algoritmos-2025.md`. No se repite lo ya documentado sobre Andromeda, ASC, Smart+ y GMV Max. Este archivo responde las preguntas operativas concretas que ese archivo dejó abiertas.

**Fecha:** 2026-06-01  
**Fuentes primarias:** Transcripciones de 4 videos de YouTube + 8 artículos verificados de operadores reales.

---

## Respuestas directas a las preguntas clave

### ¿Cuántos ads se deben poner por campaña/adset hoy?

**Respuesta más clara encontrada — Nick Shackelford (Foundr, 2026):**

> "They usually fall in a couple of buckets. The biggest bucket would be they have **too many ads. Too many ads and too little of adsets and too little of campaigns**. When you go into each of these campaigns, it's small iterations of things that have worked in the past and it's like 10 or 15 of these. And so on a daily basis that ad might get a couple dollars of spend or the spend gets concentrated to like maybe two or three, but those aren't the ones that are driving the revenue."

**Número concreto de la industria consolidado de múltiples fuentes:**

| Tipo de cuenta | Ads por ad set | Fuente |
|---|---|---|
| Testing inicial / smoke test | 3–5 ads conceptualmente distintos | Nick Shackelford (Open Residency 2025) |
| Cuenta en crecimiento (ABO) | 6–10 variaciones por ad set | Smart Marketer / Denis Paskalev (2025) |
| ASC / Advantage+ Sales | 10–20 creativos en toda la campaña | CTC, Alex Neiman (2026) |
| Cuenta de escala alta | 20–50 creativos en ASC, renovando 3–5 semanales | Multiple operators (2026) |

**Regla universal de Nick Shackelford:** "Menos campañas, menos ad sets, más presupuesto concentrado por ad set. Un ad set con $500/día supera a cinco ad sets con $100/día cada uno porque el algoritmo tiene más datos para aprender."

---

### Estructura de cuenta recomendada (Meta)

**Framework del consenso 2025-2026:**

```
CUENTA META
├── CAMPAÑA 1: ASC / Advantage+ Sales (60–70% del presupuesto total)
│   └── Ad Set único (broad, sin exclusiones)
│       └── 10–20 creativos distintos conceptualmente
│           (6% de los ads generan el 66% del spend — CTC/Motion 2026)
│
├── CAMPAÑA 2: Manual testing / ABO (20–30% del presupuesto)
│   ├── Ad Set A — Concepto/ángulo nuevo #1 (3–5 ads)
│   └── Ad Set B — Concepto/ángulo nuevo #2 (3–5 ads)
│
└── CAMPAÑA 3: Retargeting (10% del presupuesto, opcional)
    └── Solo cuando el pool de retargeting supera 10,000 personas
```

**Principio de Nick Shackelford — "Organizar por narrativa, no por audiencia":**

> "We're already in this era of I am organizing the ad account based upon the assets, creative and angles and stories that I'm telling. So when I log into my ad account, it might look like 'Feel Better Tomorrow' — but everything underneath it is just a consistent story from the landing page all the way through."

**CTC — Fórmula para calcular máximo de ad sets:**
```
Máximo ad sets = (Presupuesto semanal ÷ CPA objetivo) ÷ 50
```
Ejemplo: $7,000/semana de presupuesto, CPA objetivo $35 → (7,000 ÷ 35) ÷ 50 = 4 ad sets máximo.  
Lógica: Meta necesita ~50 conversiones semanales por ad set para salir de la fase de aprendizaje.

---

### Estructura de cuenta recomendada (TikTok)

**Para TikTok Shop (GMV Max obligatorio desde julio 2025):**

```
CUENTA TIKTOK SHOP
└── CAMPAÑA GMV MAX
    └── Ad Group único por línea de producto
        └── Creativos precargados como Spark Ads / contenido orgánico
            Mínimo: 3–5 videos
            Óptimo: 10+ videos con distintos ángulos
```
- No se suben creativos directamente: deben existir primero como contenido orgánico autorizado o Spark Ads.
- No mezclar SKUs radicalmente distintos en el mismo ad group.
- Solo incluir productos con al menos $1,500 GMV en los últimos 7 días.

**Para TikTok website (Smart+ sin TikTok Shop):**

```
CUENTA TIKTOK WEBSITE
├── CAMPAÑA Smart+ — Prospecting
│   └── Ad Group (1–2 grupos, targeting broad)
│       └── 3–6 video creatives por asset group
│           (máximo: 30 asset groups / campaña, 50 creativos / asset group)
│
└── CAMPAÑA Manual — Testing (solo si tienes pixel maduro)
    └── ABO, $50/día por ad set
```

**Umbral para escalar:** esperar 25 conversiones antes de tocar; aprendizaje completo a 50 conversiones (7–10 días).  
**Budget change:** máximo +20–30% por ajuste para no resetear el aprendizaje.

---

### Presupuesto de testing y cadencia de creativos

**La regla 70/30 — Nick Shackelford (confirmada en 2 transcripciones):**

> "What's healthy and what we're trying to strive for is a 70/30. We're trying to have **70% of the dollars going towards what we have conviction in what's working. 30% going towards things** [new]."

**Fórmula de volumen de creativos (del archivo 05-algoritmos-2025.md, confirmada por operators):**

| Gasto mensual | Ads nuevos / mes | Por semana | Fuente |
|---|---|---|---|
| $3,000 USD | 1 | <1 | Heurística industria |
| $30,000 USD | 10 | 2–3 | Meta / Smart Marketer |
| $100,000 USD | 33 | 8 | Meta |
| $300,000 USD | 100 | 25 | Meta |

**CTC Data Point crítico:** "3.5% de los ads generan el 66% del gasto total de la cuenta." Implicación: no lanzar más creativos; lanzar mejores creativos con más diversidad estructural.

**Cadencia recomendada para cuentas de escala media ($10k–$50k/mes):**
- 2–4 creativos nuevos por semana.
- Cada creativo debe ser estructuralmente distinto (persona, dolor, ángulo emocional, formato).
- Prioridad: renovar el hook primero; si el hook falla, reemplazar todo el concepto.
- Refresh de toda la biblioteca cada 30–45 días (frecuencia >3.0 en prospecting = señal urgente).

**Ezra Firestone — Regla de incremento de presupuesto:**
- Presupuestos pequeños (<$1,000/día): se puede doblar.
- Presupuestos grandes (>$1,000/día): máximo +50% por ajuste para no desestabilizar el aprendizaje.

---

### Reglas para matar vs escalar

**Framework "Acordeón" de Nick Shackelford:**

> "Three decisions on each day: If it's working, I either increase the budget. If it's not working, I decrease the budget. Or if it's too soon to tell, I leave it be. Then I accordion out. I go to the past three days of trend. [...] Then I accordion out again to seven days."

**Tabla de umbrales de decisión consolidada:**

| Métrica | Matar | Escalar | Dejar correr |
|---|---|---|---|
| Hook rate (3s views/impressions) | <25% después de día 3–4 | >40% después de día 3 | 25–40% |
| CTR link click | <0.40% | >1.5% | 0.40%–1.5% |
| CPM | >$100 (señal de problema de cuenta/audiencia) | — | — |
| CPA vs objetivo | >2x objetivo sin conversiones en días 4–7 | ≤0.8x objetivo | 0.8x–1.3x |
| Frecuencia prospecting | — | — | >3.0 = refresh urgente |
| Conversiones acumuladas (TikTok) | <25 en 7 días = insuficiente para juzgar | >50 = escalar | 25–50 = observar |

**Regla de timing para no matar antes de tiempo:**
- **Meta:** No matar antes del día 3–4. El ciclo de aprendizaje de la fase inicial dura 72h mínimo.
- **TikTok:** No matar antes de 25 conversiones o 7 días.
- **Señal falsa más común (Nick Shackelford):** El spend se concentra en 2–3 ads del ad set y los demás parecen "muertos". No matarlos inmediatamente — puede ser distribución natural del algoritmo.

**Graduación de escala — Nick Shackelford:**

> "Graduation period: I prove this out at a certain level in my testing campaign and I'm going to duplicate it into another campaign, isolate it and maybe make variations and then launch it."

Vs.

> "Scale it where it lies. If it's performing in the ad account, rule one: don't fix it if it's not broken. Increase the budget."

Aplicar "graduation" para creativos completamente nuevos. Aplicar "scale where it lies" para ads ya validados.

---

### ¿Cómo cambió la estructura con Advantage+ / ASC / Smart+? Consolidación

**El cambio fundamental (consenso de todos los operadores, 2025–2026):**

Antes (pre-2023):
- Múltiples campañas por audiencia (lookalike + interest + broad + retargeting).
- 3–5 ad sets por campaña.
- 3–5 ads por ad set.
- El media buyer controlaba el targeting.

Ahora (post-Andromeda/ASC):
- 1–2 campañas por objetivo de conversión.
- ASC como campaña principal con la mayoría del presupuesto.
- El algoritmo hace el targeting; el anunciante controla solo el creativo.
- **El número de campañas bajó. El número de creativos distintos en una sola campaña subió.**

**Meta ASC — Asignación de presupuesto 2026:**
- 60–70% del presupuesto total → ASC.
- 20–30% → campaña manual de testing.
- 10% → retargeting (solo si el pool supera 10,000 personas).

**Regla de cap de clientes existentes dentro de ASC:**
Fijar el cap de existing customer budget en 10–25% del total de la campaña ASC. Sin este cap, el algoritmo sobre-indexa en retargeting (conversiones que habrían ocurrido de todas formas) y el CPA reportado parece excelente pero la adquisición incremental es baja.

---

## Nick Shackelford

### Síntesis accionable

Nick opera desde el lado del operador con visión de P&L real, no de agencia teórica. Sus aportes más accionables para el Agente de Copy:

**1. El smoke test como primer paso universal:**
Antes de invertir en video, lanzar 3 imágenes estáticas con la misma imagen del producto y 3 textos distintos (cada uno un ángulo/value prop diferente). El ángulo que genera mejores micrométricas (CTR, clicks) dicta qué video producir después. "Start with an image product-on-white callout — that's the easiest thing to get live and it's my smoke test."

**2. Organización de cuenta por narrativa:**
En lugar de campañas por tipo de audiencia, organizar el ad account por historia/ángulo. Ejemplo: una campaña para "el ángulo de reemplazo de alcohol" y otra para "el ángulo social/amigos". Cada campaña es una historia coherente de landing page + creativo + copy.

**3. El error más común que ve en 20–40 cuentas por semana:**
"They have too many ads. Too many ads and too little of adsets and too little of campaigns." La solución: consolidar ad sets, aumentar presupuesto por ad set, mantener diversidad creativa pero dentro de menos contenedores.

**4. Regla 70/30:**
70% del presupuesto a lo que ya funciona. 30% a testing de lo nuevo. En momentos de aprieto financiero se puede ir hasta 100/0 temporalmente.

**5. Creative es el único targeting que queda:**
> "The narratives and stories being told within your ad account is more important than the audiences in which you're choosing to tell this to."

### Frameworks

- **Smoke test → video:** imagen primero para validar ángulo → video para ampliar el ganador.
- **Accordion view:** decisiones de budget basadas en tendencia de hoy + 3 días + 7 días, no en un solo día.
- **Doors of influence** (de menor a mayor impacto): (1) optimización de campaña, (2) nuevo creativo, (3) nuevo avatar/persona, (4) nueva landing con oferta única.
- **Graduation vs Scale-in-place:** duplicar en nueva campaña para creativos nuevos vs subir presupuesto donde está para creativos ya validados.

### Quotes textuales clave

> "Creative is a strategy. There's no other way around it because now you don't have buttons to pull or targeting that you want to play with."

> "The biggest bucket [mistake] would be they have too many ads. Too many ads and too little of adsets and too little of campaigns."

> "70% of the dollars going towards what we have conviction in what's working. 30% going towards things [new]."

> "The difference between a really good [media buyer] and a bad one is they know how to spend money — they've seen the scenarios in which they should increase the budget and they've seen the scenarios in which they should reduce the budget."

### Videos consultados

1. **The New Way to Run Meta Ads in 2025** — Open Residency — https://www.youtube.com/watch?v=mdqvLXm48aE — (1:36:43 / junio 2025). Transcripción descargada.

2. **$76M in 3 Years: The Meta Ads System Working in 2026** — Foundr — https://www.youtube.com/watch?v=ynPCBYo1Csw — (febrero 2026). Transcripción descargada.

---

## Taylor Holiday / Common Thread Collective (CTC)

### Síntesis accionable

CTC opera con la metodología del "Prophit Engine" — un sistema que conecta finanzas, producción creativa y media buying como un solo sistema operativo. Sus aportes más accionables:

**1. La matemática de la producción creativa:**
- Solo el **3.5% de los ads generan el 66% del gasto total** en una cuenta promedio de escala. Implicación: el trabajo no es producir volumen infinito, es identificar ese 3.5% más rápido mediante ángulos conceptualmente distintos.
- "Creative demand planning turns ad production from gambling into math."

**2. Incubadora antes de ASC:**
Primero probar creativos en una campaña manual (CBO). Los ganadores validados se "incuban" — se transfieren a ASC donde reciben escala automática. Nunca lanzar creativos nuevos directamente a ASC; el algoritmo los comparará contra históricos y los nuevos perderán por inercia.

**3. Fórmula de ad sets máximos:**
```
Máximo ad sets = (Presupuesto semanal ÷ CPA objetivo) ÷ 50
```
Fundamento: cada ad set necesita 50 conversiones semanales para salir del aprendizaje. Con pocos presupuesto, demasiados ad sets = ninguno aprende correctamente.

**4. No competir creativos nuevos contra históricos en la misma campaña:**
Meta recomienda no enfrentar nuevos ads contra ads con historial en el mismo contenedor — los nuevos nunca tendrán chance de ganar distribución. Campaña separada para testing, luego mover ganadores.

**5. Cap de clientes existentes en ASC:**
Fijar en 25–30% del budget total de ASC. Previene que el algoritmo sobre-optimice en retargeting.

### Frameworks

- **ADA Funnel (Attention → Interest → Desire → Action):** mapa de métricas por etapa en Facebook/Instagram.
- **Prophit Engine:** sistema que conecta contribution margin → forecast → ajuste de campaña en tiempo real.
- **Consolidated account structure:** menos campañas, más señal por campaña, feed constante de creativos nuevos como gasolina.

### Quotes textuales clave

> "3.5% of ads drive 66% of spend." (Dato de Motion / CTC análisis de cuentas, 2026)

> "Creative determines performance. Great creative cuts costs 50%. Bad creative raises them 50%."

> "The commonly used Test → Scale approach just doesn't cut it anymore [with ASC]." 

> "Nothing kills an account faster than lack of [creative] diversity."

### Videos / recursos consultados

1. **Solving Meta Ad Creative, eCom Monopolies, and Agency Partnerships** — Common Thread Collective — https://www.youtube.com/watch?v=PEubtCG5qKc — Transcripción descargada. (Nota: este episodio derivó a una discusión de equity/business partnership; la metodología de ads proviene del blog de CTC.)

2. **CTC Blog — Facebook Ad Campaigns for High-Growth Ecommerce: Consolidated Account Structure** — https://commonthreadco.com/blogs/coachs-corner/facebook-ads-campaign

3. **Taylor Holiday LinkedIn — 2024 CTC Meta Ad Campaign Structure Walkthrough** — https://www.linkedin.com/posts/taylor-holiday-a169b322_2024-ctc-meta-ad-campaign-structure-walkthrough-activity-7211806248273395714-raMm

4. **Meta Roadshow Overview** — CTC — https://commonthreadco.com/blogs/coachs-corner/meta-roadshow-overview

---

## Ezra Firestone / Smart Marketer

### Síntesis accionable

Ezra opera 3 marcas propias de 8 cifras (Navage, oVertone, Safe Sleeve) mientras dirige Smart Marketer y su agencia. Su perspectiva es la del fundador-operador que también enseña. Aportes más accionables:

**1. El creativo es el 90% del juego:**
> "Creative is probably 90% of the ball game."

Ezra ha migrado a un modelo donde el 60–70% del presupuesto paid corre a través de cuentas de creators/influencers whitelisted (Spark Ads en TikTok, Partnership Ads en Meta).

**2. Content whitelisting como reducción de CPM:**
- Correr el 60–70% de los paid ads a través de cuentas de creadores autorizadas resulta en 30–40% de reducción de CPM vs. ads lanzados desde la cuenta de la marca directamente.

**3. Estructura de testing inicial — el "primer $1,000":**
- 3 ad sets con audiencias de interés distintas (1–10M de personas).
- 6–10 variaciones de creativos por ad set.
- $50–$150/día de presupuesto diario total.
- Retargeting solo cuando el pool supera 10,000 personas.

**4. Prioridad de testing: imagen antes que video:**
Igual que Nick Shackelford, Ezra comienza con imágenes estáticas para validar el ángulo/copy antes de invertir en video. "The image or video thumbnail is the most important asset — test that first before changing copy."

**5. Regla de escalamiento de presupuesto:**
- Si estás en $100/día → puedes subir a $200/día (100%).
- Si estás en $1,000/día → sube máximo a $1,500/día (50%).
- Validar que "cost per acquisition or cost per click holds" después de cada incremento.

**6. Denis Paskalev (Director de Advertising de Smart Marketer, $23M/año en spend):**
> "I think people are putting too much pressure on trying to figure out the exact winning campaign structure, where actually there are other things that are usually more important."

Implicación: la estructura de campaña importa menos que la calidad del creativo, la oferta, y la landing page.

### Frameworks

- **AIDA para Facebook/Instagram:** Attention (hook visual + copy) → Interest (historia del problema) → Desire (beneficios concretos) → Action (CTA explícito y COD-friendly).
- **3–5 buyer personas antes de escribir:** Ezra construye 3–5 personajes ficticios específicos (nombre, edad, contexto, problema exacto) antes de crear cualquier ad.
- **Funnel frío / tibio / caliente:** cada nivel requiere mensaje radicalmente distinto. Frío = educación + problema. Tibio = beneficios + diferenciación. Caliente = urgencia + incentivo.

### Quotes textuales clave

> "Ad creative is all about getting people to visualize how your product will improve their life so that they complete a profitable action."

> "Customers are your best brand champions." (Sobre el uso de testimonios verbatim.)

> "The era of 'find the right audience' is over — Meta, Google, and TikTok now find the audience for you, making creative the new key skill."

> "Run 60 or 70% of your paid ads through whitelisted [creator] accounts." (2026)

### Videos / recursos consultados

1. **Creating Facebook Ads That CONVERTS — Ezra Firestone & Learn With Shopify** — Smart Marketer — https://www.youtube.com/watch?v=4g1R9qEl6rc — Transcripción descargada.

2. **Meta Ads: How to Spend Your First $1,000 (2025 Update)** — Smart Marketer Blog — https://smartmarketer.com/first-1k-meta-ads-2025-update/

3. **Meta Ads Q&A — What's Actually Working in 2026** — Smart Marketer — https://smartmarketer.com/meta-ads-qa-whats-actually-working-in-2026/

4. **2026 Ecom Predictions With Ezra Firestone** — Ecomm Breakthrough — https://ecommbreakthrough.com/ezra-firestone-the-strategies-smart-brands-will-follow/

---

## Aplicación directa al Agente de Copy

### Lo que el Agente de Copy necesita saber sobre estructura para crear mejores ads

**1. El Copy del smoke test define qué producir después.**
El Agente debe generar primero 3 variaciones de copy para imagen estática (misma imagen, 3 ángulos distintos de headline/value prop). El cliente lanza esas imágenes, identifica cuál tiene mejor CTR, y solo entonces el Agente escribe el script del video. Esto ahorra semanas de producción en la dirección equivocada.

**2. Cada ad conceptualmente distinto = señal nueva para el algoritmo.**
Andromeda procesa narrativas, no micro-variantes. Cambiar un color, mover un botón, o reordenar bullets = 1 ad para el algoritmo. Cambiar persona, dolor, solución, o tono emocional = ad nuevo. El Agente debe generar ángulos estructuralmente distintos, no versiones del mismo.

**3. El Copy debe incluir señales de targeting explícitas.**
Ejemplos del tipo de señal que Andromeda usa para encontrar audiencia:
- "Latinas de 35–50 que sudan en clima caliente" (señal geoclimática + demo)
- "Papás que llevan a sus hijos al colegio todos los días" (señal contextual de rol)
- "Si ya probaste 3 cremas anti-edad y ninguna funcionó" (señal de solución-awareness)

**4. El Agente debe producir creativos para las 3 etapas del funnel.**
- Frío (unaware/problem aware): Storytime, POV, Big Idea.
- Tibio (solution/product aware): Comparación, Testimonio, Demo.
- Caliente (most aware): Urgencia, BOGO, COD friction-reducer.
Una biblioteca de 10 ads sin diversidad de etapa = el algoritmo solo escala a una parte del mercado.

**5. Cadencia de renovación de hooks = cadencia de renovación de copy.**
- Semana 1–3: el ad está en aprendizaje. No tocar el copy.
- Semana 4–6: si la frecuencia se acerca a 3.0, preparar 2 variaciones de hook nuevo.
- Semana 6–8: si el hold rate baja pero el hook rate se mantiene, el problema es el cuerpo del ad, no el hook.
- Mes 2: refresh completo de ángulo si el ad no puede escalarse.

**6. Para cuentas COD LATAM de bajo presupuesto (<$5,000/mes):**
- Smoke test: 3 imágenes estáticas con 3 ángulos distintos. Presupuesto: $50/día por ad set o $10–15/día si el budget es muy limitado.
- Validar ángulo ganador con métricas de click (no de compra) por escasez de datos.
- Siguiente paso: 1 video del ángulo ganador, 2 versiones (hombre/mujer o problema/solución).
- Estructura: 1 campaña, 1 ad set broad, 5–8 creativos máximo.
- NO retargeting hasta tener mínimo 10,000 visitantes únicos al mes.

---

## Comparativa rápida de los 3 referentes

| Pregunta | Nick Shackelford | Taylor Holiday / CTC | Ezra Firestone |
|---|---|---|---|
| Número de campañas | Pocas, organizadas por narrativa | 1 ASC principal + 1 testing | 1 campaña testing + escalar si funciona |
| Ads por ad set | No más de los necesarios; concentrar | 5–10, máximo CTC fórmula | 6–10 variaciones |
| Presupuesto testing | 30% del total | 20–30% en incubadora antes de ASC | $50–$150/día para el $1k inicial |
| Cadencia de nuevos ads | Continua, smoke test → video | 15–25 nuevos/mes en escala media | 2–4/semana en escala media |
| Cuándo matar | CAC + accordion 3–7 días | CTR <0.40% o CPA >2x objetivo | CPA >2x objetivo en días 4–7 |
| Regla de escala | 70% ganadores / 30% testing | Incubar → mover a ASC | Max +50% presupuesto por ajuste |
| TikTok | Affiliate/creator army = infinito | GMV Max + Spark Ads | 60–70% whitelisted creators |

---

*Última actualización: 2026-06-01*
