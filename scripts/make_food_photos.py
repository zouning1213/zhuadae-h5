"""Build 512px circular real-dish photo stickers for the game.

Input:
  scripts/food_photos.json        curated 68-dish manifest (TheMealDB source URLs + names)
  .tools/mealdb/selected/<id>.jpg  raw downloaded TheMealDB meal photos (gitignored, not committed)

Output:
  public/assets/food/<item-id>.webp  512×512 RGBA, circular crop, warm cream sticker border

Usage:
  python scripts/make_food_photos.py
  # optional: --photos <folder with <mealId>.jpg files> --out <output folder>
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "scripts" / "food_photos.json"
DEFAULT_PHOTOS = ROOT / ".tools" / "mealdb" / "selected"
DEFAULT_OUT = ROOT / "public" / "assets" / "food"

# Work at 2× the final 512px size for crisp alpha edges.
S = 1024
C = S // 2
R_OUTER = 496       # cream rim + thin warm outline
R_PHOTO = 472       # circular photograph


def cover_square(im: Image.Image, size: int) -> Image.Image:
    w, h = im.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    crop = im.crop((left, top, left + side, top + side))
    return crop.resize((size, size), Image.Resampling.LANCZOS)


def disc_mask(radius: int) -> Image.Image:
    mask = Image.new("L", (radius * 2, radius * 2), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, radius * 2 - 1, radius * 2 - 1), fill=255)
    return mask


def make_sticker(photo: Image.Image) -> Image.Image:
    photo = cover_square(photo.convert("RGB"), R_PHOTO * 2)
    # Gentle, consistent polish; keep each kitchen photo's real character.
    photo = ImageEnhance.Contrast(photo).enhance(1.028)
    photo = ImageEnhance.Color(photo).enhance(1.035)
    photo = ImageEnhance.Brightness(photo).enhance(1.015)
    photo = ImageEnhance.Sharpness(photo).enhance(1.06)
    photo = photo.convert("RGBA")
    photo.putalpha(disc_mask(R_PHOTO))

    # Cream sticker rim with a thin toasted-gold outer edge for contrast on light plates.
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    dist = np.sqrt((xx - C) ** 2 + (yy - C) ** 2)
    rim = np.zeros((S, S, 4), dtype=np.float32)
    t = np.clip((yy - (C - R_OUTER)) / (2 * R_OUTER), 0, 1)
    top = np.array([255, 252, 242], np.float32)
    bottom = np.array([255, 237, 196], np.float32)
    for k in range(3):
        rim[..., k] = top[k] + (bottom[k] - top[k]) * t
    rim[..., 3] = np.clip(R_OUTER + 0.5 - dist, 0, 1) * 255
    canvas = Image.fromarray(np.clip(rim, 0, 255).astype(np.uint8), "RGBA")
    draw = ImageDraw.Draw(canvas)
    # thin toasted outline at the outside and a fine white inner lip
    draw.ellipse((C - R_OUTER + 3, C - R_OUTER + 3, C + R_OUTER - 3, C + R_OUTER - 3), outline=(205, 153, 91, 240), width=7)
    draw.ellipse((C - R_OUTER + 13, C - R_OUTER + 13, C + R_OUTER - 13, C + R_OUTER - 13), outline=(255, 255, 255, 235), width=5)
    # photo sits centred inside the rim; draw a subtle inner edge shadow behind it
    shade = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    sd.ellipse((C - R_PHOTO - 6, C - R_PHOTO - 4, C + R_PHOTO + 6, C + R_PHOTO + 8), fill=(95, 55, 22, 58))
    canvas.alpha_composite(shade.filter(ImageFilter.GaussianBlur(7)))
    canvas.alpha_composite(photo, (C - R_PHOTO, C - R_PHOTO))
    # light gloss along the upper-left inside the border
    canvas = canvas.resize((512, 512), Image.Resampling.LANCZOS)
    return canvas


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--photos", default=str(DEFAULT_PHOTOS))
    parser.add_argument("--out", default=str(DEFAULT_OUT))
    args = parser.parse_args()
    photos = Path(args.photos)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))["items"]
    total = 0
    for item_id, entry in data.items():
        src = photos / f"{entry['mealId']}.jpg"
        if not src.exists():
            raise SystemExit(f"Missing source photo for {item_id} ({entry['dishEn']}): {src}")
        sticker = make_sticker(Image.open(src))
        dest = out / f"{item_id}.webp"
        sticker.save(dest, "WEBP", quality=90, method=4, alpha_quality=100)
        total += dest.stat().st_size
    print(f"Built {len(data)} real-dish photo stickers in {out} ({total / 1024:.0f} KB total)")


if __name__ == "__main__":
    main()
