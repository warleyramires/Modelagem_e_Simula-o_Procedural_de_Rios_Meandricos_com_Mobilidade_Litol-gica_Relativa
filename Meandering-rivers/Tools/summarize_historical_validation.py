#!/usr/bin/env python3
"""Resume erros históricos e classifica baseline versus mobilidade litológica."""

import argparse
import csv
import statistics
from collections import defaultdict


def median(rows, key):
    return statistics.median(float(row[key]) for row in rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("raw_csv")
    parser.add_argument("summary_csv")
    parser.add_argument("report_md")
    parser.add_argument("--uncertainty", type=float, default=30.0)
    args = parser.parse_args()
    groups = defaultdict(list)
    with open(args.raw_csv, encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            groups[(int(row["target_year"]), row["variant"], int(row["historical_steps"]))].append(row)
    original = {(year, steps): rows for (year, variant, steps), rows in groups.items() if variant == "original"}
    summaries = []
    for (year, variant, steps), rows in sorted(groups.items()):
        base_rows = original[(year, steps)]
        original_error = median(base_rows, "reference_centerline_error")
        error = median(rows, "reference_centerline_error")
        rmse = median(rows, "reference_centerline_rmse")
        p95 = median(rows, "reference_centerline_p95") if "reference_centerline_p95" in rows[0] else -1.0
        max_error = median(rows, "reference_centerline_max_error")
        time = median(rows, "total_time_ns")
        if variant == "original":
            classification = "baseline"
        elif variant == "modificado_litologico":
            difference = original_error - error
            threshold = max(args.uncertainty, original_error * 0.05)
            classification = "modificado melhor" if difference >= threshold else ("comparável" if abs(difference) < threshold else "original melhor")
        else:
            classification = "controle neutro"
        summaries.append({
            "target_year": year,
            "steps": steps,
            "variant": variant,
            "samples": len(rows),
            "time_median_ns": time,
            "mean_centerline_error": error,
            "rmse_centerline_error": rmse,
            "p95_centerline_error": p95,
            "max_centerline_error": max_error,
            "error_delta_vs_original_percent": 100.0 * (error - original_error) / original_error if original_error else 0.0,
            "classification": classification,
        })
    with open(args.summary_csv, "w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summaries[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(summaries)
    with open(args.report_md, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("# Validação histórica do Rio São Francisco\n\n")
        handle.write("A linha de 1985 foi usada como estado inicial (orientada de montante para jusante, SW para NE, assim como todas as referências); cada data posterior foi comparada com a simulação usando o mesmo terreno, litologia, sementes e número equivalente de passos. O erro é a distância simétrica ponto-segmento entre a linha simulada e a linha extraída por NDWI, restrita à faixa longitudinal de sobreposição comum para evitar artefatos de truncamento nas bordas das máscaras de água.\n\n")
        handle.write("## Resultados\n\n| Ano | Passos | Variante | Tempo mediano (s) | Erro médio (m) | RMSE (m) | D95 (m) | Erro máximo (m) | Variação do erro | Classificação |\n|---:|---:|---|---:|---:|---:|---:|---:|---:|---|\n")
        for row in summaries:
            handle.write(f"| {row['target_year']} | {row['steps']} | {row['variant']} | {float(row['time_median_ns']) / 1e9:.3f} | {float(row['mean_centerline_error']):.2f} | {float(row['rmse_centerline_error']):.2f} | {float(row['p95_centerline_error']):.2f} | {float(row['max_centerline_error']):.2f} | {float(row['error_delta_vs_original_percent']):+.2f}% | {row['classification']} |\n")
        handle.write("\n## Critério\n\n")
        handle.write(f"A versão litológica é considerada melhor quando reduz o erro em pelo menos 5% e mais de {args.uncertainty:.0f} m; é comparável quando a diferença fica abaixo de um desses limites. Essa comparação mede aderência geométrica às linhas extraídas, não prova causalidade geológica absoluta.\n\n")
        handle.write("O original não consulta o campo E. Portanto, a variante litológica é funcionalmente a única que modela resistência espacial; a classificação acima responde se essa capacidade também reduziu o erro histórico.\n")
    print(f"resumo histórico escrito em {args.summary_csv} e {args.report_md}")


if __name__ == "__main__":
    main()
