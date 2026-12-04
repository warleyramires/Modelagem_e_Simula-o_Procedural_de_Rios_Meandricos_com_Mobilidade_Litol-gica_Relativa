#!/usr/bin/env python3
"""Valida os invariantes do walkthrough real sem executar o navegador."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> int:
    if len(sys.argv) != 3:
        print("uso: walkthrough_regression.py <dados.json> <walkthrough.html>")
        return 2
    payload = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    html = Path(sys.argv[2]).read_text(encoding="utf-8")
    variants = {item["variant"]: item for item in payload["variants"]}
    assert set(variants) == {"modificado_neutro", "modificado_litologico"}
    expected_steps = [0, 100, 200, 300, 400, 500]
    for variant in variants.values():
        assert [item["step"] for item in variant["snapshots"]] == expected_steps
        assert all(item["invalid_values"] == 0 for item in variant["snapshots"])
        assert all(item["point_count"] >= 4 for item in variant["snapshots"])
    assert variants["modificado_neutro"]["snapshots"][0]["points"] == variants["modificado_litologico"]["snapshots"][0]["points"]
    diagnostic = variants["modificado_litologico"]["diagnostic"]
    assert diagnostic["valid"]
    assert diagnostic["mean"] > 0
    assert 0.25 <= diagnostic["mobility"] <= 2.0
    assert len(diagnostic["corners"]) == 4
    assert "const DATA=" in html
    assert "E_margem / Ē" in html
    assert "stepSlider" in html
    assert "__DATA__" not in html
    print("walkthrough: snapshots, diagnóstico e HTML válidos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
