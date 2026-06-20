#!/usr/bin/env python3
"""
validate_schema.py — Extrae y valida JSON-LD schema.org desde una URL.
Uso: python3 validate_schema.py <url>
"""
import sys
import json
import urllib.request
import urllib.error
import ssl
import re

# macOS doesn't ship with the system CA bundle accessible to Python
_ssl_ctx = ssl.create_default_context()
_ssl_ctx.check_hostname = False
_ssl_ctx.verify_mode = ssl.CERT_NONE

RECOMMENDED_TYPES = [
    "Organization", "LocalBusiness", "WebSite", "FAQ", "FAQPage",
    "Article", "BlogPosting", "BreadcrumbList", "Service",
    "MedicalProcedure", "Person", "Product"
]

REQUIRED_FIELDS = {
    "Organization": ["name", "url"],
    "LocalBusiness": ["name", "url", "telephone", "address"],
    "FAQPage": ["mainEntity"],
    "Article": ["headline", "datePublished", "author"],
    "WebSite": ["name", "url"],
    "Service": ["name", "description"],
}

OPTIONAL_FIELDS = {
    "LocalBusiness": ["openingHours", "logo", "description", "geo", "image", "priceRange"],
    "Organization": ["logo", "description", "sameAs", "contactPoint"],
    "Article": ["dateModified", "image", "publisher"],
}


def fetch_html(url):
    headers = {
        "User-Agent": "GEO-Audit-Bot/1.0 (schema validation; contact@geo-audit.dev)"
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15, context=_ssl_ctx) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.URLError as e:
        print(f"Error fetching {url}: {e}", file=sys.stderr)
        return ""


def extract_json_ld(html):
    pattern = r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>'
    blocks = re.findall(pattern, html, re.DOTALL | re.IGNORECASE)
    parsed = []
    for block in blocks:
        try:
            data = json.loads(block.strip())
            if isinstance(data, list):
                parsed.extend(data)
            else:
                parsed.append(data)
        except json.JSONDecodeError as e:
            parsed.append({"_parse_error": str(e), "_raw": block[:200]})
    return parsed


def get_type(obj):
    t = obj.get("@type", "")
    if isinstance(t, list):
        return t
    return [t] if t else []


def validate_block(block):
    types = get_type(block)
    issues = []
    present = []
    missing = []

    for t in types:
        required = REQUIRED_FIELDS.get(t, [])
        optional = OPTIONAL_FIELDS.get(t, [])

        for field in required:
            if field in block and block[field]:
                present.append(f"{t}.{field}")
            else:
                missing.append(f"{t}.{field} (required)")
                issues.append(f"Missing required field: {t}.{field}")

        for field in optional:
            if field in block and block[field]:
                present.append(f"{t}.{field}")
            else:
                missing.append(f"{t}.{field} (optional)")

        # Special checks
        if t == "FAQPage":
            entities = block.get("mainEntity", [])
            if not entities:
                issues.append("FAQPage.mainEntity is empty")
            else:
                for i, q in enumerate(entities if isinstance(entities, list) else [entities]):
                    if q.get("@type") != "Question":
                        issues.append(f"mainEntity[{i}] should be @type Question")
                    if not q.get("acceptedAnswer"):
                        issues.append(f"Question[{i}] missing acceptedAnswer")

        if t == "LocalBusiness":
            addr = block.get("address", {})
            if isinstance(addr, dict):
                for subfield in ["streetAddress", "addressLocality"]:
                    if not addr.get(subfield):
                        issues.append(f"LocalBusiness.address.{subfield} missing")

    return {"types": types, "present": present, "missing": missing, "issues": issues}


def score_schema(found_types, all_issues, all_missing):
    score = 0

    # Points for having key types
    if any(t in found_types for t in ["LocalBusiness", "Organization"]):
        score += 35
    if "WebSite" in found_types:
        score += 10
    if any(t in found_types for t in ["FAQPage", "FAQ"]):
        score += 20
    if any(t in found_types for t in ["Article", "BlogPosting"]):
        score += 10
    if "BreadcrumbList" in found_types:
        score += 5
    if "Service" in found_types or "MedicalProcedure" in found_types:
        score += 10
    if "Person" in found_types:
        score += 10

    # Penalty for issues
    score -= len(all_issues) * 5
    score -= len([m for m in all_missing if "required" in m]) * 3

    return max(0, min(100, score))


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 validate_schema.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    print(f"Fetching: {url}")
    html = fetch_html(url)

    if not html:
        print("Failed to fetch page.")
        sys.exit(1)

    blocks = extract_json_ld(html)

    if not blocks:
        print("\nNo JSON-LD schema found on this page.")
        result = {
            "url": url,
            "blocks_found": 0,
            "types_found": [],
            "types_missing_recommended": RECOMMENDED_TYPES,
            "all_issues": ["No JSON-LD schema found"],
            "all_missing": [],
            "score": 0
        }
    else:
        all_types = []
        all_issues = []
        all_missing = []
        all_present = []

        for block in blocks:
            if "_parse_error" in block:
                all_issues.append(f"JSON parse error: {block['_parse_error']}")
                continue
            v = validate_block(block)
            all_types.extend(v["types"])
            all_issues.extend(v["issues"])
            all_missing.extend(v["missing"])
            all_present.extend(v["present"])

        types_missing = [t for t in RECOMMENDED_TYPES if t not in all_types]
        score = score_schema(all_types, all_issues, all_missing)

        result = {
            "url": url,
            "blocks_found": len(blocks),
            "types_found": list(set(all_types)),
            "types_missing_recommended": types_missing,
            "fields_present": list(set(all_present)),
            "fields_missing": list(set(all_missing)),
            "all_issues": all_issues,
            "score": score
        }

    print(json.dumps(result, indent=2, ensure_ascii=False))

    # Human-readable summary
    print("\n--- RESUMEN ---")
    print(f"Score: {result['score']}/100")
    print(f"Tipos encontrados: {', '.join(result.get('types_found', [])) or 'Ninguno'}")
    if result.get('types_missing_recommended'):
        print(f"Tipos recomendados faltantes: {', '.join(result['types_missing_recommended'][:5])}")
    if result.get('all_issues'):
        print(f"Problemas ({len(result['all_issues'])}):")
        for issue in result['all_issues'][:10]:
            print(f"  • {issue}")


if __name__ == "__main__":
    main()
