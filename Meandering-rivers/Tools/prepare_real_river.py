#!/usr/bin/env python3
"""Prepara DEM, litologia e linha central reais para o simulador."""

import argparse
import csv
import json
import math
import os
from pathlib import Path

import geopandas as gpd
import numpy as np
import rasterio
from rasterio.features import rasterize
from rasterio.transform import from_bounds
from rasterio.warp import Resampling, reproject
from shapely.geometry import box
from shapely.ops import linemerge, substring, unary_union


def read_mapping(path):
	with open(path, encoding="utf-8", newline="") as handle:
		return {row["source_value"].strip(): float(row["E"]) for row in csv.DictReader(handle)}


def largest_line(geometries):
	merged = linemerge(unary_union(list(geometries)))
	lines = list(merged.geoms) if merged.geom_type == "MultiLineString" else [merged]
	return max(lines, key=lambda line: line.length)


def write_png(path, array):
	with rasterio.open(path, "w", driver="PNG", width=array.shape[1], height=array.shape[0], count=1, dtype="uint8") as dst:
		dst.write(array.astype("uint8"), 1)


def scale_to_byte(values, minimum, maximum):
	if not math.isfinite(minimum) or not math.isfinite(maximum) or maximum <= minimum:
		return np.full(values.shape, 127, dtype="uint8")
	normalized = np.clip((values - minimum) / (maximum - minimum), 0.0, 1.0)
	return np.rint(normalized * 255.0).astype("uint8")


def normalized_points(line, domain_size, max_points):
	count = max(4, min(max_points, int(math.ceil(line.length / max(line.length / max_points, 1.0)))))
	points = [line.interpolate(line.length * i / (count - 1)) for i in range(count)]
	min_x, min_y, max_x, max_y = line.bounds
	span = max(max_x - min_x, max_y - min_y)
	padding = domain_size * 0.05
	usable = domain_size - 2.0 * padding
	center_x = (min_x + max_x) / 2.0
	center_y = (min_y + max_y) / 2.0
	result = []
	for point in points:
		result.append((padding + (point.x - center_x + span / 2.0) / span * usable,
			padding + (point.y - center_y + span / 2.0) / span * usable))
	return result


def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("dem")
	parser.add_argument("centerline")
	parser.add_argument("geology")
	parser.add_argument("mapping")
	parser.add_argument("output")
	parser.add_argument("--river-name", default="Rio São Francisco")
	parser.add_argument("--name-field", default="NOME")
	parser.add_argument("--geology-field", default="COD_UNI_ES")
	parser.add_argument("--target-srs", default="EPSG:31984")
	parser.add_argument("--domain-size", type=float, default=20000.0)
	parser.add_argument("--pixels", type=int, default=256)
	parser.add_argument("--max-centerline-points", type=int, default=400)
	parser.add_argument("--start-fraction", type=float, default=0.0)
	parser.add_argument("--end-fraction", type=float, default=1.0)
	args = parser.parse_args()

	output = Path(args.output)
	output.mkdir(parents=True, exist_ok=True)
	mapping = read_mapping(args.mapping)

	lines = gpd.read_file(args.centerline, encoding="latin1")
	if args.name_field in lines.columns and args.river_name:
		selected = lines[lines[args.name_field].fillna("").astype(str).str.casefold() == args.river_name.casefold()]
	else:
		selected = lines
	if selected.empty:
		raise SystemExit("nenhuma linha foi encontrada para o rio selecionado")
	line = largest_line(selected.geometry)
	line = gpd.GeoSeries([line], crs=lines.crs).to_crs(args.target_srs).iloc[0]
	if not 0.0 <= args.start_fraction < args.end_fraction <= 1.0:
		raise SystemExit("frações do centroline devem satisfazer 0 <= início < fim <= 1")
	if args.start_fraction > 0.0 or args.end_fraction < 1.0:
		line = substring(line, args.start_fraction * line.length, args.end_fraction * line.length)

	geology = gpd.read_file(args.geology, encoding="latin1").to_crs(args.target_srs)
	if args.geology_field not in geology.columns:
		raise SystemExit(f"campo geológico ausente: {args.geology_field}")
	geology["_E"] = geology[args.geology_field].astype(str).str.strip().map(mapping)
	if geology["_E"].isna().any():
		missing = geology.loc[geology["_E"].isna(), args.geology_field].astype(str).unique()[:10]
		raise SystemExit("unidades sem mapeamento E: " + ", ".join(missing))

	line_min_x, line_min_y, line_max_x, line_max_y = line.bounds
	center_x = (line_min_x + line_max_x) / 2.0
	center_y = (line_min_y + line_max_y) / 2.0
	span = max(line_max_x - line_min_x, line_max_y - line_min_y)
	margin = span * 0.05
	min_x = center_x - span / 2.0 - margin
	max_x = center_x + span / 2.0 + margin
	min_y = center_y - span / 2.0 - margin
	max_y = center_y + span / 2.0 + margin
	domain = box(min_x, min_y, max_x, max_y)
	transform = from_bounds(min_x, min_y, max_x, max_y, args.pixels, args.pixels)

	with rasterio.open(args.dem) as source:
		dem = np.full((args.pixels, args.pixels), np.nan, dtype="float32")
		reproject(source=rasterio.band(source, 1), destination=dem, src_transform=source.transform,
			src_crs=source.crs, dst_transform=transform, dst_crs=args.target_srs,
			resampling=Resampling.bilinear, dst_nodata=np.nan)

	geology_shapes = ((geometry, value) for geometry, value in zip(geology.geometry, geology["_E"]) if geometry.intersects(domain))
	lithology = rasterize(geology_shapes, out_shape=(args.pixels, args.pixels), transform=transform, fill=np.nan, dtype="float32")
	if not np.isfinite(dem).any() or not np.isfinite(lithology).any():
		raise SystemExit("DEM ou litologia não cobre o domínio selecionado")

	dem_valid = dem[np.isfinite(dem)]
	lith_valid = lithology[np.isfinite(lithology)]
	dem_min, dem_max = float(np.min(dem_valid)), float(np.max(dem_valid))
	lith_min, lith_max = 0.25, 1.75
	write_png(output / "terrain.png", scale_to_byte(dem, dem_min, dem_max))
	write_png(output / "lithology.png", scale_to_byte(np.nan_to_num(lithology, nan=1.0), lith_min, lith_max))

	points = normalized_points(line, args.domain_size, args.max_centerline_points)
	with open(output / "centerline.csv", "w", encoding="utf-8") as handle:
		handle.write("# normalized centerline; x,y; domain is 0..20000\n")
		for x, y in points:
			handle.write(f"{x:.9f},{y:.9f}\n")

	manifest = {
		"name": "rio_sao_francisco_remanso_sobradinho",
		"target_srs": args.target_srs,
		"domain_size": args.domain_size,
		"pixels": args.pixels,
		"river_name": args.river_name,
		"centerline_selection": "maior geometria contínua com nome do rio",
		"centerline_fraction": [args.start_fraction, args.end_fraction],
		"terrain_source": os.path.relpath(args.dem, output),
		"centerline_source": os.path.relpath(args.centerline, output),
		"geology_source": os.path.relpath(args.geology, output),
		"geology_field": args.geology_field,
		"dem_range": [dem_min, dem_max],
		"lithology_range": [lith_min, lith_max],
		"lithology_mapping": os.path.relpath(args.mapping, output),
		"lithology_encoding": "PNG 0..255 maps linearly to E 0.25..1.75",
		"centerline_points": len(points),
	}
	with open(output / "manifest.json", "w", encoding="utf-8") as handle:
		json.dump(manifest, handle, indent=2, ensure_ascii=False)

	print(f"pacote preparado em {output} ({len(points)} pontos, domínio {span + 2 * margin:.1f} m)")


if __name__ == "__main__":
	main()
