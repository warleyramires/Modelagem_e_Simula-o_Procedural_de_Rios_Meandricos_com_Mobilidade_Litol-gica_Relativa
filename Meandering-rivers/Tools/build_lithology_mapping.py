#!/usr/bin/env python3
"""Cria um mapeamento explícito de unidade geológica para erodibilidade relativa."""

import argparse
import csv
import re
import unicodedata

import geopandas as gpd


def normalize(value):
	text = "" if value is None else str(value)
	text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
	return re.sub(r"\s+", " ", text.upper()).strip()


def choose_e(classification):
	value = normalize(classification)
	if "MATERIAL SUPERFICIAL" in value:
		return 1.75
	if "SEDIMENTAR" in value:
		return 1.35
	if "METAMORFICA" in value and "IGNEA" not in value:
		return 0.75
	if "IGNEA" in value or "IGNEA" in value:
		return 0.50
	return 1.0


def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("vector")
	parser.add_argument("output_csv")
	parser.add_argument("--key-field", default="COD_UNI_ES")
	parser.add_argument("--class-field", default="CLASSE_R_1")
	args = parser.parse_args()

	data = gpd.read_file(args.vector, encoding="latin1")
	missing = {args.key_field, args.class_field} - set(data.columns)
	if missing:
		raise SystemExit("campos ausentes: " + ", ".join(sorted(missing)))

	rows = {}
	for _, feature in data[[args.key_field, args.class_field]].iterrows():
		key = str(feature[args.key_field]).strip()
		if not key or key == "nan":
			continue
		rows[key] = choose_e(feature[args.class_field])

	with open(args.output_csv, "w", newline="", encoding="utf-8") as handle:
		writer = csv.writer(handle)
		writer.writerow(["source_value", "E"])
		for key in sorted(rows, key=lambda value: int(value) if value.isdigit() else value):
			writer.writerow([key, f"{rows[key]:.2f}"])

	print(f"mapeamento criado: {len(rows)} unidades -> {args.output_csv}")


if __name__ == "__main__":
	main()
