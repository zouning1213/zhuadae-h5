"""Recolour the MIT-licensed Fluent swan into collectible goose variants.

The source art (public/assets/items/swan.png) is from Microsoft Fluent Emoji,
licensed under MIT. We keep the beak and eye intact and relight the body with a
new tint so every collectible goose shares the same glossy 3D look.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "public/assets/items/swan.png"
OUT = ROOT / "public/assets/geese"
OUT.mkdir(parents=True, exist_ok=True)

VARIANTS = {
    "snow": None,
    "guoguo": "#ff9a3e",
    "caicai": "#8bd45a",
    "chacha": "#ff8fbe",
    "dachu": "#ffd086",
    "fuqi": "#ff5f50",
    "yeshi": "#8a7cf5",
    "xingxing": "#ffd447",
    "mianhua": "#ffb4d4",
    "qishi": "#6fa8ff",
    "yuhang": "#6fdfd6",
    "huangjin": "#ffc928",
}


def hex_rgb(value: str):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def clamp(v: float) -> int:
    return max(0, min(255, int(round(v))))


def mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def recolor(image: Image.Image, tint_hex: str) -> Image.Image:
    tint = hex_rgb(tint_hex)
    out = Image.new("RGBA", image.size)
    src = image.load()
    dst = out.load()
    for y in range(image.height):
        for x in range(image.width):
            r, g, b, a = src[x, y]
            if a == 0:
                dst[x, y] = (r, g, b, a)
                continue
            # Keep the orange beak and the dark eye untouched.
            is_beak = r > b + 38 and r > 130 and g > 60
            is_eye = max(r, g, b) < 132 and a > 80
            if is_beak or is_eye:
                dst[x, y] = (r, g, b, a)
                continue
            lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
            shade = max(0.0, min(1.0, (lum - 0.62) / 0.36))
            base = tuple(c * (0.61 + 0.56 * shade) for c in tint)
            if shade > 0.78:
                hi = min(1.0, (shade - 0.78) / 0.24) * 0.58
                base = mix(base, (255, 255, 255), hi)
            # Keep a hint of the original lilac bounce light in the shadows.
            bounce = max(0.0, 1.0 - shade * 1.35) * 0.12
            base = mix(base, (b, r, 255), bounce)
            dst[x, y] = (clamp(base[0]), clamp(base[1]), clamp(base[2]), a)
    return out


def main():
    source = Image.open(SRC).convert("RGBA")
    for name, tint in VARIANTS.items():
        target = OUT / f"{name}.png"
        if tint is None:
            source.save(target)
        else:
            recolor(source, tint).save(target)
    print(f"Wrote {len(VARIANTS)} geese to {OUT}")


if __name__ == "__main__":
    main()
