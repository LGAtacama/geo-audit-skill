---
name: geo-audit
description: Auditoría GEO (Generative Engine Optimization) / AEO (Answer Engine Optimization) completa de un sitio web. Mide qué tan visible es la marca para ChatGPT, Perplexity, Claude, Google AI Overviews y Bing Copilot. Usar cuando el usuario pide: "auditoría GEO", "audit GEO", "audita el sitio para IA", "qué tan visible es mi web en ChatGPT", "qué tan visible es mi web en Perplexity", "análisis de visibilidad en IA", "aparecer en ChatGPT", "aparecer en Perplexity", "ser citado por IA", "cómo me ve la IA", "optimización para IA generativa", "AEO audit", "GEO audit", "estoy en los resultados de Perplexity", "optimización para motores de respuesta", "visibility in AI search", "me aparece en la IA", "quiero salir en ChatGPT", "quiero salir en Perplexity".
---

# GEO Audit — Visibilidad para Motores de IA Generativa

## Propósito
Mide y mejora la probabilidad de que los motores de IA generativa (ChatGPT, Perplexity, Claude, Google AI Overviews, Bing Copilot) citen o recomienden la marca cuando un usuario hace una pregunta relevante. GEO complementa al SEO: hay alto solapamiento entre las fuentes que citan las IAs y el top orgánico, así que las señales clásicas de autoridad también cuentan.

---

## Inputs

**Requerido:**
- URL del sitio (ej: `https://vitabella.cl`)

**Opcionales — inferir si no se dan:**
- Nombre de la marca (ej: "Vitabella Copiapó")
- Ciudad / ubicación (ej: "Copiapó, Chile")
- 2-5 competidores (URLs o nombres)

Si los opcionales no se proporcionaron, **inferirlos del sitio y confirmar con el usuario antes de continuar.**

---

## FASE 0: Pre-vuelo (ejecutar ANTES de lanzar agentes)

### 0.1 Crear carpeta de salida
```bash
DOMAIN=$(echo "URL_AQUI" | sed 's|https\?://||;s|/.*||;s|www\.||')
DATE=$(date +%Y%m%d)
OUTPUT_DIR="$HOME/Desktop/geo-audit-${DOMAIN}-${DATE}"
mkdir -p "${OUTPUT_DIR}/raw"
```

### 0.2 Fetch de descubrimiento
Usa **WebFetch** para obtener la homepage. Extrae:
- **Marca**: del title, H1, og:site_name, logo alt, o schema Organization.name
- **Ciudad**: del footer, address, schema LocalBusiness.address, o contexto del contenido
- **Categoría**: de H1, og:description, schema type, o servicios principales
- **Servicio/tratamiento principal**: el más mencionado en navegación o hero section
- **Competidores**: si no se dieron, buscar con WebSearch `"[categoría] [ciudad]"` y tomar los 3 primeros dominios que no sean la marca

### 0.3 Confirmación
Presenta al usuario antes de continuar:
```
🔍 Detecté los siguientes datos para la auditoría:
   • Marca: [detectado]
   • Ciudad: [detectado]
   • Categoría: [detectado]
   • Servicio principal: [detectado]
   • Competidores: [lista]

¿Confirmas o corriges alguno antes de empezar?
```
**Espera confirmación explícita antes de lanzar los agentes.**

---

## FASE 1: Análisis paralelo

**Lanza los 5 agentes SIMULTÁNEAMENTE usando la herramienta Agent. NO esperes que uno termine para lanzar el siguiente.**

Cada agente recibe en su prompt: URL, DOMAIN, BRAND, CIUDAD, CATEGORÍA, SERVICIO_PRINCIPAL, COMPETIDORES, OUTPUT_DIR.

---

### AGENTE A1 — Técnico / Acceso de Crawlers

Lanza un agente con este prompt (sustituyendo los valores reales):

```
Eres el agente técnico de una auditoría GEO (Generative Engine Optimization). Tu trabajo:
determinar si los crawlers de IA pueden acceder y leer el sitio correctamente.

CONTEXTO:
- URL: [URL]
- Dominio: [DOMAIN]
- Marca: [BRAND]
- Output: [OUTPUT_DIR]/raw/a1_tecnico.json

REALIZA TODAS ESTAS VERIFICACIONES:

**1. ROBOTS.TXT**
Fetch https://[DOMAIN]/robots.txt con WebFetch.
Determina el estado (allowed/blocked/not_mentioned) de estos bots:
GPTBot, ClaudeBot, PerplexityBot, anthropic-ai, Applebot-Extended,
Google-Extended, cohere-ai, FacebookBot, meta-externalagent, Bytespider, DuckAssistBot.
CRÍTICO: "Disallow: /" para cualquiera de estos bots = puntuación 0 en ese bot.
Si no existe robots.txt = permiso implícito (positivo).

**2. LLMS.TXT**
Fetch https://[DOMAIN]/llms.txt con WebFetch.
Si existe: ¿está bien estructurado? ¿incluye descripción del negocio, páginas clave, contexto?
Si no existe: anotar como oportunidad prioritaria de alto impacto.

**3. SITEMAP**
Intenta https://[DOMAIN]/sitemap.xml y https://[DOMAIN]/sitemap_index.xml con WebFetch.
¿Existe? ¿tiene fechas <lastmod> recientes? ¿cuántas URLs?

**4. SCHEMA.ORG / JSON-LD**
Del HTML de la homepage, extrae todos los bloques <script type="application/ld+json">.
Evalúa presencia de: Organization, LocalBusiness, WebSite, FAQ, Article, BreadcrumbList, Service, Person.
Para Organization/LocalBusiness: verifica campos name, url, telephone, address (streetAddress,
addressLocality), openingHours, logo, description, geo.
Para FAQ: verifica mainEntity con @type Question y acceptedAnswer.
Anota campos faltantes y errores de estructura.

**5. METADATOS**
Del HTML: title tag (¿existe? longitud 50-60 ideal), meta description (¿existe? 150-160 ideal),
Open Graph (og:title, og:description, og:image, og:type), canonical tag.

**6. RENDERIZADO**
¿El contenido principal está en el HTML estático o el body es casi vacío sin JS?
¿Hay muchos scripts bloqueantes que retrasen el contenido?

Escribe el resultado en [OUTPUT_DIR]/raw/a1_tecnico.json con esta estructura exacta:
{
  "pillar": "tecnico",
  "robots": {
    "exists": true,
    "ai_bots": {
      "GPTBot": "allowed|blocked|not_mentioned",
      "ClaudeBot": "allowed|blocked|not_mentioned",
      "PerplexityBot": "allowed|blocked|not_mentioned",
      "anthropic-ai": "allowed|blocked|not_mentioned",
      "Google-Extended": "allowed|blocked|not_mentioned"
    },
    "score": 0,
    "issues": []
  },
  "llms_txt": {
    "exists": false,
    "well_formed": false,
    "content_preview": "",
    "score": 0
  },
  "sitemap": {
    "exists": false,
    "url": "",
    "url_count": 0,
    "last_modified": "",
    "score": 0
  },
  "schema": {
    "types_found": [],
    "types_missing_recommended": ["Organization","LocalBusiness","FAQ"],
    "errors": [],
    "fields_ok": [],
    "fields_missing": [],
    "score": 0
  },
  "metadata": {
    "title": { "exists": false, "length": 0, "ok": false, "value": "" },
    "description": { "exists": false, "length": 0, "ok": false, "value": "" },
    "og_complete": false,
    "canonical_ok": false,
    "score": 0
  },
  "rendering": {
    "js_heavy": false,
    "content_in_html": true,
    "score": 0
  },
  "overall_score": 0,
  "quick_wins": [],
  "critical_issues": []
}
```

---

### AGENTE A2 — Contenido y Citabilidad

Lanza un agente con este prompt:

```
Eres el agente de contenido de una auditoría GEO (Generative Engine Optimization).
Tu trabajo: evaluar si el contenido del sitio es "citable" por LLMs.

MARCO TEÓRICO (aplícalo en el análisis):
Investigación GEO (Princeton/Georgia Tech 2023) — técnicas con mayor impacto en citation rate:
  1. Estadísticas verificables con fuente: +50% de citation rate
  2. Citar fuentes externas: +47%
  3. Quotations/citas: +29%
  4. Texto fácil de entender: +21%
  5. Fluency (prosa bien escrita): +14%

CONTEXTO:
- URL: [URL]
- Marca: [BRAND]
- Ciudad: [CIUDAD]
- Output: [OUTPUT_DIR]/raw/a2_contenido.json

PÁGINAS A ANALIZAR (fetch con WebFetch, hasta 5):
Homepage, servicios/tratamientos, about/nosotros, blog (si existe), FAQ o contacto (si existe).

EVALUACIONES:

**1. ANSWER-FIRST FORMAT**
¿Las respuestas/info clave están en los primeros 150 palabras o hay relleno antes del punto?
Evalúa cada página por separado.

**2. ESTADÍSTICAS Y DATOS VERIFICABLES**
Cuenta estadísticas con fuente explícita vs. afirmaciones genéricas sin respaldo.
El ideal: estadísticas_con_fuente >> afirmaciones_genéricas.
Ejemplo bueno: "Según la Sociedad Chilena de Dermatología, el 30% de pacientes..."
Ejemplo malo: "Los mejores resultados del mercado."

**3. CITAS Y FUENTES EXTERNAS**
¿Hay citas de estudios, organismos, sociedades médicas?
¿Hay enlaces externos a fuentes de autoridad reconocible?

**4. ESTRUCTURA PARA EXTRACCIÓN**
¿Hay sección de FAQs visible (aunque no esté marcada como tal)?
¿La jerarquía H1-H3 describe el contenido con claridad?
¿Hay bloques de texto cortos (100-300 palabras) fáciles de extraer como snippet?
¿Hay listas, tablas, datos comparativos?

**5. FRESCURA**
¿Hay fechas visibles en artículos o páginas?
¿El contenido parece actualizado (tecnología actual, precios, disponibilidad)?

**6. CLARIDAD DE ENTIDAD**
En las primeras 150 palabras del sitio: ¿queda claro qué hace la empresa, para quién y dónde?
¿El nombre de la marca es consistente?

**7. E-E-A-T BÁSICO**
¿Hay perfiles de equipo con nombre y credenciales verificables?
¿Se mencionan certificaciones, equipos específicos, años de experiencia?
¿Hay testimonios o reseñas visibles?

Escribe en [OUTPUT_DIR]/raw/a2_contenido.json:
{
  "pillar": "contenido",
  "pages_analyzed": [],
  "answer_first": {
    "pages_ok": 0, "pages_fail": 0,
    "examples_good": [], "examples_bad": [],
    "score": 0
  },
  "statistics": {
    "with_source": 0, "generic_claims": 0,
    "examples": [], "score": 0
  },
  "citations": {
    "external_links_authoritative": 0, "studies_cited": 0,
    "score": 0
  },
  "structure": {
    "faq_present": false, "heading_hierarchy_ok": false,
    "short_extractable_blocks": false, "lists_tables": false,
    "score": 0
  },
  "freshness": {
    "dates_visible": false, "estimated_age": "fresh|stale|unknown",
    "score": 0
  },
  "entity_clarity": {
    "clear_in_150_words": false, "brand_name_consistent": false,
    "score": 0
  },
  "eeat": {
    "team_profiles": false, "credentials_mentioned": false,
    "testimonials_visible": false, "certifications": [],
    "score": 0
  },
  "overall_score": 0,
  "quick_wins": [],
  "top_opportunities": []
}
```

---

### AGENTE A3 — Autoridad y Entidad

Lanza un agente con este prompt:

```
Eres el agente de autoridad de una auditoría GEO.
Tu trabajo: evaluar la huella digital externa de la marca.
Los LLMs priorizan marcas con corroboración en múltiples fuentes externas independientes.

CONTEXTO:
- URL: [URL]
- Marca: [BRAND]
- Ciudad: [CIUDAD]
- Categoría: [CATEGORÍA]
- Output: [OUTPUT_DIR]/raw/a3_autoridad.json

USA WEBSEARCH para todas las búsquedas.

**1. MENCIONES EN MEDIOS**
Busca: "[BRAND] [CIUDAD]" en Google.
Busca: "[BRAND]" site:emol.com OR site:biobiochile.cl OR site:latercera.com OR site:24horas.cl OR site:cooperativa.cl
¿Aparece en medios? ¿Con qué frecuencia? ¿Qué tipo de cobertura?

**2. DIRECTORIOS**
Busca: "[BRAND] [CIUDAD]" en Páginas Amarillas, Yelp, Foursquare, directorios del sector.
¿Está listada? ¿Con información completa?

**3. GOOGLE BUSINESS PROFILE**
Busca: "[BRAND] [CIUDAD]" directamente en web search.
¿Aparece knowledge panel? ¿Reseñas? ¿Cuántas? ¿Rating?
¿Parece completo (horarios, fotos, descripción, Q&A)?

**4. CONSISTENCIA NAP** (Nombre, Dirección, Teléfono)
Compara en: sitio web, Google Business, directorios encontrados.
Inconsistencias (nombre distinto, dirección diferente, teléfonos distintos) = señal negativa para LLMs.

**5. REDES SOCIALES**
Busca "[BRAND] [CIUDAD]" en Instagram y Facebook.
¿Perfiles activos? ¿Publicaciones recientes (últimos 3 meses)?
¿Los perfiles enlazan al sitio web?

**6. WIKIPEDIA / WIKIDATA**
Busca "[BRAND]" site:es.wikipedia.org y en wikidata.org.

**7. MENCIONES ORGÁNICAS**
Busca "[BRAND]" -site:[DOMAIN] para encontrar menciones externas.
¿Hay menciones en blogs, foros, comunidades locales?

**8. ESTIMACIÓN DE CONOCIMIENTO EN LLMs**
Basándote en la evidencia, clasifica:
- "muy conocida": amplia presencia en medios, Wikipedia, decenas de menciones → LLMs la conocen por entrenamiento
- "parcialmente conocida": GBP activo, algunas menciones → LLMs pueden conocerla
- "poco conocida": solo GBP o sitio propio → LLMs dependen de RAG en tiempo real
- "desconocida": sin presencia externa notable → LLMs no la citarán

Escribe en [OUTPUT_DIR]/raw/a3_autoridad.json:
{
  "pillar": "autoridad",
  "media_mentions": {
    "found": false, "count_estimate": 0,
    "examples": [], "outlets": [], "score": 0
  },
  "directories": {
    "found": [], "sector_relevant_missing": [], "score": 0
  },
  "gbp": {
    "present": false, "reviews_count": 0, "rating": 0.0,
    "complete": false, "has_photos": false, "score": 0
  },
  "nap_consistency": {
    "consistent": false, "sources_checked": [],
    "discrepancies": [], "score": 0
  },
  "social_presence": {
    "platforms": [], "active_recent": false,
    "links_to_website": false, "score": 0
  },
  "wikipedia": { "exists": false, "score": 0 },
  "organic_mentions": {
    "count_estimate": 0, "sources": [], "score": 0
  },
  "llm_knowledge_estimate": "poco conocida",
  "overall_score": 0,
  "quick_wins": [],
  "strategic_recommendations": []
}
```

---

### AGENTE A4 — Visibilidad en IA

Lanza un agente con este prompt:

```
Eres el agente de visibilidad IA de una auditoría GEO.
Tu trabajo: medir la línea base de citación — ¿aparece la marca cuando alguien pregunta
a un buscador o motor IA sobre su categoría?

METODOLOGÍA CLAVE: Los LLMs con RAG (Perplexity, Bing AI, Google AI Overviews) tienden
a citar las mismas fuentes que aparecen en el top orgánico de búsqueda. Analizar quién
domina los top 5 resultados para estas consultas es un excelente proxy de citación IA.

CONTEXTO:
- URL: [URL]
- Marca: [BRAND]
- Ciudad: [CIUDAD]
- Categoría: [CATEGORÍA]
- Servicio principal: [SERVICIO_PRINCIPAL]
- Output: [OUTPUT_DIR]/raw/a4_visibilidad.json

GENERA Y EJECUTA ESTAS CONSULTAS CON WEBSEARCH:

GRUPO A — Informacionales (3 consultas):
  A1: "qué es [SERVICIO_PRINCIPAL] en [CIUDAD]"
  A2: "cómo funciona [SERVICIO_PRINCIPAL] resultados"
  A3: "[SERVICIO_PRINCIPAL] beneficios [CIUDAD]"

GRUPO B — Comerciales (4 consultas):
  B1: "mejores clínicas de [CATEGORÍA] en [CIUDAD]"
  B2: "[CATEGORÍA] [CIUDAD] precios"
  B3: "[CATEGORÍA] [CIUDAD] recomendada"
  B4: "donde hacerme [SERVICIO_PRINCIPAL] [CIUDAD]"

GRUPO C — Recomendación directa (3 consultas):
  C1: "recomiéndame [CATEGORÍA] en [CIUDAD]"
  C2: "mejor opción para [SERVICIO_PRINCIPAL] en [CIUDAD]"
  C3: "[BRAND] opiniones reseñas"

PARA CADA CONSULTA documenta:
- Top 5 resultados (URL + título + snippet breve)
- ¿Aparece [URL] o [BRAND] en top 5? ¿En qué posición?
- ¿Qué dominios dominan? (competidores, directorios, medios)
- Calidad del snippet si la marca aparece

TAMBIÉN:
- Busca "[BRAND]" (búsqueda directa de marca) y "[BRAND] [CIUDAD]"
- Anota qué tipo de resultado aparece (sitio web, GBP, menciones en otros sitios)

Escribe en [OUTPUT_DIR]/raw/a4_visibilidad.json:
{
  "pillar": "visibilidad_ia",
  "queries": [
    {
      "query": "",
      "group": "A|B|C",
      "brand_appears": false,
      "brand_position": null,
      "brand_snippet": "",
      "top5": [
        { "position": 1, "url": "", "title": "", "snippet": "", "is_competitor": false, "is_directory": false }
      ]
    }
  ],
  "summary": {
    "queries_total": 10,
    "queries_brand_appears": 0,
    "appearances_top3": 0,
    "appearances_top5": 0,
    "citation_share_pct": 0.0,
    "dominant_non_brand_domains": [],
    "best_performing_query": "",
    "worst_gap_query": ""
  },
  "entity_search": {
    "brand_direct": "",
    "brand_location": ""
  },
  "overall_score": 0,
  "insights": []
}
```

---

### AGENTE A5 — Análisis Competitivo

Lanza un agente con este prompt (incluyendo la lista de queries que usó A4):

```
Eres el agente competitivo de una auditoría GEO.
Tu trabajo: comparar la visibilidad de la marca objetivo vs. sus competidores
en las mismas consultas que usó el agente de visibilidad.

CONTEXTO:
- Marca objetivo: [BRAND]
- URL objetivo: [URL]
- Ciudad: [CIUDAD]
- Categoría: [CATEGORÍA]
- Competidores: [LISTA_COMPETIDORES]
- Queries a usar: [MISMAS_10_QUERIES_DE_A4]
- Output: [OUTPUT_DIR]/raw/a5_competitivo.json

**1. CITATION SHARE**
Para cada competidor, corre las mismas 10 queries con WebSearch.
Citation share = (apariciones en top 5) / 10 queries × 100%.

**2. ANÁLISIS DE CONTENIDO COMPETIDOR**
Para los competidores con mayor citation share que la marca objetivo:
- Fetch su homepage con WebFetch
- ¿Qué tienen que podría dar ventaja? (blog activo, FAQs, guías, precios visibles, comparativas)
- ¿Tienen schema más completo?
- ¿Más reseñas en GBP?
- ¿Contenido más actualizado o extenso?

**3. GAP ANALYSIS ESPECÍFICO**
Identifica las 3-5 razones principales por las que compiten mejor.
Sé concreto: "Competidor X tiene 120 reseñas vs. 15 de la marca" o
"Competidor Y publica blog semanal con 40 artículos de FAQ".

**4. RANKING FINAL**
Ordena todas las marcas (incluida la objetivo) por citation share.

Escribe en [OUTPUT_DIR]/raw/a5_competitivo.json:
{
  "pillar": "competitivo",
  "brand_citation_share": 0.0,
  "competitors": [
    {
      "name": "",
      "url": "",
      "citation_share": 0.0,
      "appearances_by_group": { "A": 0, "B": 0, "C": 0 },
      "content_advantages": [],
      "schema_advantage": false,
      "review_count_estimate": 0,
      "content_freshness": "fresh|stale|unknown",
      "blog_present": false,
      "faq_present": false
    }
  ],
  "ranking": [
    { "rank": 1, "brand": "", "url": "", "citation_share": 0.0 }
  ],
  "main_gaps": [],
  "quick_wins_from_competitor_analysis": [],
  "overall_score": 0
}
```

---

## FASE 2: Consolidación

**Después de que los 5 agentes terminen, lee los JSON de `{OUTPUT_DIR}/raw/` y ejecuta el agente consolidador.**

### Scoring Formula

```
global_score = (A1.overall_score × 0.20)
             + (A2.overall_score × 0.25)
             + (A3.overall_score × 0.20)
             + (A4.overall_score × 0.25)
             + (A5.overall_score × 0.10)
```

Nivel del score:
- 80-100: **Excelente** — bien posicionado para citación IA
- 65-79: **Bueno** — brechas menores, plan de mejora recomendado
- 50-64: **Moderado** — múltiples gaps, trabajo prioritario
- 35-49: **Bajo** — poco visible para motores generativos
- 0-34: **Crítico** — invisible para IA

Semáforo por pilar: 🟢 ≥75 · 🟡 50-74 · 🔴 <50

### Matriz Impacto × Esfuerzo

Clasifica cada hallazgo en:
- **Quick win**: impacto alto + esfuerzo bajo (ej: crear llms.txt, completar schema JSON-LD, añadir FAQs)
- **Estratégico**: impacto alto + esfuerzo alto (ej: construir blog, conseguir menciones en medios)
- **Opcional**: impacto bajo + esfuerzo bajo (ej: ajustar meta description)
- **No prioritario**: impacto bajo + esfuerzo alto

### Generar Informe Markdown

Guarda en `{OUTPUT_DIR}/informe.md`:

```markdown
# Auditoría GEO — [BRAND]
**URL:** [URL] · **Fecha:** [FECHA] · **Ciudad:** [CIUDAD] · **Categoría:** [CATEGORÍA]

---

## ¿Qué es GEO y por qué importa?

**GEO** (Generative Engine Optimization, u *optimización para motores de IA generativa*) es el conjunto de técnicas que hacen que un negocio **aparezca recomendado cuando una persona le pregunta a una inteligencia artificial** — como ChatGPT, Gemini, Perplexity, Copilot o los resúmenes con IA de Google.

Cada vez más personas, en lugar de buscar en Google y revisar 10 enlaces, simplemente le preguntan a una IA: *"[ejemplo de consulta real del rubro, ej: ¿dónde me hago una ecografía en CIUDAD?]"*. La IA responde con un puñado de nombres concretos. **Si tu negocio no está en esa respuesta, simplemente no existe para ese cliente.** El GEO mide y mejora la probabilidad de que tu marca sea uno de esos nombres recomendados.

**🎯 ¿Para qué sirve?** Para que, cuando un cliente potencial le pregunte a una IA por un servicio que tú ofreces, la IA te mencione y recomiende — captando clientes antes que la competencia.

**💡 ¿En qué se diferencia del SEO?** El SEO busca aparecer en la lista de resultados de Google. El GEO busca ser *la respuesta* que la IA entrega directamente. Se complementan: muchas señales sirven para ambos.

**Beneficios concretos para el negocio:**
- **Más clientes nuevos** que descubren el negocio justo en el momento en que están decidiendo dónde comprar o atenderse.
- **Una ventaja temprana:** muy pocos negocios locales trabajan su GEO hoy. Quien se adelante, gana la recomendación de la IA por defecto.
- **Visibilidad que no se "arrienda":** a diferencia de la publicidad pagada, las mejoras de GEO (reseñas, contenido, datos estructurados) son un activo propio que sigue trabajando sin pagar por cada clic.
- **Mejor reputación digital:** casi todo lo que mejora el GEO (reseñas, información clara, prueba social) también genera más confianza en cualquier persona que te encuentre.

> **Este informe** mide hoy qué tan visible es [BRAND] para estos motores de IA, lo compara con la competencia local, y entrega un plan concreto y priorizado para mejorar — desde acciones simples de esta semana hasta proyectos a 90 días.

---

## Score GEO Global: [SCORE]/100 — [NIVEL]

| Pilar | Peso | Score | Estado |
|-------|------|-------|--------|
| Acceso técnico (A1) | 20% | X/100 | 🟢/🟡/🔴 |
| Contenido y citabilidad (A2) | 25% | X/100 | ... |
| Autoridad y entidad (A3) | 20% | X/100 | ... |
| Visibilidad en IA (A4) | 25% | X/100 | ... |
| Posición competitiva (A5) | 10% | X/100 | ... |

---

## Resumen ejecutivo
[2-3 párrafos: qué funciona bien, qué está fallando, la oportunidad más grande]

---

## Quick Wins — hacer esta semana

1. **[Acción concreta]** — [Por qué importa] — Impacto: Alto
2. ...

## Oportunidades estratégicas — 30-90 días

1. **[Acción concreta]** — [Descripción y por qué]
...

---

## Visibilidad en consultas IA

**Citation share de la marca:** X/10 consultas ([X]%)

| Consulta | Grupo | Brand? | Posición | Dominan |
|----------|-------|--------|----------|---------|
| ... | A | Sí | 3 | dominio.cl, otro.com |

---

## Análisis competitivo

| Marca | Citation share | Ventaja principal |
|-------|----------------|-------------------|
| [BRAND] | X% | — |
| Competidor 1 | X% | Blog activo + más reseñas |

**Brechas principales:**
1. ...

---

## Análisis técnico detallado

### Crawlers IA
[Estado de robots.txt — tabla con cada bot]

### llms.txt
[Estado y recomendación]

### Datos estructurados (JSON-LD)
[Tipos encontrados, campos faltantes, errores]

---

## Plan de acción — próximas 12 semanas

| Semana | Acción | Responsable | Impacto esperado |
|--------|--------|-------------|------------------|
| 1 | Crear llms.txt | Webmaster | Alto — permite instrucciones directas a LLMs |
| 2 | Completar schema LocalBusiness | Dev | Alto — mejora extracción de datos de entidad |
| ... | | | |
```

### Generar Informe HTML

Lee el template en `~/.claude/skills/geo-audit/templates/report.html`.
Sustituye todos los placeholders `{{VARIABLE}}` con los valores reales del análisis.
Guarda en `{OUTPUT_DIR}/informe.html`.

Placeholders obligatorios:
- `{{BRAND}}`, `{{URL}}`, `{{DATE}}`, `{{CIUDAD}}`, `{{CATEGORÍA}}`
- `{{GLOBAL_SCORE}}`, `{{GLOBAL_LEVEL}}`, `{{GLOBAL_CLASS}}` (excellent/good/moderate/low/critical)
- `{{A1_SCORE}}`, `{{A2_SCORE}}`, `{{A3_SCORE}}`, `{{A4_SCORE}}`, `{{A5_SCORE}}`
- `{{A1_CLASS}}`, `{{A2_CLASS}}`, `{{A3_CLASS}}`, `{{A4_CLASS}}`, `{{A5_CLASS}}` (green/yellow/red)
- `{{A1_ISSUES}}`, `{{A2_ISSUES}}`, `{{A3_ISSUES}}`, `{{A4_ISSUES}}`, `{{A5_ISSUES}}` (texto resumen)
- `{{QUERIES_ROWS}}` — filas `<tr>` de la tabla de consultas
- `{{COMPETITOR_ROWS}}` — filas `<tr>` de la tabla competitiva
- `{{QUICK_WINS_ITEMS}}` — ítems `<li>` de quick wins
- `{{STRATEGIC_ITEMS}}` — ítems `<li>` de acciones estratégicas
- `{{CITATION_SHARE}}`, `{{QUERIES_TOTAL}}`, `{{QUERIES_HIT}}`
- `{{ROBOTS_STATUS}}`, `{{LLMS_STATUS}}`, `{{SCHEMA_STATUS}}`, `{{GBP_STATUS}}`
- `{{EXECUTIVE_SUMMARY}}` — 2-3 párrafos en HTML
- `{{INTRO_QUERY_EXAMPLE}}` — ejemplo de consulta real del rubro que un cliente le haría a una IA, adaptado a la categoría y ciudad (ej: "¿dónde me hago una ecografía en Copiapó?" o "recomiéndame un buen [SERVICIO_PRINCIPAL] en [CIUDAD]"). Usado en la sección introductoria "¿Qué es GEO?".

Para `{{Ax_CLASS}}`: usa "green" si score ≥75, "yellow" si 50-74, "red" si <50.
Para `{{GLOBAL_CLASS}}`: "excellent" ≥80, "good" 65-79, "moderate" 50-64, "low" 35-49, "critical" <35.

---

## Entrega final

Al terminar, informa al usuario:

```
✅ Auditoría GEO completada para [BRAND]

📊 Score GEO Global: [SCORE]/100 — [NIVEL]
📁 Archivos en: ~/Desktop/geo-audit-[domain]-[fecha]/
   • informe.html — Abre en navegador para la vista visual
   • informe.md   — Informe técnico completo
   • raw/          — Datos por agente (JSON)

🏆 Top 3 Quick Wins:
   1. [Win 1]
   2. [Win 2]
   3. [Win 3]
```

Ofrece explicar cualquier hallazgo en detalle.
