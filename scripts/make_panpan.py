"""Process the seven user-supplied photos into twelve circular-ready Panpan skin portraits.

The raw source photos are intentionally NOT committed to the repository (privacy).
Place them in .tools/panpan-input/p01.jpg ... p07.jpg before re-running this script.
Outputs go to public/assets/panpan/*.webp and are committed as processed game assets.

Processing for the seven base looks:
  - face-centred square crop (removing UI overlays, screenshots bars and the AI watermark);
  - edge-safe blurred padding for tall phone selfies so the full face fits a circle;
  - gentle contrast / colour / sharpness balancing for cohesive in-game thumbnails.

The five star-achievement looks are supplemental derived artwork built from the same
photos: closer crops, colour grading, soft light overlays and different framing. They are
not new photos. Decorative frames / stickers are layered in the H5 UI as SVG.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / ".tools" / "panpan-input"
OUT = ROOT / "public" / "assets" / "panpan"
OUT.mkdir(parents=True, exist_ok=True)

SIZE = 720


def load(n):
    path = SRC / f"p{n:02d}.jpg"
    if not path.exists():
        raise SystemExit(f"Missing source photo: {path}")
    return Image.open(path).convert("RGB")


def grade(im, *, gains=(1, 1, 1), offset=(0, 0, 0), blend=None, mix=0.0,
          contrast=1.0, color=1.0, brightness=1.0, sharpness=1.08):
    arr = np.asarray(im).astype(np.float32)
    arr *= np.array(gains, dtype=np.float32)
    arr += np.array(offset, dtype=np.float32)
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    if blend is not None and mix > 0:
        im = Image.blend(im, Image.new("RGB", im.size, blend), mix)
    if contrast != 1.0:
        im = ImageEnhance.Contrast(im).enhance(contrast)
    if color != 1.0:
        im = ImageEnhance.Color(im).enhance(color)
    if brightness != 1.0:
        im = ImageEnhance.Brightness(im).enhance(brightness)
    if sharpness != 1.0:
        im = ImageEnhance.Sharpness(im).enhance(sharpness)
    return im


def soft_light(im, center=(0.25, 0.18), radius=0.75, color=(255, 228, 150), strength=0.32):
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx / w - center[0]) / radius
    ny = (yy / h - center[1]) / radius
    light = np.clip(1.0 - np.sqrt(nx * nx + ny * ny), 0, 1) ** 2 * strength
    base = np.asarray(im).astype(np.float32)
    tint = np.array(color, dtype=np.float32)
    # Screen-like blend of a soft coloured light.
    glow = (255 - (255 - base) * (255 - tint) / 255.0)
    out = base * (1 - light[..., None]) + glow * light[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def cover(im, size):
    w, h = im.size
    scale = max(size / w, size / h)
    nw, nh = int(round(w * scale)), int(round(h * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    left, top = (nw - size) // 2, (nh - size) // 2
    return resized.crop((left, top, left + size, top + size))


def square(im, box):
    x0, y0, x1, y1 = box
    crop = im.crop(box)
    assert crop.width == crop.height, f"expected square, got {crop.size}"
    return crop.resize((SIZE, SIZE), Image.Resampling.LANCZOS)


def padded(im, box, *, side, blur=42, dim=0.82, feather_frac=0.09):
    """Fit a tall crop into a square with soft, blurred edge extension."""
    crop = im.crop(box)
    bg = cover(crop, side).filter(ImageFilter.GaussianBlur(blur))
    bg = ImageEnhance.Brightness(bg).enhance(dim)
    bg = ImageEnhance.Color(bg).enhance(0.88)
    fg_h = side
    fg_w = int(round(crop.width * side / crop.height))
    fg = crop.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
    canvas = bg.convert("RGBA")
    feather = max(12, int(fg_w * feather_frac))
    mask = Image.new("L", (fg_w, fg_h), 255)
    md = ImageDraw.Draw(mask)
    for i in range(feather):
        a = int(255 * (i / feather))
        md.line((i, 0, i, fg_h), fill=a)
        md.line((fg_w - 1 - i, 0, fg_w - 1 - i, fg_h), fill=a)
    left = (side - fg_w) // 2
    canvas.paste(fg, (left, 0), mask)
    # Very gentle bottom shade helps the circular frame feel grounded.
    arr = np.asarray(canvas.convert("RGB")).astype(np.float32)
    yy = np.linspace(0, 1, side, dtype=np.float32)[:, None, None]
    shade = 1.0 - 0.12 * np.clip((yy - 0.72) / 0.28, 0, 1)
    arr = np.clip(arr * shade, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, "RGB").resize((SIZE, SIZE), Image.Resampling.LANCZOS)


def save(name, im):
    path = OUT / f"{name}.webp"
    im.save(path, "WEBP", quality=88, method=6)
    print(f"{name}.webp {im.size} {path.stat().st_size // 1024} KB")


def main():
    p = {i: load(i) for i in range(1, 8)}

    # ── Seven base looks (one per supplied photo) ───────────────────────────
    # p04: lavender ruffle blouse + peace sign  → starter look
    save("snow", grade(square(p[4], (0, 55, 1024, 1079)),
                       contrast=1.035, color=1.045, brightness=1.03, sharpness=1.1))

    # p03: cherry-print illustration              → orchard reward
    im = grade(square(p[3], (70, 0, 1210, 1140)),
               contrast=1.025, color=1.035, brightness=1.015, sharpness=1.12)
    save("guoguo", im)

    # p02: green embroidered collar outdoors      → veggie reward
    save("caicai", grade(square(p[2], (0, 30, 1280, 1310)),
                         contrast=1.04, color=1.05, brightness=1.025, sharpness=1.1))

    # p05: cream blouse (tall screenshot, dark bar removed) → afternoon-tea reward
    im = padded(p[5], (0, 55, 960, 1435), side=1380, blur=46, dim=0.84)
    save("chacha", grade(im, contrast=1.025, color=1.04, brightness=1.035, sharpness=1.08))

    # p01: purple neon concert selfie             → late-night diner reward
    im = grade(square(p[1], (62, 300, 962, 1200)),
               gains=(1.01, 0.995, 1.035), contrast=1.035, color=1.06, brightness=1.05, sharpness=1.08)
    save("dachu", im)

    # p06: blue fluffy coat close-up (UI dots removed) → festive reward
    im = padded(p[6], (45, 40, 950, 1400), side=1360, blur=44, dim=0.86)
    save("fuqi", grade(im, contrast=1.04, color=1.06, brightness=1.025, sharpness=1.06))

    # p07: round glasses close-up (bar/glare/dot removed) → night-market reward
    im = padded(p[7], (70, 760, 1130, 2200), side=1440, blur=48, dim=0.86, feather_frac=0.08)
    save("yeshi", grade(im, contrast=1.045, color=1.045, brightness=1.035, sharpness=1.1))

    # ── Supplemental achievement looks, derived from the same seven photos ──
    # 4★ 星星盼盼 ← p04 closer crop with warm golden light
    im = square(p[4], (60, 70, 900, 910))
    im = grade(im, gains=(1.075, 1.02, 0.92), contrast=1.05, color=1.08, brightness=1.03, sharpness=1.1)
    im = soft_light(im, center=(0.24, 0.16), radius=0.8, color=(255, 223, 132), strength=0.36)
    save("xingxing", im)

    # 8★ 棉花糖盼盼 ← p05 tighter crop with dreamy pastel-pink grade
    im = padded(p[5], (75, 260, 885, 1370), side=1180, blur=48, dim=0.94)
    im = grade(im, gains=(1.045, 1.0, 1.025), blend=(255, 228, 241), mix=0.16,
               contrast=0.94, color=0.96, brightness=1.06, sharpness=1.02)
    im = soft_light(im, center=(0.28, 0.2), radius=0.85, color=(255, 196, 224), strength=0.3)
    save("mianhua", im)

    # 12★ 骑士盼盼 ← p07 with cool steel-blue grade + vignette
    im = padded(p[7], (90, 880, 1120, 2240), side=1360, blur=46, dim=0.74, feather_frac=0.08)
    im = grade(im, gains=(0.92, 0.975, 1.085), contrast=1.085, color=0.84, brightness=0.975, sharpness=1.12)
    save("qishi", im)

    # 18★ 宇航盼盼 ← p06 closer crop with deep space-blue grade
    im = padded(p[6], (65, 100, 950, 1370), side=1270, blur=46, dim=0.72)
    im = grade(im, gains=(0.86, 0.925, 1.145), blend=(115, 158, 255), mix=0.08,
               contrast=1.075, color=0.94, brightness=0.97, sharpness=1.08)
    save("yuhang", im)

    # 24★ 黄金盼盼 ← p01 tighter face crop with warm gold grade
    im = square(p[1], (140, 350, 900, 1110))
    im = grade(im, gains=(1.12, 1.045, 0.865), contrast=1.06, color=1.06, brightness=1.045, sharpness=1.08)
    im = soft_light(im, center=(0.25, 0.2), radius=0.82, color=(255, 214, 112), strength=0.42)
    save("huangjin", im)


if __name__ == "__main__":
    main()
