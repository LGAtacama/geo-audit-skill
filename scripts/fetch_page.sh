#!/usr/bin/env bash
# fetch_page.sh — Obtiene el HTML de una URL simulando un crawler de IA
# Útil para ver qué ve realmente GPTBot al crawlear el sitio
# Uso: ./fetch_page.sh https://ejemplo.cl [output_file.html]

set -euo pipefail

URL="${1:-}"
OUTPUT="${2:-}"

if [[ -z "$URL" ]]; then
    echo "Uso: $0 <url> [output_file.html]"
    echo "Ej:  $0 https://vitabella.cl page.html"
    exit 1
fi

# Simular GPTBot UA (el más relevante para GEO)
UA="GPTBot/1.0 (+https://openai.com/gptbot)"

echo "Fetching: $URL"
echo "User-Agent: $UA"
echo

CONTENT=$(curl -s --max-time 20 \
    -L \
    -H "User-Agent: $UA" \
    -H "Accept: text/html,application/xhtml+xml" \
    -H "Accept-Language: es-CL,es;q=0.9" \
    "$URL" 2>/dev/null)

if [[ -z "$CONTENT" ]]; then
    echo "❌ No se pudo obtener contenido"
    exit 1
fi

# Análisis básico
TITLE=$(echo "$CONTENT" | grep -oi '<title[^>]*>[^<]*</title>' | sed 's/<[^>]*>//g' | head -1)
DESC=$(echo "$CONTENT" | grep -oi 'name="description"[^>]*content="[^"]*"' | grep -oi 'content="[^"]*"' | head -1)
H1=$(echo "$CONTENT" | grep -oi '<h1[^>]*>[^<]*</h1>' | sed 's/<[^>]*>//g' | head -1)
SCHEMA_COUNT=$(echo "$CONTENT" | grep -c 'application/ld+json' || echo 0)
WORD_COUNT=$(echo "$CONTENT" | sed 's/<[^>]*>//g' | wc -w | tr -d ' ')

echo "=== ANÁLISIS RÁPIDO ==="
echo "Title: ${TITLE:-'[no encontrado]'}"
echo "Meta description: ${DESC:-'[no encontrado]'}"
echo "H1: ${H1:-'[no encontrado]'}"
echo "Bloques JSON-LD: $SCHEMA_COUNT"
echo "Palabras en HTML: ~$WORD_COUNT"
echo

# Verificar si el contenido es JS-heavy (body casi vacío)
BODY_TEXT=$(echo "$CONTENT" | sed -n '/<body/,/<\/body>/p' | sed 's/<[^>]*>//g' | tr -s ' \n' ' ' | head -c 500)
if [[ ${#BODY_TEXT} -lt 100 ]]; then
    echo "⚠️  ADVERTENCIA: El body tiene muy poco texto — el sitio probablemente depende de JavaScript"
    echo "   Los crawlers de IA no ejecutan JS → el contenido puede ser invisible para ellos"
else
    echo "✅ Contenido disponible en HTML estático (${#BODY_TEXT}+ chars en el body)"
fi

echo

# Guardar si se especificó output
if [[ -n "$OUTPUT" ]]; then
    echo "$CONTENT" > "$OUTPUT"
    echo "HTML guardado en: $OUTPUT"
else
    echo "--- Primeros 2000 chars del HTML ---"
    echo "${CONTENT:0:2000}"
fi
