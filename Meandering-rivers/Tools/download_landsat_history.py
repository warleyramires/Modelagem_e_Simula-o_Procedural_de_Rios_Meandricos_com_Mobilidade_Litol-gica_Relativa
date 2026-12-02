#!/usr/bin/env python3
"""Localiza e baixa cenas Landsat Collection 2 para o trecho real do projeto."""

import argparse
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


STAC_SEARCH = "https://planetarycomputer.microsoft.com/api/stac/v1/search"
SIGN_URL = "https://planetarycomputer.microsoft.com/api/sas/v1/sign"
DEFAULT_BBOX = (-40.65, -9.55, -40.35, -9.25)
YEARS = (1985, 1995, 2005, 2015, 2020, 2025)
ASSETS = ("green", "nir08", "qa_pixel")


def fetch_json(url, params):

	query = urllib.parse.urlencode(params)
	request = urllib.request.Request(f"{url}?{query}", headers={"Accept": "application/geo+json"})
	for attempt in range(6):
		try:
			with urllib.request.urlopen(request, timeout=60) as response:
				return json.load(response)
		except urllib.error.HTTPError as error:
			if error.code != 429 or attempt == 5:
				raise
			time.sleep(10 * (attempt + 1))


def choose_scene(features, year):
	if not features:
		raise RuntimeError(f"nenhuma cena Landsat encontrada para {year}")
	ordered = sorted(features, key=lambda item: (
		float(item.get("properties", {}).get("eo:cloud_cover", 100.0)),
		abs(int(item["properties"]["datetime"][:4]) - year),
	))
	return ordered[0]


def download(url, destination):
	destination.parent.mkdir(parents=True, exist_ok=True)
	signed = fetch_json(SIGN_URL, {"href": url})["href"]
	length_request = urllib.request.Request(signed, method="HEAD")
	with urllib.request.urlopen(length_request, timeout=60) as response:
		expected = int(response.headers.get("Content-Length", "0"))
	current = destination.stat().st_size if destination.exists() else 0
	if expected > 0 and current == expected:
		return
	if expected > 0 and current > expected:
		destination.unlink()
		current = 0
	headers = {"User-Agent": "meandering-rivers-historical/1.0"}
	mode = "ab" if current > 0 else "wb"
	if current > 0:
		headers["Range"] = f"bytes={current}-"
	request = urllib.request.Request(signed, headers=headers)
	with urllib.request.urlopen(request, timeout=180) as response, destination.open(mode) as output:
		while True:
			chunk = response.read(1024 * 1024)
			if not chunk:
				break
			output.write(chunk)


def main():
	parser = argparse.ArgumentParser()
	parser.add_argument("output", type=Path)
	parser.add_argument("--years", default=",".join(map(str, YEARS)))
	parser.add_argument("--bbox", nargs=4, type=float, default=DEFAULT_BBOX)
	parser.add_argument("--window-years", type=int, default=1)
	args = parser.parse_args()
	output = args.output
	output.mkdir(parents=True, exist_ok=True)
	manifest_path = output / "manifest.json"
	if manifest_path.exists():
		manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
	else:
		manifest = {"source": STAC_SEARCH, "bbox_wgs84": list(args.bbox), "scenes": []}
	for year_text in args.years.split(","):
		year = int(year_text)
		start = f"{year - args.window_years:04d}-01-01T00:00:00Z"
		# Uma época histórica não pode usar uma cena posterior ao ano-alvo.
		end = f"{year:04d}-12-31T23:59:59Z"
		result = fetch_json(STAC_SEARCH, {
			"collections": "landsat-c2-l2",
			"bbox": ",".join(map(str, args.bbox)),
			"datetime": f"{start}/{end}",
			"limit": 100,
		})
		scene = choose_scene(result.get("features", []), year)
		properties = scene.get("properties", {})
		date = properties["datetime"][:10]
		scene_dir = output / str(year)
		scene_assets = {}
		for asset_name in ASSETS:
			asset = scene["assets"].get(asset_name)
			if asset is None:
				raise RuntimeError(f"ativo {asset_name} ausente na cena {scene['id']}")
			destination = scene_dir / Path(urllib.parse.urlparse(asset["href"]).path).name
			download(asset["href"], destination)
			print(f"{year}: {asset_name} -> {destination.name}", flush=True)
			scene_assets[asset_name] = {"href": asset["href"], "path": str(destination.relative_to(output))}
		record = {
			"target_year": year,
			"acquisition_date": date,
			"id": scene["id"],
			"cloud_cover": properties.get("eo:cloud_cover"),
			"platform": properties.get("platform"),
			"assets": scene_assets,
		}
		manifest["scenes"] = [item for item in manifest["scenes"] if item["target_year"] != year]
		manifest["scenes"].append(record)
		manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
	print(f"{len(manifest['scenes'])} cenas Landsat registradas em {output}")


if __name__ == "__main__":
	main()
