# Crawlers de IA — User Agents de Referencia

Lista completa de crawlers de motores de IA generativa para verificar en robots.txt.
Actualizada: junio 2025.

## Crawlers activos (verificar en robots.txt)

| Bot | Empresa | Uso principal | User-Agent |
|-----|---------|---------------|------------|
| GPTBot | OpenAI | Entrenamiento + búsqueda ChatGPT | `GPTBot` |
| ChatGPT-User | OpenAI | Plugins y browsing de ChatGPT | `ChatGPT-User` |
| OAI-SearchBot | OpenAI | SearchGPT / ChatGPT Search | `OAI-SearchBot` |
| ClaudeBot | Anthropic | Entrenamiento Claude | `ClaudeBot` |
| anthropic-ai | Anthropic | Crawl general de Anthropic | `anthropic-ai` |
| Claude-Web | Anthropic | Web browsing de Claude | `Claude-Web` |
| PerplexityBot | Perplexity | Búsqueda en tiempo real | `PerplexityBot` |
| Google-Extended | Google | Gemini + AI Overviews | `Google-Extended` |
| Googlebot | Google | Búsqueda + AI Overviews | `Googlebot` |
| Bingbot | Microsoft | Bing + Copilot | `Bingbot` |
| DuckAssistBot | DuckDuckGo | DuckAssist AI | `DuckAssistBot` |
| Applebot-Extended | Apple | Siri y servicios IA de Apple | `Applebot-Extended` |
| Applebot | Apple | Spotlight, Siri web results | `Applebot` |
| cohere-ai | Cohere | Entrenamiento Command | `cohere-ai` |
| meta-externalagent | Meta | Meta AI | `meta-externalagent` |
| FacebookBot | Meta | Facebook AI / Llama | `FacebookBot` |
| Bytespider | ByteDance | TikTok AI / Kimi | `Bytespider` |
| Amazonbot | Amazon | Alexa AI / AWS AI | `Amazonbot` |
| YouBot | You.com | You.com AI search | `YouBot` |

## Cómo interpretar robots.txt

### Caso 1: Bloqueo explícito (CRÍTICO — corregir de inmediato)
```
User-agent: GPTBot
Disallow: /
```
Resultado: OpenAI no puede indexar ni citar este sitio.

### Caso 2: Permiso explícito (ÓPTIMO)
```
User-agent: GPTBot
Allow: /
```

### Caso 3: No mencionado (NEUTRAL — permiso implícito)
Si el bot no aparece en robots.txt, tiene permiso para crawlear (según el estándar).

### Caso 4: Bloqueo global con excepción (CUIDADO)
```
User-agent: *
Disallow: /

User-agent: Googlebot
Allow: /
```
Este patrón bloquea a TODOS los bots excepto Googlebot, incluyendo todos los bots IA.

## Verificación rápida

Para verificar rápidamente si un sitio bloquea bots IA:
```bash
curl -s https://DOMINIO/robots.txt | grep -iE "GPTBot|ClaudeBot|PerplexityBot|anthropic|Google-Extended"
```

Si no hay output → no están mencionados → permiso implícito.
Si hay output → revisar si dice Allow o Disallow.

## llms.txt — El nuevo estándar emergente

El archivo `llms.txt` (en la raíz del dominio) es una iniciativa de 2024 para dar instrucciones directas a los LLMs sobre el sitio. Aunque no es un estándar oficial, su adopción crece.

### Estructura recomendada de llms.txt:
```markdown
# [Nombre del negocio]

> [Descripción en 1-2 oraciones de qué hace el negocio]

[Párrafo de contexto: quiénes son, dónde operan, qué los diferencia]

## Páginas importantes

- [Homepage](https://ejemplo.cl/): descripción breve
- [Servicios](https://ejemplo.cl/servicios/): lista de servicios principales
- [Sobre nosotros](https://ejemplo.cl/nosotros/): historia y equipo
- [Contacto](https://ejemplo.cl/contacto/): cómo contactarlos

## Información de contacto

- Dirección: [dirección completa]
- Teléfono: [teléfono]
- Email: [email]
- Horario: [horario de atención]
```

### Herramientas para generar llms.txt:
- llmstxt.org — generador online
- Muchos CMS (WordPress, Webflow) tienen plugins/extensiones para crearlo automáticamente

## Prioridad de corrección

Si un sitio bloquea estos bots, la prioridad de corrección es:

1. **Crítico** (corregir hoy): GPTBot, Google-Extended, PerplexityBot
2. **Alto** (corregir esta semana): ClaudeBot, anthropic-ai, Bingbot
3. **Medio** (corregir este mes): meta-externalagent, Applebot-Extended, cohere-ai
4. **Bajo**: los demás
