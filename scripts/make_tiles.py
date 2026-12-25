"""Turn 12 selected pages from the user's PDF into fruit-tile photo stickers.

Raw PDF pages stay in .tools/tiles-input/ (gitignored, never committed).
Outputs are 512×512 transparent WebP stickers in public/assets/tiles/:
  - circular Panpan portrait with a per-fruit colour ring and white sticker border
  - original Fluent 3D fruit badge in the bottom-right corner to keep type cues
  - handled UI overlays (black blocks, dots, status elements) excluded by the crop
  - the only background diner in the selected photos is excluded by cropping page 26

Usage:
  python scripts/make_tiles.py --pdf "path/to/from-wechat.pdf"
If .tools/tiles-input/pages/pNN.jpg already exists, --pdf can be omitted.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".tools" / "tiles-input"
PAGE_CACHE = WORK / "pages"
OUT = ROOT / "public" / "assets" / "tiles"
FRUIT_DIR = ROOT / "public" / "assets" / "items"

S = 1024          # working resolution, downsampled to 512 on save
C = S // 2        # badge / photo centre
R_WHITE = 460     # outer white sticker border
R_RING = 442      # coloured ring outer radius
R_INNER_WHITE = 402
R_PHOTO = 382


def parse_pdf(pdf_path: Path) -> None:
    from pypdf import PdfReader

    PAGE_CACHE.mkdir(parents=True, exist_ok=True)
    reader = PdfReader(str(pdf_path))
    for page_no in [4, 7, 8, 9, 11, 15, 16, 17, 20, 23, 26, 27]:
        page = reader.pages[page_no - 1]
        images = list(page.images)
        if len(images) != 1:
            raise SystemExit(f"Expected one embedded image on PDF page {page_no}, found {len(images)}")
        image = images[0].image.convert("RGB")
        image.save(PAGE_CACHE / f"p{page_no:02d}.jpg", quality=96, subsampling=0)


def load_page(page_no: int) -> Image.Image:
    path = PAGE_CACHE / f"p{page_no:02d}.jpg"
    if not path.exists():
        raise SystemExit(
            f"Missing {path}. Run with --pdf pointing to the supplied PDF (or extract the pages first)."
        )
    return Image.open(path).convert("RGB")


def cover(im: Image.Image, size: int) -> Image.Image:
    w, h = im.size
    scale = max(size / w, size / h)
    nw, nh = int(round(w * scale)), int(round(h * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left, top = (nw - size) // 2, (nh - size) // 2
    return resized.crop((left, top, left + size, top + size))


def padded(im: Image.Image, box: tuple[int, int, int, int], *, side: int, blur: int = 42, dim: float = 0.84, feather_frac: float = 0.085) -> Image.Image:
    """Square crop for tall phone photos: soft blurred side bands keep the full face."""
    x0, y0, x1, y1 = box
    crop = im.crop(box)
    bg = cover(crop, side).filter(ImageFilter.GaussianBlur(blur))
    bg = ImageEnhance.Brightness(bg).enhance(dim)
    bg = ImageEnhance.Color(bg).enhance(0.9)
    fg_h = side
    fg_w = int(round(crop.width * side / crop.height))
    fg = crop.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    canvas = bg.convert("RGBA")
    feather = max(14, int(fg_w * feather_frac))
    mask = Image.new("L", (fg_w, fg_h), 255)
    md = ImageDraw.Draw(mask)
    for i in range(feather):
        a = int(255 * (i / feather))
        md.line((i, 0, i, fg_h), fill=a)
        md.line((fg_w - 1 - i, 0, fg_w - 1 - i, fg_h), fill=a)
    canvas.paste(fg, ((side - fg_w) // 2, 0), mask)
    return canvas.convert("RGB")


def square(im: Image.Image, box: tuple[int, int, int, int]) -> Image.Image:
    crop = im.crop(box)
    if crop.width != crop.height:
        raise SystemExit(f"Crop must be square: {box} -> {crop.size}")
    return crop


def grade(im: Image.Image, *, contrast=1.035, color=1.04, brightness=1.025, sharpness=1.08) -> Image.Image:
    im = ImageEnhance.Contrast(im).enhance(contrast)
    im = ImageEnhance.Color(im).enhance(color)
    im = ImageEnhance.Brightness(im).enhance(brightness)
    im = ImageEnhance.Sharpness(im).enhance(sharpness)
    return im


def hex_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def blend(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def ring_gradient(accent: str, accent2: str, radius: int) -> Image.Image:
    """Diagonal soft-light gradient disc for the sticker ring."""
    c1, c2 = hex_rgb(accent2), hex_rgb(accent)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    t = np.clip(((xx - (C - radius)) + (yy - (C - radius))) / (4.0 * radius) + 0.12, 0, 1)
    t = t * t * (3 - 2 * t)
    arr = np.zeros((S, S, 4), dtype=np.float32)
    for k in range(3):
        arr[..., k] = c1[k] + (c2[k] - c1[k]) * t
    dist = np.sqrt((xx - C) ** 2 + (yy - C) ** 2)
    arr[..., 3] = np.clip(radius + 1 - dist, 0, 1) * 255
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")


def circle_mask(radius: int) -> Image.Image:
    mask = Image.new("L", (radius * 2, radius * 2), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, radius * 2 - 1, radius * 2 - 1), fill=255)
    return mask


def star(draw: ImageDraw.ImageDraw, cx: float, cy: float, r: float, color, rotate: float = 0.0) -> None:
    pts = []
    for k in range(8):
        angle = rotate + k * np.pi / 4
        rr = r if k % 2 == 0 else r * 0.34
        pts.append((cx + np.cos(angle) * rr, cy + np.sin(angle) * rr))
    draw.polygon(pts, fill=color)


def compose(photo: Image.Image, accent: str, accent2: str, fruit_type: str) -> Image.Image:
    canvas = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    # Soft double white edge + coloured ring with a small diagonal gradient.
    draw = ImageDraw.Draw(canvas)
    draw.ellipse((C - R_WHITE, C - R_WHITE, C + R_WHITE, C + R_WHITE), fill=(255, 253, 246, 255))
    ring = ring_gradient(accent, accent2, R_RING)
    canvas.alpha_composite(ring, (0, 0))

    # Subtle highlight on the upper-left of the ring.
    hi = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hi)
    hd.arc((C - R_RING + 9, C - R_RING + 9, C + R_RING - 9, C + R_RING - 9), 196, 302, fill=(255, 255, 255, 155), width=9)
    canvas.alpha_composite(hi)

    # White photo border and circular portrait.
    draw = ImageDraw.Draw(canvas)
    draw.ellipse((C - R_INNER_WHITE, C - R_INNER_WHITE, C + R_INNER_WHITE, C + R_INNER_WHITE), fill=(255, 252, 244, 255))
    size = R_PHOTO * 2
    pic = photo.resize((size, size), Image.Resampling.LANCZOS).convert("RGBA")
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    pic.putalpha(mask)
    canvas.alpha_composite(pic, (C - R_PHOTO, C - R_PHOTO))

    # Very gentle glossy top-left arc over the photo.
    gloss = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(gloss)
    gd.arc((C - R_PHOTO + 17, C - R_PHOTO + 17, C + R_PHOTO - 17, C + R_PHOTO - 17), 198, 292, fill=(255, 255, 255, 62), width=10)
    canvas.alpha_composite(gloss)

    # Decorative sparkles on the ring.
    draw = ImageDraw.Draw(canvas)
    star(draw, 160, 164, 30, (255, 255, 255, 236), rotate=0.25)
    star(draw, 890, 204, 20, (255, 255, 255, 210), rotate=0.4)
    draw.ellipse((126, 236, 144, 254), fill=(255, 255, 255, 190))
    draw.ellipse((890, 264, 902, 276), fill=(255, 255, 255, 180))

    # Fruit badge tucked over the lower-right ring.
    bx, by, br = 824, 828, 96
    draw = ImageDraw.Draw(canvas)
    draw.ellipse((bx - br - 6, by - br - 4, bx + br + 6, by + br + 8), fill=(70, 32, 12, 46))
    badge_grad = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    mask = np.clip(br + 1 - np.sqrt((xx - bx) ** 2 + (yy - by) ** 2), 0, 1)[..., None]
    c1, c2 = np.array(hex_rgb(accent2), np.float32), np.array(hex_rgb(accent), np.float32)
    t = np.clip(((xx - bx) + (yy - by)) / (4 * br) + 0.5, 0, 1)[..., None]
    rgb = c1 * (1 - t) + c2 * t
    badge_arr = np.dstack([rgb, mask * 255]).astype(np.uint8)
    badge_grad = Image.fromarray(badge_arr, "RGBA")
    canvas.alpha_composite(badge_grad)
    draw = ImageDraw.Draw(canvas)
    draw.ellipse((bx - br, by - br, bx + br, by + br), outline=(255, 252, 243, 255), width=15)

    fruit_path = FRUIT_DIR / f"{fruit_type}.png"
    fruit = Image.open(fruit_path).convert("RGBA")
    fruit_size = 146
    fruit = fruit.resize((fruit_size, fruit_size), Image.Resampling.LANCZOS)
    canvas.alpha_composite(fruit, (bx - fruit_size // 2, by - fruit_size // 2))

    # Downsample for crisp antialiased edges.
    return canvas.resize((512, 512), Image.Resampling.LANCZOS)


# Each entry: type id, photo look name, PDF page, crop recipe, grading, accent colours.
TILES = [
    dict(type="red_apple", name="软糯盼盼", page=4, recipe=("pad", (10, 170, 1190, 1800), 1630), accent="#ff6f7d", accent2="#ffd6a8",
         grade=dict(contrast=1.035, color=1.045, brightness=1.03, sharpness=1.08)),
    dict(type="banana", name="元气盼盼", page=9, recipe=("box", (0, 80, 1279, 1359)), accent="#f5b82e", accent2="#fff08e",
         grade=dict(contrast=1.04, color=1.045, brightness=1.035, sharpness=1.08)),
    dict(type="strawberry", name="莓莓盼盼", page=8, recipe=("pad", (0, 30, 810, 1060), 1040), accent="#ff5478", accent2="#ffd0d8",
         grade=dict(contrast=1.035, color=1.05, brightness=1.03, sharpness=1.08)),
    dict(type="tangerine", name="干饭盼盼", page=26, recipe=("pad", (280, 50, 1500, 1430), 1380), accent="#ff8f36", accent2="#ffe18a",
         grade=dict(contrast=1.05, color=1.06, brightness=1.06, sharpness=1.06)),
    dict(type="grapes", name="绿裙盼盼", page=20, recipe=("box", (150, 800, 1750, 2400)), accent="#9271ef", accent2="#e3d4ff",
         grade=dict(contrast=1.04, color=1.05, brightness=1.045, sharpness=1.08)),
    dict(type="peach", name="捧花盼盼", page=23, recipe=("box", (420, 620, 2320, 2520)), accent="#ff86a6", accent2="#ffe0d5",
         grade=dict(contrast=1.035, color=1.06, brightness=1.035, sharpness=1.08)),
    dict(type="watermelon", name="火锅盼盼", page=27, recipe=("box", (400, 120, 1750, 1470)), accent="#ff6672", accent2="#a8e379",
         grade=dict(contrast=1.05, color=1.06, brightness=1.09, sharpness=1.08)),
    dict(type="pineapple", name="围裙盼盼", page=16, recipe=("box", (1272, 1150, 3072, 2950)), accent="#ffad2e", accent2="#ffec95",
         grade=dict(contrast=1.04, color=1.05, brightness=1.04, sharpness=1.08)),
    dict(type="mango", name="自拍盼盼", page=15, recipe=("box", (200, 720, 1800, 2320)), accent="#ff8545", accent2="#ffe09b",
         grade=dict(contrast=1.035, color=1.045, brightness=1.025, sharpness=1.08)),
    dict(type="lemon", name="草帽盼盼", page=17, recipe=("box", (600, 800, 2820, 3020)), accent="#efc12c", accent2="#fff59a",
         grade=dict(contrast=1.035, color=1.05, brightness=1.045, sharpness=1.08)),
    dict(type="kiwi_fruit", name="嗦面盼盼", page=11, recipe=("box", (600, 150, 2100, 1650)), accent="#72cf54", accent2="#e8ffc0",
         grade=dict(contrast=1.04, color=1.05, brightness=1.04, sharpness=1.08)),
    dict(type="cherries", name="发带盼盼", page=7, recipe=("box", (0, 0, 1279, 1279)), accent="#ed4a76", accent2="#ffc4d7",
         grade=dict(contrast=1.035, color=1.05, brightness=1.045, sharpness=1.08)),
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", help="Raw user-supplied PDF (gitignored input; never committed)")
    parser.add_argument("--cache-only", action="store_true", help="Use already extracted pages in .tools/tiles-input/pages")
    args = parser.parse_args()
    if args.pdf:
        pdf = Path(args.pdf)
        if not pdf.exists():
            raise SystemExit(f"PDF not found: {pdf}")
        parse_pdf(pdf)
    elif not PAGE_CACHE.exists() and not args.cache_only:
        raise SystemExit("No extracted pages found. Pass --pdf or extract pages into .tools/tiles-input/pages first.")
    OUT.mkdir(parents=True, exist_ok=True)
    for item in TILES:
        raw = load_page(item["page"])
        kind = item["recipe"][0]
        if kind == "box":
            photo = square(raw, item["recipe"][1])
        else:
            _, box, side = item["recipe"]
            photo = padded(raw, box, side=side)
        photo = grade(photo, **item["grade"])
        tile = compose(photo, item["accent"], item["accent2"], item["type"])
        out = OUT / f"{item['type']}.webp"
        tile.save(out, "WEBP", quality=89, method=6)
        print(f"{item['type']}.webp  <- PDF p{item['page']:02d}  {item['name']}  {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
