"""Download the raw TheMealDB photos listed in scripts/food_photos.json.

The raw 700×700 JPEGs are third-party TheMealDB images and stay in the
gitignored .tools/ folder; never commit them. scripts/make_food_photos.py turns
them into the circular 512px WebP tiles shipped under public/assets/food/.

Usage:
  python scripts/fetch_food_photos.py
  python scripts/make_food_photos.py
"""
from __future__ import annotations

import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "scripts" / "food_photos.json"
OUT = ROOT / ".tools" / "mealdb" / "selected"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    items = json.loads(MANIFEST.read_text(encoding="utf-8"))["items"]
    meals = {entry["mealId"]: entry for entry in items.values()}
    fresh = 0
    for meal_id, entry in sorted(meals.items()):
        dest = OUT / f"{meal_id}.jpg"
        if dest.exists() and dest.stat().st_size > 15_000:
            continue
        for attempt in range(3):
            try:
                request = urllib.request.Request(
                    entry["image"],
                    headers={"User-Agent": "ZhuaPanpan-H5-local-asset-fetch/2.0"},
                )
                data = urllib.request.urlopen(request, timeout=40).read()
                if len(data) < 15_000:
                    raise ValueError("image response too small")
                dest.write_bytes(data)
                fresh += 1
                break
            except Exception as exc:  # pragma: no cover - network fallback
                if attempt == 2:
                    raise SystemExit(f"Failed to fetch {meal_id} ({entry['dishEn']}): {exc}")
                time.sleep(1.2)
        time.sleep(0.08)
    print(f"TheMealDB raw photos ready: {len(meals)} meals in {OUT} ({fresh} downloaded now)")


if __name__ == "__main__":
    main()
