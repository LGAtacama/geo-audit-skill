# GEO Audit — Skill para Claude Code

Auditoría **GEO** (*Generative Engine Optimization*) completa de un sitio web. Mide qué tan visible es una marca para los motores de IA generativa — **ChatGPT, Perplexity, Claude, Google AI Overviews y Bing Copilot** — y entrega un informe accionable con plan de mejora.

> GEO complementa al SEO: hace que tu negocio **aparezca recomendado cuando una persona le pregunta a una IA**, en vez de solo rankear en una lista de Google.

## ¿Qué hace?

Lanza 5 agentes en paralelo que analizan distintos pilares y consolida todo en un informe (Markdown + HTML visual):

| Pilar | Peso | Qué evalúa |
|-------|------|-----------|
| **Acceso técnico** | 20% | robots.txt, llms.txt, sitemap, schema.org JSON-LD, metadatos, renderizado |
| **Contenido y citabilidad** | 25% | answer-first, estadísticas con fuente, estructura extraíble, E-E-A-T, frescura |
| **Autoridad y entidad** | 20% | menciones en medios, Google Business Profile, NAP, redes, Wikipedia |
| **Visibilidad en IA** | 25% | citation share real en 10 consultas (informacionales, comerciales, recomendación) |
| **Posición competitiva** | 10% | comparación de citation share vs. competidores |

Salida: un **score global 0-100**, semáforo por pilar, matriz impacto×esfuerzo, quick wins, plan de acción a 12 semanas, e informe HTML compartible.

## Instalación

Copia la carpeta del skill a tu directorio de skills de Claude Code:

```bash
git clone https://github.com/LGAtacama/geo-audit-skill.git
mkdir -p ~/.claude/skills/geo-audit
cp -R geo-audit-skill/* ~/.claude/skills/geo-audit/
```

(O agrégalo como submódulo / cópialo a `.claude/skills/geo-audit` dentro de un proyecto.)

## Uso

En Claude Code:

```
/geo-audit https://tusitio.cl
```

El skill infiere marca, ciudad, categoría y competidores, pide confirmación, y luego ejecuta la auditoría completa. Los informes se guardan en `~/Desktop/geo-audit-<dominio>-<fecha>/`.

## Estructura

- `SKILL.md` — instrucciones del skill (fases, prompts de los 5 agentes, scoring, generación de informes)
- `templates/report.html` — plantilla del informe HTML visual
- `references/` — material de referencia GEO
- `scripts/` — utilidades de apoyo

## Idioma

Optimizado para español (Chile), pero adaptable a cualquier mercado/idioma.

---

Hecho con [Claude Code](https://claude.com/claude-code).
