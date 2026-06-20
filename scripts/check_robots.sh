#!/usr/bin/env bash
# check_robots.sh — Verifica robots.txt para crawlers de IA
# Uso: ./check_robots.sh https://ejemplo.cl

set -euo pipefail

URL="${1:-}"
if [[ -z "$URL" ]]; then
    echo "Uso: $0 <url>"
    echo "Ej:  $0 https://vitabella.cl"
    exit 1
fi

DOMAIN=$(echo "$URL" | sed -E 's|https?://||;s|/.*||')
ROBOTS_URL="https://${DOMAIN}/robots.txt"

echo "========================================"
echo "  ROBOTS.TXT CHECK — ${DOMAIN}"
echo "========================================"
echo

CONTENT=$(curl -s --max-time 10 -L -k \
    -H "User-Agent: GEO-Audit-Bot/1.0" \
    "$ROBOTS_URL" 2>/dev/null || echo "FETCH_ERROR")

if [[ "$CONTENT" == "FETCH_ERROR" ]]; then
    echo "❌ No se pudo obtener robots.txt (timeout o error de red)"
    exit 1
fi

if [[ -z "$CONTENT" ]]; then
    echo "⚠️  robots.txt vacío o no encontrado (permiso implícito para todos los bots)"
    exit 0
fi

echo "✅ robots.txt encontrado en: $ROBOTS_URL"
echo

# Función para verificar estado de un bot
check_bot() {
    local bot="$1"
    local content="$2"

    # Check if bot is explicitly mentioned
    if echo "$content" | grep -qi "User-agent:.*$bot"; then
        # Get the block for this bot
        local after_bot
        after_bot=$(echo "$content" | awk -v bot="$bot" 'BEGIN{IGNORECASE=1;p=0} /^[Uu]ser-agent:/{if(tolower($0)~tolower(bot)){p=1}else if(p){exit}} p{print}')
        if echo "$after_bot" | grep -q "Disallow: /"; then
            echo "🔴 BLOQUEADO — Disallow: /"
        elif echo "$after_bot" | grep -q "Allow: /"; then
            echo "🟢 PERMITIDO explícitamente"
        else
            echo "🟡 Mencionado, sin restricciones claras"
        fi
    else
        # Check wildcard
        local wildcard
        wildcard=$(echo "$content" | awk 'BEGIN{p=0} /^User-agent: \*/{p=1;next} /^User-agent:/{if(p)exit} p{print}')
        if echo "$wildcard" | grep -q "Disallow: /"; then
            echo "🔴 BLOQUEADO via wildcard (*)"
        else
            echo "🟡 No mencionado (permiso implícito permitido)"
        fi
    fi
}

echo "Estado de crawlers IA:"
echo "--------------------------------------"
for bot in "GPTBot" "ClaudeBot" "PerplexityBot" "Google-Extended" "anthropic-ai" \
           "OAI-SearchBot" "Bingbot" "DuckAssistBot" "Applebot-Extended" "meta-externalagent"; do
    printf "  %-25s → %s\n" "$bot" "$(check_bot "$bot" "$CONTENT")"
done

# Show Content-Signal if present
echo ""
if echo "$CONTENT" | grep -q "Content-Signal"; then
    echo "⚠️  Content-Signal detectado (Cloudflare managed):"
    echo "$CONTENT" | grep "Content-Signal"
fi

echo
echo "--------------------------------------"
echo "Primeras 40 líneas de robots.txt:"
echo "--------------------------------------"
echo "$CONTENT" | head -40
