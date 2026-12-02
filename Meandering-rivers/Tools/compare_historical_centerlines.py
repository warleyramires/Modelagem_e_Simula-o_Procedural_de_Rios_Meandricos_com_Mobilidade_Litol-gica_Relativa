#!/usr/bin/env python3
"""Executa as três variantes contra linhas históricas e classifica o resultado."""

import argparse
import csv
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

DT_SECONDS = 9460800.0
SECONDS_PER_YEAR = 365.25 * 86400.0


def classify(original, modified, uncertainty):
    difference = original - modified
    threshold = max(uncertainty, original * 0.05)
    if difference >= threshold:
        return "modificado melhor"
    if abs(difference) < threshold:
        return "comparável"
    return "original melhor"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("historical", type=Path)
    parser.add_argument("base_package", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--initial-year", type=int, default=1985)
    parser.add_argument("--repetitions", type=int, default=3)
    parser.add_argument("--uncertainty", type=float, default=30.0)
    args = parser.parse_args()
    initial = args.historical / str(args.initial_year) / "centerline.csv"
    if not initial.exists():
        raise SystemExit(f"linha inicial ausente: {initial}")
    base_package = args.base_package.resolve()
    run_script = base_package.parent.parent / "Benchmarks" / "run_benchmark.sh"
    rows = []
    for target_dir in sorted(args.historical.iterdir()):
        if not target_dir.is_dir() or not target_dir.name.isdigit():
            continue
        target_year = int(target_dir.name)
        if target_year <= args.initial_year:
            continue
        reference = target_dir / "centerline.csv"
        if not reference.exists():
            continue
        steps = max(1, round((target_year - args.initial_year) * SECONDS_PER_YEAR / DT_SECONDS))
        with tempfile.TemporaryDirectory(prefix="historical-river-") as temporary:
            package = Path(temporary)
            results_dir = package / "results"
            results_dir.mkdir()
            for filename in ("terrain.png", "lithology.png"):
                shutil.copy2(base_package / filename, package / filename)
            shutil.copy2(initial, package / "centerline.csv")
            shutil.copy2(reference, package / "reference_centerline.csv")
            environment = os.environ.copy()
            environment.update({
                "REAL_RIVER_DATA_DIR": str(package),
                "BENCHMARK_SCENARIOS": "rio_real",
                "BENCHMARK_STEPS": str(steps),
                "BENCHMARK_REPETITIONS": str(args.repetitions),
                "BENCHMARK_RESULTS_DIR": str(results_dir),
            })
            subprocess.run([str(run_script)], cwd=run_script.parent.parent, env=environment, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            raw = results_dir / "benchmark_raw.csv"
            with raw.open(encoding="utf-8", newline="") as handle:
                for row in csv.DictReader(handle):
                    if row["scenario"] == "rio_real":
                        row["target_year"] = str(target_year)
                        row["historical_steps"] = str(steps)
                        rows.append(row)
    if not rows:
        raise SystemExit("nenhuma época histórica foi executada")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["target_year", "historical_steps"] + [key for key in rows[0] if key not in ("target_year", "historical_steps")]
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"validação histórica concluída: {len(rows)} execuções em {args.output}")


if __name__ == "__main__":
    main()
