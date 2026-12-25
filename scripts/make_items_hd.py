"""Build crisp 512px HD versions of the 68 Fluent 3D item artworks.

The original 256px PNGs stay untouched as the licensed source / fallback.
Outputs: public/assets/items-hd/<id>.webp (512×512 RGBA, transparent).

For each item:
  - trim transparent padding from the source artwork
  - enlarge with Lanczos through premultiplied alpha (no dark fringes)
  - gently raise colour, contrast and brightness
  - detail-enhance with an unsharp mask on the colour channels
  - normalise the visual size so every tile fills its box consistently
  - save as lossy WebP with full alpha so the 2x/3x phone displays stay crisp
"""
from __future__ import annotations

import re
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "public" / "assets" / "items"
OUT = ROOT / "public" / "assets" / "items-hd"
SIZE = 512
TARGET = 482  # longest visible side inside the 512px transparent box


def item_ids() -> list[str]:
    text = (ROOT / "src" / "game" / "items.ts").read_text(encoding="utf-8")
    ids = re.findall(r"^\s{2}([a-z_]+): \{ id:", text, flags=re.M)
    if len(ids) != 68:
        raise SystemExit(f"Expected 68 item definitions in items.ts, found {len(ids)}")
    return ids


def alpha_bbox(im: Image.Image, threshold: int = 6):
    alpha = im.getchannel("A").point(lambda value: 255 if value > threshold else 0)
    bbox = alpha.getbbox()
    if bbox is None:
        raise ValueError("empty alpha bbox")
    return bbox


def refine(im: Image.Image) -> Image.Image:
    """Detail pass on RGB, keeping the antialiased alpha edge clean."""
    alpha = im.getchannel("A")
    rgb = im.convert("RGB")
    rgb = ImageEnhance.Color(rgb).enhance(1.055)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.035)
    rgb = ImageEnhance.Brightness(rgb).enhance(1.015)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.7, percent=105, threshold=2))
    # A very light alpha sharpen keeps silhouettes crisp without adding halos.
    alpha = alpha.filter(ImageFilter.UnsharpMask(radius=1.1, percent=45, threshold=1))
    out = rgb.convert("RGBA")
    out.putalpha(alpha)
    return out


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    ids = item_ids()
    total = 0
    for item_id in ids:
        src = SRC / f"{item_id}.png"
        im = Image.open(src).convert("RGBA")
        bbox = alpha_bbox(im)
        crop = im.crop(bbox)
        # Resize in premultiplied-alpha mode to avoid dark/white fringes.
        enlarged = crop.convert("RGBa").resize(
            (round(crop.width * TARGET / max(crop.size)), round(crop.height * TARGET / max(crop.size))),
            Image.Resampling.LANCZOS,
        ).convert("RGBA")
        enlarged = refine(enlarged)
        canvas = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
        canvas.alpha_composite(enlarged, ((SIZE - enlarged.width) // 2, (SIZE - enlarged.height) // 2))
        dest = OUT / f"{item_id}.webp"
        canvas.save(dest, "WEBP", quality=93, method=6, alpha_quality=100)
        total += dest.stat().st_size
    print(f"Built {len(ids)} HD item stickers in {OUT} ({total / 1024:.0f} KB total)")


if __name__ == "__main__":
    main()
