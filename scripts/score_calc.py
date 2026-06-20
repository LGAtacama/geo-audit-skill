#!/usr/bin/env python3
"""
score_calc.py — Calcula el score GEO global desde los 5 JSON de los agentes.
Uso: python3 score_calc.py <ruta_a_carpeta_raw>
     python3 score_calc.py ~/Desktop/geo-audit-vitabella-20260606/raw
"""
import sys
import json
import os

WEIGHTS = {
    "a1_tecnico": 0.20,
    "a2_contenido": 0.25,
    "a3_autoridad": 0.20,
    "a4_visibilidad": 0.25,
    "a5_competitivo": 0.10,
}

PILLAR_NAMES = {
    "a1_tecnico":    "Acceso técnico      (20%)",
    "a2_contenido":  "Contenido/citab.    (25%)",
    "a3_autoridad":  "Autoridad/entidad   (20%)",
    "a4_visibilidad":"Visibilidad en IA   (25%)",
    "a5_competitivo":"Posic. competitiva  (10%)",
}


def get_level(score):
    if score >= 80: return "EXCELENTE"
    if score >= 65: return "BUENO"
    if score >= 50: return "MODERADO"
    if score >= 35: return "BAJO"
    return "CRÍTICO"


def get_emoji(score):
    if score >= 75: return "🟢"
    if score >= 50: return "🟡"
    return "🔴"


def get_color_class(score):
    if score >= 75: return "green"
    if score >= 50: return "yellow"
    return "red"


def main():
    raw_dir = sys.argv[1] if len(sys.argv) > 1 else "raw"

    if not os.path.isdir(raw_dir):
        print(f"Error: '{raw_dir}' no es un directorio válido.")
        sys.exit(1)

    scores = {}
    quick_wins_all = []
    critical_issues_all = []

    for key in WEIGHTS:
        filepath = os.path.join(raw_dir, f"{key}.json")
        if os.path.exists(filepath):
            try:
                with open(filepath, encoding="utf-8") as f:
                    data = json.load(f)
                score = data.get("overall_score", 0)
                scores[key] = score
                quick_wins_all.extend(data.get("quick_wins", [])[:3])
                critical_issues_all.extend(data.get("critical_issues", [])[:2])
            except (json.JSONDecodeError, KeyError) as e:
                print(f"  ⚠ Error reading {filepath}: {e}")
                scores[key] = 0
        else:
            print(f"  ⚠ No encontrado: {filepath} (score = 0)")
            scores[key] = 0

    global_score = sum(scores[k] * WEIGHTS[k] for k in WEIGHTS)

    # Output
    print("\n" + "=" * 60)
    print(f"  SCORE GEO GLOBAL: {global_score:.0f}/100  [{get_level(global_score)}]")
    print("=" * 60)
    print()
    print("Desglose por pilar:")
    for key, name in PILLAR_NAMES.items():
        s = scores[key]
        bar = "█" * (s // 10) + "░" * (10 - s // 10)
        print(f"  {get_emoji(s)}  {name}  {s:3d}/100  {bar}")

    print()
    print("Semáforo: 🟢 ≥75 óptimo · 🟡 50-74 mejorable · 🔴 <50 crítico")
    print()
    print("Interpretación del score global:")
    print("  80-100  Excelente — bien posicionado para citación IA")
    print("  65-79   Bueno     — brechas menores, plan de mejora")
    print("  50-64   Moderado  — múltiples gaps, trabajo urgente")
    print("  35-49   Bajo      — poco visible para motores IA")
    print("  0-34    Crítico   — invisible para IA generativa")

    if quick_wins_all:
        print()
        print("Quick Wins detectados:")
        for i, win in enumerate(quick_wins_all[:5], 1):
            print(f"  {i}. {win}")

    if critical_issues_all:
        print()
        print("Problemas críticos:")
        for issue in critical_issues_all[:5]:
            print(f"  ⚠ {issue}")

    # Return machine-readable summary
    summary = {
        "global_score": round(global_score, 1),
        "global_level": get_level(global_score),
        "pillar_scores": {k: scores[k] for k in WEIGHTS},
        "pillar_classes": {k: get_color_class(scores[k]) for k in WEIGHTS},
        "quick_wins": quick_wins_all[:5],
    }
    print()
    print("--- JSON SUMMARY ---")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
