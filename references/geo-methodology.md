# Metodología GEO — Generative Engine Optimization

## Qué es GEO

GEO es el conjunto de prácticas orientadas a aumentar la probabilidad de que los motores de IA generativa (ChatGPT, Perplexity, Claude, Google AI Overviews, Bing Copilot) citen, mencionen o recomienden un sitio web o marca cuando un usuario hace una consulta relevante.

**Diferencia con SEO clásico:**
- SEO: optimizar para que un algoritmo de ranking te coloque arriba en una lista de enlaces.
- GEO: optimizar para que un LLM te cite como fuente autorizada o te recomiende como opción.

**Convergencia real:** Los LLMs con capacidad de búsqueda en tiempo real (RAG — Retrieval-Augmented Generation) tienden a citar las mismas fuentes que aparecen en el top orgánico de búsqueda. Esto significa que el buen SEO sigue siendo la base de GEO.

---

## Los 6 Pilares GEO

### Pilar 1: Acceso Técnico (peso: 20%)

Los crawlers de IA deben poder leer el sitio sin fricciones. Un sitio bloqueado para bots IA es invisible para ellos.

**Factores clave:**
- **robots.txt**: ¿permite GPTBot, ClaudeBot, PerplexityBot, Google-Extended, anthropic-ai?
- **llms.txt**: archivo emergente que da instrucciones directas a los LLMs sobre el sitio
- **Renderizado**: el contenido debe estar disponible en HTML estático, no solo vía JavaScript
- **Sitemap**: ayuda a los crawlers a descubrir todas las páginas
- **Velocidad**: páginas lentas reducen el crawl budget y la completitud del índice

**Impacto medido:**
Un sitio que bloquea GPTBot o Google-Extended está diciéndole a esos sistemas que NO lo citen. Error crítico y fácilmente corregible.

---

### Pilar 2: Relevancia Semántica y Estructura (incluido en A2, peso parcial del 25%)

El contenido debe ser semánticamente claro: un LLM que lee el sitio debe poder entender de inmediato qué hace la empresa, para quién y dónde.

**Factores clave:**
- Propuesta de valor clara en los primeros 150 palabras
- Jerarquía de títulos H1-H3 descriptiva y lógica
- Bloques de contenido cortos (100-300 palabras) extraíbles como snippets
- FAQs estructuradas (ideal con schema FAQ)
- Cobertura temática del nicho (responde las preguntas que hacen los usuarios)

---

### Pilar 3: Evidencia Citable y Verificable (peso: parte del 25%)

**La investigación más importante de GEO** (Aggarwal et al., Princeton/Georgia Tech, 2023):
Los dos factores con mayor impacto en la tasa de citación son:

| Técnica | Aumento en citation rate |
|---------|--------------------------|
| Añadir estadísticas con fuente | +50% |
| Citar fuentes externas | +47% |
| Incluir quotations | +29% |
| Texto fácil de entender | +21% |
| Fluency (buena prosa) | +14% |

**Implicación práctica:**
- Un artículo que dice "el 78% de los pacientes reporta mejora tras 3 sesiones (según el estudio X)" tiene 50% más probabilidad de ser citado que uno que dice "excelentes resultados".
- Las afirmaciones sin respaldo no son citables.

---

### Pilar 4: Calidad de Atribución (Schema.org / Datos Estructurados)

Los datos estructurados JSON-LD permiten a los LLMs extraer información de la marca de forma precisa y estructurada, sin necesidad de "interpretar" texto libre.

**Tipos de schema más importantes para GEO local:**
- `Organization` / `LocalBusiness`: nombre, URL, teléfono, dirección, horarios, logo
- `FAQPage` con `Question` y `Answer`: cada FAQ es un snippet extraíble
- `Service` / `MedicalProcedure`: describe cada servicio con nombre, descripción, área de servicio
- `Article`: para contenido de blog con datePublished, author, publisher
- `BreadcrumbList`: ayuda a entender la estructura del sitio
- `Person`: para perfiles de equipo con credenciales

**Calidad vs. cantidad:** Es mejor tener un `LocalBusiness` completo que 5 tipos con campos vacíos.

---

### Pilar 5: Corroboración Externa (Autoridad de Entidad)

Los LLMs confían más en marcas que aparecen en múltiples fuentes externas independientes. Esto crea lo que se llama "entity strength" — la solidez de la entidad en el grafo de conocimiento.

**Factores que construyen entity strength:**
- Menciones en medios de comunicación (periodismo, notas de prensa)
- Directorios sectoriales con ficha completa
- Google Business Profile con reseñas y fotos
- Wikipedia / Wikidata (para marcas con suficiente notoriedad)
- Consistencia NAP (Nombre, Dirección, Teléfono) en todas las fuentes
- Perfiles sociales activos que enlacen al sitio
- Backlinks de sitios con autoridad temática

**Regla práctica:** Si un LLM no encuentra menciones de la marca en su conjunto de entrenamiento, depende 100% de búsqueda en tiempo real. Eso lo hace vulnerable a no aparecer en consultas sin RAG.

---

### Pilar 6: Medición de Visibilidad (Citation Monitoring)

GEO sin medición es como SEO sin Google Search Console. Hay que establecer una línea base y monitorear.

**Métodos de medición:**
1. **Proxy orgánico**: posición en top 5 de búsqueda para consultas objetivo (correlación alta con citación IA)
2. **AI Overview tracking**: herramientas como SE Ranking, Semrush, BrightEdge monitorean aparición en AI Overviews de Google
3. **Perplexity manual**: consultar directamente en Perplexity.ai las queries objetivo y verificar si aparece la marca
4. **Profound.io / Goodie AI**: plataformas especializadas en GEO tracking

**Citation share**: porcentaje de consultas objetivo en las que la marca aparece en top 5 de resultados. Es la métrica principal de GEO.

---

## GEO para Negocios Locales

Para clínicas, restaurantes, tiendas y otros negocios locales, el GEO tiene características específicas:

**Alta relevancia de:**
- Google Business Profile (base de la citación en consultas locales)
- Schema `LocalBusiness` con `address`, `geo`, `areaServed`
- Reseñas (Google, Yelp) — los LLMs las citan como evidencia social
- Consistencia NAP en todos los directorios

**Queries más importantes:**
- "mejor [servicio] en [ciudad]"
- "dónde hacerme [tratamiento] en [ciudad]"
- "recomiéndame [categoría] en [ciudad]"

**Competencia local vs. global:**
En consultas locales, los LLMs típicamente citan:
1. Google Business Profile (el propio)
2. Directorios locales (Páginas Amarillas, Yelp, etc.)
3. Artículos de medios locales que mencionan la marca
4. El sitio web oficial si tiene buen SEO/contenido

---

## Lectura recomendada

- Aggarwal et al. (2023): "GEO: Generative Engine Optimization" — estudio fundacional sobre las técnicas con mayor impacto en citation rate.
- Kalicube Pro: metodología de "entity SEO" y gestión de knowledge panels
- SE Ranking: "AI Overview ranking factors" (2024) — análisis de correlación entre señales SEO y aparición en AI Overviews
- Search Engine Journal: "GEO vs SEO: What's the difference?" (2024)
