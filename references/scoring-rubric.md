# Rúbrica de Scoring GEO — Referencia detallada

## Pesos por Pilar

| Pilar | Peso | Justificación |
|-------|------|---------------|
| A1 — Acceso técnico | 20% | Filtro fundamental: si los crawlers están bloqueados, nada más importa |
| A2 — Contenido y citabilidad | 25% | Mayor palanca accionable; determina si el contenido es extraíble y citable |
| A3 — Autoridad y entidad | 20% | Construye la "memoria" de la marca en los LLMs; impacto a largo plazo |
| A4 — Visibilidad en IA | 25% | Métrica de resultado: el proxy más directo de citación real |
| A5 — Posición competitiva | 10% | Contexto relativo; útil para priorizar pero no es el objetivo en sí |

**Fórmula:**
```
score_global = (A1 × 0.20) + (A2 × 0.25) + (A3 × 0.20) + (A4 × 0.25) + (A5 × 0.10)
```

---

## Pilar A1: Acceso Técnico (0-100)

| Factor | Peso dentro del pilar | Scoring |
|--------|----------------------|---------|
| robots.txt — bots IA | 40% | 100=todos allowed; 60=mayoría allowed; 20=algunos blocked; 0=GPTBot/Google-Extended bloqueado |
| llms.txt | 15% | 100=existe y bien formado; 50=existe pero básico; 0=no existe |
| Sitemap XML | 15% | 100=existe, actualizado; 50=existe, sin fechas; 0=no existe |
| Schema JSON-LD | 20% | 100=Organization+FAQ completos; 70=solo Organization; 40=schema básico; 0=sin schema |
| Metadatos | 10% | 100=title+description+OG completos y óptimos; 50=incompletos; 0=faltantes |

**Penalizaciones automáticas:**
- GPTBot bloqueado: -30 puntos al pilar
- Google-Extended bloqueado: -20 puntos
- Sin sitemap: -10 puntos
- Sin schema de ningún tipo: -15 puntos

---

## Pilar A2: Contenido y Citabilidad (0-100)

| Factor | Peso dentro del pilar | Scoring |
|--------|----------------------|---------|
| Answer-first format | 20% | 100=todas las páginas principales responden al inicio; 50=mitad; 0=ninguna |
| Estadísticas con fuente | 25% | 100=≥5 stats con fuente; 70=2-4 stats; 30=1 stat; 0=solo afirmaciones genéricas |
| Citas externas | 15% | 100=múltiples citas a organismos/estudios; 50=algún enlace externo; 0=ninguno |
| Estructura (FAQ, headings, listas) | 20% | 100=FAQ + headings lógicos + listas; 60=parcial; 20=solo headings básicos |
| Frescura | 10% | 100=fechas visibles + contenido reciente; 50=sin fechas pero parece reciente; 0=obsoleto |
| E-E-A-T básico | 10% | 100=equipo con credenciales + testimonios; 50=testimonios o credenciales; 0=nada |

**Bonificaciones:**
- FAQPage con schema: +10 puntos al pilar (máximo 100)
- Blog activo con artículos de último año: +5 puntos

---

## Pilar A3: Autoridad y Entidad (0-100)

| Factor | Peso dentro del pilar | Scoring |
|--------|----------------------|---------|
| Google Business Profile | 30% | 100=presente, completo, ≥50 reseñas, rating ≥4.5; 70=presente, parcial; 30=presente, básico; 0=no existe |
| Consistencia NAP | 20% | 100=idéntico en ≥5 fuentes; 70=3-4 fuentes; 40=2 fuentes; 0=inconsistente |
| Menciones en medios | 20% | 100=≥5 menciones en medios; 60=1-4 menciones; 20=solo notas de prensa propias; 0=nada |
| Directorios sectoriales | 15% | 100=listado en ≥5 directorios relevantes; 60=2-4; 20=1; 0=ninguno |
| Presencia social activa | 10% | 100=2+ redes activas con links al sitio; 50=1 red o perfiles desactualizados; 0=sin presencia |
| Wikipedia/Wikidata | 5% | 100=entrada en Wikipedia; 50=solo Wikidata; 0=ninguno |

**Nota sobre GBP:** Para negocios locales, el GBP tiene el mayor impacto individual en citación de IA en consultas locales. Priorizarlo siempre.

---

## Pilar A4: Visibilidad en IA (0-100)

| Factor | Peso dentro del pilar | Scoring |
|--------|----------------------|---------|
| Apariciones en consultas Grupo B (comerciales) | 35% | 100=aparece en top3 en ≥3 de 4 consultas; 60=top5 en 2; 20=solo top10; 0=no aparece |
| Apariciones en consultas Grupo A (informacionales) | 25% | 100=top3 en ≥2 de 3; 50=top5 en 1; 0=no aparece |
| Apariciones en consultas Grupo C (recomendación) | 25% | 100=aparece en ≥2 de 3; 50=en 1; 0=no aparece |
| Calidad del snippet cuando aparece | 15% | 100=snippet describe bien el servicio; 50=aparece pero snippet genérico; 0=no aplica |

**Citation share general:**
- ≥70%: score 90-100
- 50-69%: score 65-89
- 30-49%: score 40-64
- 10-29%: score 15-39
- <10%: score 0-14

---

## Pilar A5: Posición Competitiva (0-100)

| Factor | Peso dentro del pilar | Scoring |
|--------|----------------------|---------|
| Citation share relativo | 60% | 100=la marca lidera o empata al primero; 60=2do lugar; 30=3er lugar; 0=último |
| Brecha de contenido | 40% | 100=la marca tiene más contenido/FAQ que competidores; 50=similar; 0=muy inferior |

**Nota:** Este pilar mide posición relativa, no absoluta. Una marca en un mercado con competidores débiles puede tener score alto aunque su citation share absoluto sea moderado.

---

## Niveles de Score Global

| Score | Nivel | Descripción | Acción recomendada |
|-------|-------|-------------|-------------------|
| 80-100 | **Excelente** | Bien posicionado para citación IA | Mantener y monitorear mensualmente |
| 65-79 | **Bueno** | Brechas menores identificadas | Plan de mejora 30-60 días |
| 50-64 | **Moderado** | Múltiples gaps activos | Trabajo prioritario urgente |
| 35-49 | **Bajo** | Poco visible para motores IA | Plan intensivo 60-90 días |
| 0-34 | **Crítico** | Invisible para IA generativa | Intervención inmediata |

---

## Semáforo por pilar

| Color | Rango | Significado |
|-------|-------|-------------|
| 🟢 Verde | 75-100 | Optimizado |
| 🟡 Amarillo | 50-74 | Mejorable |
| 🔴 Rojo | 0-49 | Crítico |

---

## Impacto × Esfuerzo — Clasificación de hallazgos

### Quick Wins (hacer esta semana)
Impacto **alto** + esfuerzo **bajo** (horas a días):
- Crear o corregir llms.txt
- Desbloquear bots IA en robots.txt
- Completar schema LocalBusiness (nombre, teléfono, dirección, horarios)
- Añadir FAQPage con schema en las páginas principales
- Completar/actualizar Google Business Profile
- Agregar 2-3 estadísticas con fuente al contenido existente
- Añadir fechas de publicación a páginas clave

### Acciones estratégicas (30-90 días)
Impacto **alto** + esfuerzo **alto** (semanas a meses):
- Construir blog con artículos de FAQ para las consultas informacionales
- Conseguir menciones en medios locales (PR, notas de prensa)
- Campaña de reseñas en GBP
- Listado en directorios sectoriales relevantes
- Construir perfiles de equipo con credenciales verificables
- Desarrollar contenido con estadísticas propias (estudios de caso, resultados)

### Acciones opcionales
Impacto **bajo** + esfuerzo **bajo**:
- Ajustar title tags y meta descriptions
- Mejorar estructura H2-H3 en páginas existentes
- Agregar breadcrumbs con schema

### No prioritario
Impacto **bajo** + esfuerzo **alto**:
- Wikipedia (a menos que la marca sea suficientemente notoria)
- Rediseño completo del sitio solo para GEO
