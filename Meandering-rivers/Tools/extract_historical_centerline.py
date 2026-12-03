#!/usr/bin/env python3
"""Extrai linhas centrais históricas de máscaras NDWI Landsat."""

import argparse
import csv
import json
from collections import deque
from pathlib import Path

import numpy as np
import rasterio
from rasterio.warp import transform as reproject_coords, transform_bounds
from rasterio.windows import from_bounds
from skimage.measure import label
from skimage.morphology import binary_closing, remove_small_objects, skeletonize, disk


def read_band(path, window):
	with rasterio.open(path) as source:
		array = source.read(1, window=window).astype(np.float32)
		transform = source.window_transform(window)
		return array, transform


def longest_skeleton_path(skeleton):
	points = {tuple(point) for point in np.argwhere(skeleton)}
	if len(points) < 4:
		raise RuntimeError("esqueleto insuficiente para extrair uma linha central")
	def neighbours(point):
		r, c = point
		return [candidate for candidate in ((r + dr, c + dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc) if candidate in points]
	endpoints = [point for point in points if len(neighbours(point)) == 1]
	if not endpoints:
		endpoints = [next(iter(points))]
	def bfs(start):
		queue = deque([start])
		parents = {start: None}
		distance = {start: 0}
		while queue:
			current = queue.popleft()
			for candidate in neighbours(current):
				if candidate not in parents:
					parents[candidate] = current
					distance[candidate] = distance[current] + 1
					queue.append(candidate)
		return parents, distance
	first_parents, first_distance = bfs(endpoints[0])
	far_end = max((point for point in endpoints if point in first_parents), key=lambda point: first_distance[point])
	parents, distance = bfs(far_end)
	finish = max((point for point in endpoints if point in parents), key=lambda point: distance[point])
	path = []
	while finish is not None:
		path.append(finish)
		finish = parents[finish]
	return list(reversed(path))


def orient_downstream(points):
	# Rio São Francisco em Juazeiro/Petrolina escoa de SW para NE.
	if len(points) >= 2 and (points[0, 0] + points[0, 1]) > (points[-1, 0] + points[-1, 1]):
		return points[::-1].copy()
	return points


def resample(points, count):
	points = np.asarray(points, dtype=np.float64)
	distance = np.sqrt(np.sum(np.diff(points, axis=0) ** 2, axis=1))
	cumulative = np.concatenate(([0.0], np.cumsum(distance)))
	if cumulative[-1] <= 0.0:
		raise RuntimeError("linha central sem comprimento")
	targets = np.linspace(0.0, cumulative[-1], count)
	return np.column_stack([np.interp(targets, cumulative, points[:, axis]) for axis in range(2)])


def write_csv(path, points):
	with path.open("w", encoding="utf-8", newline="") as handle:
		handle.write("# historical centerline; x,y; domain is -20000..20000\n")
		for x, y in points:
			handle.write(f"{x:.9f},{y:.9f}\n")


def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("raw_dir", type=Path)
	parser.add_argument("output_dir", type=Path)
	parser.add_argument("--year", type=int, required=True)
	parser.add_argument("--bbox-utm", nargs=4, type=float, default=[315871, 8940472, 355871, 8980472])
	parser.add_argument("--threshold", type=float, default=0.10)
	parser.add_argument("--points", type=int, default=217)
	parser.add_argument("--minimum-pixels", type=int, default=100)
	args = parser.parse_args()

	with (args.raw_dir / "manifest.json").open(encoding="utf-8") as handle:
		manifest = json.load(handle)
	scene = next(item for item in manifest["scenes"] if item["target_year"] == args.year)
	asset_paths = {key: args.raw_dir / value["path"] for key, value in scene["assets"].items()}
	with rasterio.open(asset_paths["green"]) as source:
		source_crs = source.crs
		# Landsat usa UTM norte/sul conforme o produto; o pacote do projeto usa
		# EPSG:31984. Transformamos o recorte antes de construir a janela.
		source_bounds = transform_bounds("EPSG:31984", source.crs, *args.bbox_utm)
		window = from_bounds(*source_bounds, transform=source.transform)
		green, transform = read_band(asset_paths["green"], window)
		nir, _ = read_band(asset_paths["nir08"], window)
		qa, _ = read_band(asset_paths["qa_pixel"], window)
	valid = ((qa.astype(np.uint16) & ((1 << 1) | (1 << 2) | (1 << 3) | (1 << 4) | (1 << 5))) == 0)
	green = green * 0.0000275 - 0.2
	nir = nir * 0.0000275 - 0.2
	ndwi = np.divide(green - nir, green + nir, out=np.zeros_like(green), where=np.abs(green + nir) > 1e-6)
	water = (ndwi >= args.threshold) & valid & np.isfinite(ndwi)
	water = binary_closing(water, disk(2))
	water = remove_small_objects(water, min_size=args.minimum_pixels)
	labels = label(water, connectivity=2)
	if labels.max() == 0:
		raise RuntimeError(f"nenhuma água encontrada para {args.year}")
	areas = [(labels == index).sum() for index in range(1, labels.max() + 1)]
	water = labels == (1 + int(np.argmax(areas)))
	skeleton = skeletonize(water)
	path = longest_skeleton_path(skeleton)
	rows = np.asarray([point[0] for point in path])
	cols = np.asarray([point[1] for point in path])
	xs, ys = rasterio.transform.xy(transform, rows, cols)
	world_x, world_y = reproject_coords(source.crs, "EPSG:31984", xs, ys)
	world = resample(np.column_stack([world_x, world_y]), args.points)
	xmin, ymin, xmax, ymax = args.bbox_utm
	normalized = np.column_stack([
		-20000.0 + (world[:, 0] - xmin) / (xmax - xmin) * 40000.0,
		-20000.0 + (world[:, 1] - ymin) / (ymax - ymin) * 40000.0,
	])
	normalized = orient_downstream(normalized)
	args.output_dir.mkdir(parents=True, exist_ok=True)
	write_csv(args.output_dir / "centerline.csv", normalized)
	with rasterio.open(args.output_dir / "water_mask.tif", "w", driver="GTiff", height=water.shape[0], width=water.shape[1], count=1, dtype="uint8", transform=transform, crs=source_crs) as destination:
		destination.write(water.astype("uint8"), 1)
	with (args.output_dir / "extraction_metrics.json").open("w", encoding="utf-8") as handle:
		json.dump({"year": args.year, "acquisition_date": scene["acquisition_date"], "ndwi_threshold": args.threshold, "water_pixels": int(water.sum()), "skeleton_pixels": len(path), "centerline_points": len(normalized), "cloud_cover": scene["cloud_cover"]}, handle, indent=2)
	print(f"{args.year}: {len(normalized)} pontos, água={int(water.sum())} pixels, nuvens={scene['cloud_cover']}")


if __name__ == "__main__":
	main()
