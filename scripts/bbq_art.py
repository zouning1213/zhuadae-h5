"""Original vector artwork for the 烧烤 × 油焖大虾 tile theme.

Every dish is drawn in code as a 512×512 SVG sticker: no stock photos and no
third-party image assets. The generator writes public/assets/bbq/<item-id>.svg
for all 68 item definitions. The original item ids stay stable for the engine;
display names, art and accessibility labels use the theme dishes.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "assets" / "bbq"
INK = "#55250f"

# ---------------------------------------------------------------------------
# Palette definitions (gradients are embedded in every standalone SVG)
# ---------------------------------------------------------------------------
GRADIENTS: dict[str, tuple[str, str, str]] = {
    "gWood": ("#F6D08C", "#D79A50", "#9A5E24"),
    "gWoodLight": ("#FFE1AA", "#E3AD68", "#BB7B39"),
    "gWoodDark": ("#BB7838", "#874D20", "#532B10"),
    "gMeat": ("#F9BC64", "#C56E2D", "#833914"),
    "gMeatDeep": ("#C7733A", "#85401C", "#491C0A"),
    "gMeatRed": ("#F37D45", "#B63A1E", "#6C1B10"),
    "gGold": ("#FFF2AE", "#FFD05A", "#D98622"),
    "gGoldDeep": ("#FAC354", "#DF8A26", "#9D4A15"),
    "gMushroom": ("#C9925B", "#8B552C", "#563017"),
    "gCream": ("#FFF9E6", "#FFE8B7", "#E5BA76"),
    "gWhite": ("#FFFFFF", "#FFF8E8", "#E1CDAE"),
    "gGreen": ("#C0E96A", "#77BF3F", "#3A7D24"),
    "gGreenDeep": ("#7FC34A", "#4B8E2B", "#27551A"),
    "gPurple": ("#C29BF4", "#8552CD", "#48216D"),
    "gPurpleDeep": ("#8954C7", "#522582", "#2B113D"),
    "gRed": ("#FF9363", "#E94D2A", "#9F1C12"),
    "gRedDeep": ("#DB4A2D", "#A92115", "#67140F"),
    "gPrawn": ("#FFC17A", "#F66B2E", "#B82C16"),
    "gPrawnDeep": ("#F88845", "#D13B1B", "#801910"),
    "gPrawnTail": ("#FF8D66", "#DF351F", "#9A170E"),
    "gPrawnLight": ("#FFEAC2", "#FFB581", "#E36B4E"),
    "gShell": ("#F8ECDB", "#DFCBAA", "#AD8B66"),
    "gShellStriped": ("#B6A4AA", "#776573", "#4C3C49"),
    "gShellDark": ("#6E5A68", "#423440", "#241B23"),
    "gSauceDark": ("#A65220", "#682C0E", "#2D1106"),
    "gSauceRed": ("#F56832", "#B72B17", "#66140B"),
    "gSauceGold": ("#FFE27B", "#F0A63B", "#AF6220"),
    "gSauceOrange": ("#FFB758", "#E26122", "#982F11"),
    "gOil": ("#FFD75D", "#E99323", "#A24F17"),
    "gPlate": ("#FFFFFF", "#FFF9EC", "#E8DBC3"),
    "gPlateCool": ("#F8FEFF", "#D9EEF4", "#AEC8D0"),
    "gPlateBlue": ("#F1FAFF", "#C9E4F0", "#8FB2CB"),
    "gPlateDark": ("#55565C", "#2C2A2F", "#141216"),
    "gFoil": ("#F4F7F8", "#C8D1D7", "#8C989F"),
    "gRice": ("#FFFCEB", "#F6E4B8", "#D3B77A"),
    "gEgg": ("#FFF2A8", "#FFD35B", "#E69B2D"),
    "gTomato": ("#FF805F", "#D83C22", "#941D13"),
    "gPinkShrimp": ("#FFD0BF", "#F99786", "#DB6254"),
    "gBroccoli": ("#AFE668", "#66B539", "#2F7023"),
    "gNoodle": ("#FFD287", "#D38A3B", "#8C4A1C"),
    "gGlassNoodle": ("#FFF1D2", "#E8D0A1", "#C4A26A"),
    "gTofu": ("#FFF8D9", "#F6DFAD", "#D8AE6D"),
    "gBlack": ("#3F3835", "#211B18", "#110D0C"),
    "gFish": ("#D3E4EE", "#8EADC4", "#4D6785"),
    "gFishGrill": ("#F6D794", "#CC9858", "#8D5B30"),
    "gFishSmall": ("#FFE3A3", "#E5AB58", "#A46B33"),
    "gSweetPotato": ("#DB83BA", "#A53E78", "#642247"),
    "gToasted": ("#FFE1A2", "#DA9950", "#9A5C2D"),
}


def defs(extra: str = "") -> str:
    parts = ["<defs>"]
    for gid, (a, b, c) in GRADIENTS.items():
        parts.append(
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/>'
            f'<stop offset="1" stop-color="{c}"/></linearGradient>'
        )
    parts.append(
        '<radialGradient id="gGloss" cx=".32" cy=".25" r=".8">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".55"/>'
        '<stop offset=".55" stop-color="#fff" stop-opacity=".14"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="13"/></filter>'
        '<filter id="blur6" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="6"/></filter>'
        '<filter id="blur3" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="2.6"/></filter>'
    )
    parts.append(extra)
    parts.append("</defs>")
    return "".join(parts)


# ---------------------------------------------------------------------------
# Tiny SVG primitives / shared garnish
# ---------------------------------------------------------------------------
def ell(cx, cy, rx, ry, fill, stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"{st} {extra}/>'


def circ(cx, cy, r, fill, stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"{st} {extra}/>'


def rect(x, y, w, h, rx, fill, stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st} {extra}/>'


def path(d, fill="none", stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{st} stroke-linejoin="round" stroke-linecap="round" {extra}/>'


def line(x1, y1, x2, y2, stroke, sw, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'


def g(content, x=0, y=0, rot=0, sx=1, sy=None):
    scale = f" scale({sx} {sx if sy is None else sy})" if (sx != 1 or sy is not None) else ""
    return f'<g transform="translate({x} {y}) rotate({rot}){scale}">{content}</g>'


def shadow(cx=256, cy=466, rx=178, ry=25, opacity=0.26):
    return ell(cx, cy, rx, ry, "#35170a", None, 0, f'opacity="{opacity}" filter="url(#blur)"')


def sesame(x, y, rot=0, scale=1, color="#FFF1C8"):
    return g(ell(0, 0, 5.5, 3.2, color, "#7A4819", 1.2), x, y, rot, scale)


def seeds(points, color="#FFF1C8", scale=1):
    return "".join(sesame(x, y, rot, scale, color) for x, y, rot in points)


def scallion(x, y, r=10, rot=0, color="#83C448"):
    return g(
        ell(0, 0, r, r * 0.68, "#2F7A27", INK, 2.5)
        + ell(0, 0, r * 0.54, r * 0.32, color, "#D2F28B", 1.5),
        x, y, rot,
    )


def scallions(points, color="#83C448"):
    return "".join(scallion(x, y, r, rot, color) for x, y, r, rot in points)


def chili(x, y, length=55, rot=0, color="#E74721", scale=1):
    L = length / 2
    body = path(
        f"M {-L} 3 C {-L * .5} {-L * .4} {L * .45} {-L * .46} {L} {-L * .15} "
        f"C {L * .62} {L * .35} {-L * .2} {L * .38} {-L} 3 Z",
        color, INK, 3.5 * scale,
    )
    body += path(f"M {L} {-L * .15} Q {L + 9 * scale} {-L * .35} {L + 17 * scale} {-L * .5}",
                 "none", "#4F7F2C", 7 * scale)
    body += path(f"M {-L * .65} {-L * .08} Q {-L * .1} {-L * .22} {L * .35} {-L * .15}",
                 "none", "#FFB07A", 4 * scale, 'opacity=".5"')
    return g(body, x, y, rot, scale)


def garlic(x, y, r=8, rot=0):
    return g(
        ell(0, 0, r, r * 0.72, "#FFE7A2", "#B77728", 2.5)
        + ell(-r * .2, -r * .15, r * .35, r * .25, "#FFF9DB", None, 0, 'opacity=".8"'),
        x, y, rot,
    )


def garlic_bits(points, rmin=5, rmax=9):
    out = []
    for i, (x, y) in enumerate(points):
        out.append(garlic(x, y, rmin + (i * 3 % (rmax - rmin + 1)), (i * 37) % 120 - 60))
    return "".join(out)


def specks(points, color="#5A2A12", rx=4, ry=3, op=0.75):
    return "".join(
        ell(x, y, rx, ry, color, None, 0, f'opacity="{op}" transform="rotate({rot} {x} {y})"')
        for x, y, rot in points
    )


def steam(x, y, s=1, color="#FFFFFF", op=0.65):
    p = (
        "M 0 0 C -22 -30 -5 -44 -13 -70 C -20 -92 7 -104 -1 -132 "
        "C 24 -104 5 -80 16 -56 C 31 -28 11 -10 15 0 Z"
    )
    return g(path(p, color, None, 0, f'opacity="{op}"'), x, y, 0, s)


def steam_group(s=1, ys=(345,), xs=(190, 320), op=0.55):
    return "".join(steam(x, y, s, "#fff", op) for x, y in zip(xs, ys))


def wood_stick(x1, y1, x2, y2, w=16):
    out = line(x1 + 3, y1 + 6, x2 + 3, y2 + 6, "#5B3415", w + 3, 'opacity=".25"')
    out += line(x1, y1, x2, y2, "#A56A32", w)
    out += line(x1, y1, x2, y2, "#E2B06B", w * 0.58)
    return out


def grill_marks(x, y, w=68, h=7, rot=-35, n=2, gap=18, color="#3B170B", op=0.5):
    s = ""
    for i in range(n):
        s += rect(-w / 2, -h / 2 + i * gap, w, h, h / 2, color, None, 0, f'opacity="{op}"')
    return g(s, x, y, rot)


def highlight(x, y, rx, ry, rot=0, op=0.55):
    return g(ell(0, 0, rx, ry, "#FFFFFF", None, 0, f'opacity="{op}"'), x, y, rot)


def plate(cx=256, cy=374, rx=216, ry=132, grad="gPlate", rim="#FFFEF8", ring=True, inner=None):
    out = ell(cx, cy + 12, rx, ry, "#32170a", None, 0, 'opacity=".22"')
    out += ell(cx, cy, rx, ry, f"url(#{grad})", "#A7714C", 6)
    out += ell(cx, cy - 8, rx - 20, ry - 17, rim, None, 0, 'opacity=".6"')
    if ring:
        out += ell(cx, cy - 3, rx - 46, ry - 35, "none", "#DBB893", 4, 'opacity=".75"')
    if inner:
        out += ell(cx, cy, rx - 58, ry - 42, f"url(#{inner})")
    return out


def bowl(cx=256, cy=290, rx=176, ry=48, body="#EEE3D1", grad=None, rim="#FFFFFF", broth=None):
    """A round ceramic bowl seen slightly from above (rim centre 290, body depth ~165)."""
    out = ell(cx, cy + 136, rx * 0.9, 24, "#34180a", None, 0, 'opacity=".25" filter="url(#blur)"')
    fill = f"url(#{grad})" if grad else body
    out += path(
        f"M {cx - rx} {cy} C {cx - rx + 8} {cy + 122} {cx - rx * .55} {cy + 174} {cx} {cy + 176} "
        f"C {cx + rx * .55} {cy + 174} {cx + rx - 8} {cy + 122} {cx + rx} {cy} Z",
        fill, "#9A6644", 6,
    )
    out += ell(cx, cy, rx, ry, rim, "#A36C45", 6)
    if broth:
        out += ell(cx, cy, rx - 16, ry - 12, broth, "#7D4B29", 3)
    else:
        out += ell(cx, cy + 2, rx - 18, ry - 13, "#F5E9D6")
    out += path(f"M {cx - rx * .85} {cy + 70} Q {cx - rx * .5} {cy + 120} {cx - rx * .2} {cy + 144}",
                "none", "#FFFFFF", 6, 'opacity=".35"')
    # decorative blue strokes along rim
    out += path(f"M {cx - rx + 18} {cy + 15} Q {cx} {cy + 48} {cx + rx - 18} {cy + 15}", "none", "#7CAFC5", 5, 'opacity=".7"')
    return out


# ---------------------------------------------------------------------------
# BBQ templates
# ---------------------------------------------------------------------------
def wing(variant: str) -> str:
    """Two glazed chicken wings."""
    colors = {
        "honey": ("gGold", "#9B4815"),
        "orleans": ("gMeatRed", "#7A2112"),
        "spicy": ("gRed", "#7D1A12"),
    }
    grad, ink = colors[variant]
    back_wing = path(
        "M -150 -10 C -148 -86 -82 -128 -18 -108 C 28 -92 38 -45 20 -2 "
        "C 56 -46 104 -55 143 -22 C 182 14 167 79 120 103 C 79 122 32 105 0 80 "
        "C -37 118 -106 121 -146 87 C -164 69 -163 27 -150 -10 Z",
        f"url(#{grad})", ink, 7,
    )
    back_wing += highlight(-82, -65, 56, 21, -12, 0.38)
    back_wing += highlight(-106, 49, 42, 15, 22, 0.2)
    # wingette grooves and char
    back_wing += path("M 35 2 Q 80 -22 128 4", "none", ink, 4, 'opacity=".45"')
    back_wing += path("M 32 24 Q 85 4 134 30", "none", ink, 4, 'opacity=".3"')
    back_wing += path("M -102 -32 Q -66 -54 -25 -36", "none", "#FFF1C5", 8, 'opacity=".5"')
    back_wing += path("M -111 38 Q -70 64 -25 48", "none", "#FFF1C5", 7, 'opacity=".35"')
    # bone knob
    back_wing += ell(-144, 69, 22, 27, "url(#gCream)", ink, 5)
    back_wing += ell(-151, 62, 8, 10, "#fff", None, 0, 'opacity=".55"')
    # sesame + scallion
    back_wing += seeds([(-78, 16, 20), (-32, 15, -20), (-95, 80, 35), (-52, 92, -30), (67, 27, 25)])
    if variant == "spicy":
        back_wing += chili(-120, -72, 62, -20) + chili(46, 94, 55, 15) + chili(98, -44, 44, -35)
        back_wing += specks([(-40, -36, 0), (45, 59, 0), (85, -12, 0), (-98, 10, 0), (10, 30, 0)], "#FFD057", 3.5, 2.2, 0.9)
    elif variant == "orleans":
        back_wing += specks([(-56, -32, 20), (-12, 28, 0), (75, 46, 0), (-99, 33, 15)], "#CF5A20", 8, 4, 0.45)
        back_wing += specks([(-30, -45, 0), (22, 41, 0), (108, 46, 0), (-116, 73, 0)], "#5B2812", 3.5, 2.3, 0.75)
    else:
        back_wing += specks([(-65, -30, 0), (-35, 27, 0), (52, 65, 0), (101, 20, 0), (-103, 62, 0)], "#FFF2C2", 4, 2.4, 0.9)
    # second wing behind, slightly smaller
    mini = path(
        "M -130 -20 C -118 -81 -68 -104 -21 -89 C 17 -78 25 -42 17 -4 "
        "C 45 -28 83 -32 110 -8 C 141 19 129 66 93 81 C 62 94 28 79 0 57 "
        "C -28 84 -82 91 -112 65 C -128 50 -134 14 -130 -20 Z",
        f"url(#{grad})", ink, 7,
    )
    mini += highlight(-56, -52, 44, 16, -10, 0.32)
    mini += path("M 29 -3 Q 68 -15 104 11", "none", ink, 4, 'opacity=".35"')
    mini += path("M -86 -29 Q -52 -44 -23 -31", "none", "#FFF3CF", 6, 'opacity=".4"')
    mini += ell(-112, 42, 17, 22, "url(#gCream)", ink, 4)
    body = shadow(256, 455, 170, 25) + g(mini, 356, 204, 26, 0.78) + g(back_wing, 244, 280, -5, 1.02)
    return body


def _skewer_base(rotation=-38):
    return g(wood_stick(-225, 20, 215, -8, 18) + path("M 197 -10 L 229 -15 L 223 1 Z", "#A56A32", INK, 4), 256, 270, rotation)


def skewer(kind: str) -> str:
    """A single diagonal skewer with five pieces, drawn in local axis coordinates."""
    rot = -38
    # local x axis runs along the skewer (-228 .. 232)
    xs = [-152, -78, -4, 70, 144]
    pieces = []
    if kind == "lamb":
        for i, x in enumerate(xs):
            if i in (1, 3):
                pieces.append(g(rect(-24, -31, 48, 62, 15, "url(#gGreen)", INK, 5), x, 0, 0))
                pieces.append(g(rect(-15, -20, 30, 41, 10, "url(#gRed)", None, 0, 'opacity=".9"'), x, 0, 0))
            else:
                chunk = rect(-39, -36, 78, 72, 20, "url(#gMeatDeep)", INK, 6)
                chunk += highlight(-14, -18, 25, 11, -10, 0.27)
                chunk += grill_marks(0, 0, 55, 7, -32, 2, 18, "#2A1007", 0.5)
                chunk += specks([(-19, 20, 25), (15, -19, -20), (-4, -3, 0), (20, 19, 0), (-22, -15, 0)], "#F4BE42", 4.2, 2.7, 0.9)
                pieces.append(g(chunk, x, 0, 0))
    elif kind == "lamb_willow":
        for i, x in enumerate([-160, -55, 55, 156]):
            chunk = rect(-45, -42, 90, 84, 22, "url(#gMeatRed)", INK, 6)
            chunk += highlight(-18, -22, 27, 13, -10, 0.3)
            chunk += path("M -28 14 Q 0 30 28 12", "none", "#6A200C", 6, 'opacity=".5"')
            chunk += specks([(-22, 8, 20), (2, -20, -20), (20, 18, 20), (-6, 21, 10), (25, -11, 0)], "#FFE1A0", 4, 2.4, 0.9)
            if i in (1, 2):
                chunk += chili(12, 17, 40, 15)
            pieces.append(g(chunk, x, 0, 5 if i % 2 else -5))
        # red willow branch tint
        return shadow(256, 460, 170, 22) + g(
            line(-235, 24, 235, -8, "#7E3A25", 20) + line(-232, 20, 226, -11, "#D38154", 10)
            + "".join(pieces), 256, 270, rot
        )
    elif kind == "beef":
        for i, x in enumerate(xs):
            if i in (1, 3):
                pieces.append(g(rect(-23, -29, 46, 58, 12, "url(#gGreen)", INK, 5) + rect(-14, -18, 28, 36, 8, "url(#gCream)", None, 0, 'opacity=".7"'), x, 0, 0))
            else:
                chunk = rect(-40, -35, 80, 70, 18, "url(#gMeatDeep)", INK, 6)
                chunk += highlight(-13, -17, 26, 11, -10, 0.2)
                chunk += specks([(-22, 15, 0), (2, -12, 0), (21, 12, 0), (-7, 22, 0), (25, -17, 0), (-26, -12, 0)], "#19110E", 5, 3.5, 0.9)
                chunk += specks([(-4, 2, 0), (10, 21, 0), (-20, -2, 0)], "#EAC77F", 3, 2, 0.75)
                pieces.append(g(chunk, x, 0, 0))
    elif kind == "porkbelly":
        for i, x in enumerate(xs):
            chunk = rect(-41, -33, 82, 66, 16, "url(#gMeat)", INK, 6)
            # fat / lean layers
            chunk += rect(-41, -20, 82, 14, 6, "#FFDCA6", None, 0, 'opacity=".88"')
            chunk += rect(-41, 3, 82, 15, 6, "#FFE6BA", None, 0, 'opacity=".82"')
            chunk += path("M -35 -8 Q -4 -1 36 -8", "none", "#B97537", 4, 'opacity=".45"')
            chunk += highlight(-15, -24, 21, 7, -8, 0.38)
            chunk += specks([(-20, -2, 0), (7, 10, 0), (22, -15, 0), (-4, -12, 0), (-27, 20, 0)], "#A45220", 3.5, 2.2, 0.65)
            pieces.append(g(chunk, x, 0, 0))
    elif kind == "gizzard":
        for i, x in enumerate(xs):
            piece = path(
                "M -42 12 C -46 -24 -20 -42 10 -38 C 42 -34 48 -3 36 23 C 24 48 -8 49 -28 35 C -38 29 -42 23 -42 12 Z",
                "url(#gMeatRed)", INK, 6,
            )
            piece += highlight(-12, -16, 22, 10, -12, 0.32)
            piece += path("M -26 4 Q 0 -14 24 5", "none", "#5D1A0C", 5, 'opacity=".5"')
            piece += specks([(-15, 14, 0), (12, 19, 0), (20, -12, 0)], "#FFE0A0", 3, 2, 0.85)
            pieces.append(g(piece, x, 0, 8 if i % 2 else -8))
        # add a few green pepper pieces between
    elif kind == "cartilage":
        for i, x in enumerate(xs):
            piece = path(
                "M -40 8 C -38 -26 -16 -38 5 -33 C 16 -44 38 -30 42 -6 C 48 18 29 40 6 35 C -12 45 -38 30 -40 8 Z",
                "url(#gGold)", INK, 6,
            )
            piece += path("M -20 -10 Q -3 -22 13 -11 Q 28 1 10 16 Q -8 25 -22 11 Z", "#FFF0BA", None, 0, 'opacity=".8"')
            piece += path("M -30 20 Q -10 31 22 18", "none", "#B56D27", 4, 'opacity=".45"')
            piece += specks([(-17, -10, 0), (13, 2, 0), (20, 23, 0), (-23, 12, 0)], "#8B451B", 3, 2, 0.65)
            pieces.append(g(piece, x, 0, 15 if i % 2 else -12))
    elif kind == "gluten":
        for i, x in enumerate(xs):
            spiral = path(
                "M -42 32 C -58 4 -36 -28 -8 -38 C 16 -48 42 -34 46 -11 "
                "C 52 14 27 41 -2 36 C -24 33 -35 9 -19 -8 C -7 -20 18 -17 21 0",
                "none", INK, 16,
            )
            spiral += path(
                "M -42 32 C -58 4 -36 -28 -8 -38 C 16 -48 42 -34 46 -11 "
                "C 52 14 27 41 -2 36 C -24 33 -35 9 -19 -8 C -7 -20 18 -17 21 0",
                "none", "url(#gGold)", 9,
            )
            spiral += path("M -36 -10 Q -16 -32 10 -31", "none", "#FFF6C4", 4, 'opacity=".6"')
            spiral += specks([(-20, 14, 0), (23, 18, 0), (12, -15, 0)], "#C65322", 4, 2, 0.75)
            pieces.append(g(spiral, x, 0, 0))
    elif kind == "potato":
        for i, x in enumerate(xs):
            slice_ = path(
                "M -38 -21 C -48 -31 -27 -43 -4 -40 C 22 -43 43 -32 38 -15 "
                "C 53 2 36 34 6 39 C -22 45 -48 30 -36 5 C -46 -3 -46 -12 -38 -21 Z",
                "url(#gGold)", INK, 6,
            )
            slice_ += ell(0, 0, 26, 19, "#FFE08A", None, 0, 'opacity=".65"')
            slice_ += grill_marks(0, 0, 42, 6, 25, 2, 17, "#9B4F19", 0.5)
            slice_ += specks([(-12, -15, 0), (16, 12, 0), (-17, 18, 0), (5, 23, 0)], "#D85320", 3, 2, 0.8)
            slice_ += specks([(-11, -2, 0), (3, 0, 0), (13, 20, 0), (-2, -18, 0)], "#45A042", 2.4, 1.6, 0.85)
            pieces.append(g(slice_, x, 0, 7 if i % 2 else -5))
    elif kind == "mushroom":
        for i, x in enumerate(xs):
            tree = ell(-32, 8, 22, 30, "url(#gCream)", INK, 5)
            cap = path(
                "M -46 -7 C -46 -39 -22 -48 0 -46 C 24 -48 46 -35 47 -7 C 44 17 22 25 0 24 C -22 25 -45 16 -46 -7 Z",
                "url(#gMushroom)", INK, 6,
            )
            cap += path("M -8 -38 L -4 12 M 0 -39 L 8 12 M -30 -17 L 24 -22 M -24 8 L 28 3", "none", "#4D2915", 5, 'opacity=".6"')
            cap += highlight(-22, -26, 14, 7, -25, 0.35)
            cap += specks([(-17, 12, 0), (21, 7, 0), (4, 15, 0)], "#FFE2A2", 3, 2, 0.75)
            pieces.append(g(tree + cap, x, 0, 5 if i % 2 else -6))
    elif kind == "ricecake":
        for i, x in enumerate(xs):
            block = rect(-40, -31, 80, 62, 18, "url(#gWhite)", INK, 6)
            block += path("M -28 -17 Q 0 -27 28 -15", "none", "#FFFFFF", 6, 'opacity=".85"')
            block += ell(-8, 12, 17, 12, "#E7A652", None, 0, 'opacity=".55"')
            block += ell(12, 7, 12, 9, "#C98137", None, 0, 'opacity=".45"')
            block += specks([(-22, -9, 0), (21, 14, 0), (2, -10, 0)], "#8F4A20", 3, 2, 0.45)
            pieces.append(g(block, x, 0, 0))
    elif kind == "tofu":
        for i, x in enumerate(xs):
            block = rect(-36, -35, 72, 70, 12, "url(#gTofu)", INK, 6)
            block += rect(-30, -29, 60, 58, 9, "none", "#B58A51", 3, 'opacity=".55"')
            block += grill_marks(0, 0, 52, 5, 0, 2, 16, "#9D5B26", 0.6)
            block += path("M -22 11 Q -2 19 22 5", "none", "#A55E27", 4, 'opacity=".55"')
            block += specks([(-15, -16, 0), (17, 19, 0), (0, 24, 0), (22, -17, 0)], "#A44E20", 3, 2, 0.8)
            block += specks([(-20, 17, 0), (-3, -9, 0), (12, 8, 0)], "#4D9D40", 2.5, 1.7, 0.85)
            pieces.append(g(block, x, 0, -5 if i % 2 else 6))
    elif kind == "mantou":
        # thick toast-style mantou slices
        for i, x in enumerate(xs):
            slice_ = rect(-41, -34, 82, 68, 22, "url(#gGold)", INK, 6)
            slice_ += rect(-30, -23, 60, 46, 15, "#FFF0BC", None, 0, 'opacity=".55"')
            slice_ += ellipse_spot(-10, 12, 22, 13, "#C77B2E", 0.45)
            slice_ += ellipse_spot(15, -8, 18, 11, "#A75E21", 0.4)
            slice_ += specks([(-23, -15, 0), (20, 16, 0), (-3, 5, 0)], "#8B4A20", 3, 2, 0.5)
            pieces.append(g(slice_, x, 0, 4 if i % 2 else -4))
    else:
        raise KeyError(kind)

    # put green pepper pieces between some skewer kinds
    between = ""
    if kind in ("lamb", "porkbelly", "beef", "cartilage", "tofu", "ricecake"):
        between = g(rect(-14, -20, 28, 40, 10, "url(#gGreen)", INK, 4) + rect(-7, -12, 14, 24, 6, "url(#gGold)", None, 0, 'opacity=".65"'), -116, -2, 16)
    body = shadow(256, 458, 170, 23) + g(
        wood_stick(-245, 14, 232, -10, 17)
        + g(rect(-20, -13, 46, 26, 11, "#FFF4DF", INK, 5), 238, -10, -40)
        + between + "".join(pieces),
        256, 270, rot,
    )
    # scatter garnish on canvas
    body += specks([(147, 408, 0), (339, 430, 0), (369, 389, 0), (104, 372, 0)], "#E9AA53", 4, 3, 0.65)
    return body


def ellipse_spot(cx, cy, rx, ry, color, op):
    return ell(cx, cy, rx, ry, color, None, 0, f'opacity="{op}"')


# ---------------------------------------------------------------------------
# Dish catalogue: original item id -> (display name, art function, variant)
# ---------------------------------------------------------------------------
DISHES: dict[str, tuple[str, str, str]] = {
    # 果园篇
    "red_apple": ("蜜汁烤鸡翅", "wing", "honey"),
    "banana": ("红焖大虾", "plate", "red"),
    "strawberry": ("孜然羊肉串", "skewer", "lamb"),
    "tangerine": ("蒜蓉烤茄子", "eggplant", ""),
    "grapes": ("炭烤五花肉串", "skewer", "porkbelly"),
    "peach": ("香辣大虾", "plate", "spicy"),
    "watermelon": ("奥尔良烤翅", "wing", "orleans"),
    "pineapple": ("蒜蓉开背虾", "butterfly", "garlic"),
    "mango": ("黄金虾球", "balls", "golden"),
    "lemon": ("椒盐大虾", "plate", "saltpepper"),
    "kiwi_fruit": ("黑椒牛肉串", "skewer", "beef"),
    "cherries": ("十三香小龙虾", "crawfish", "thirteen"),
    # 菜园篇
    "carrot": ("烤玉米", "corn", ""),
    "broccoli": ("粉丝蒸虾", "butterfly", "vermicelli"),
    "ear_of_corn": ("烤韭菜", "chives", ""),
    "eggplant": ("虾仁滑蛋", "egg", "soft"),
    "cucumber": ("烤香菇串", "skewer", "mushroom"),
    "leafy_green": ("蒜蓉烤生蚝", "oyster", ""),
    "bell_pepper": ("香辣烤虾串", "prawn_skewer", "spicy"),
    "potato": ("烤土豆片", "skewer", "potato"),
    "mushroom": ("虾仁炒饭", "fried_rice", ""),
    "tomato": ("烤年糕串", "skewer", "ricecake"),
    "onion": ("芝士焗大虾", "butterfly", "cheese"),
    "garlic": ("蒜蓉金针菇", "enoki", ""),
    # 下午茶篇
    "doughnut": ("奥尔良烤鸡腿", "drumstick", "orleans"),
    "cookie": ("香辣烤鸡翅", "wing", "spicy"),
    "cupcake": ("烤面筋串", "skewer", "gluten"),
    "shortcake": ("香煎虾饼", "shrimp_cake", ""),
    "ice_cream": ("烤棉花糖", "marshmallow", ""),
    "soft_ice_cream": ("虾仁蒸蛋", "egg", "steamed"),
    "lollipop": ("烤馒头片", "skewer", "mantou"),
    "candy": ("烤淀粉肠", "sausage", "starch"),
    "chocolate_bar": ("烤豆腐干", "skewer", "tofu"),
    "shaved_ice": ("三色虾仁", "egg", "tricolor"),
    "custard": ("烤红薯", "sweetpotato", ""),
    "bubble_tea": ("虾仁豆腐", "shrimp_tofu", ""),
    # 深夜食堂篇
    "sushi": ("烤多春鱼", "capelin", ""),
    "dumpling": ("白灼基围虾", "plate", "boiled"),
    "rice_ball": ("虾仁炒面", "fried_noodles", ""),
    "bento_box": ("炭烤鸡腿", "drumstick", "char"),
    "steaming_bowl": ("啤酒焖虾", "plate", "beer"),
    "spaghetti": ("铁板鱿鱼", "squid", "whole"),
    "pot_of_food": ("鲜虾粉丝煲", "prawn_pot", ""),
    "oden": ("烤鸡胗串", "skewer", "gizzard"),
    "fortune_cookie": ("虾仁馄饨", "wonton", ""),
    "egg": ("烤藕片", "lotus", ""),
    "bread": ("烤吐司", "toast", ""),
    "cheese_wedge": ("虾饺", "hargow", ""),
    # 年货篇
    "red_envelope": ("麻辣小龙虾", "crawfish", "mala"),
    "firecracker": ("烤鸡脆骨串", "skewer", "cartilage"),
    "wrapped_gift": ("烤热狗肠", "sausage", "hotdog"),
    "pine_decoration": ("蒜蓉烤扇贝", "scallop", ""),
    "moon_cake": ("月亮虾饼", "mooncake", ""),
    "honey_pot": ("蜜汁烤排骨", "ribs", ""),
    "teacup_without_handle": ("番茄虾仁", "egg", "tomato"),
    "hot_beverage": ("红柳羊肉串", "skewer", "lamb_willow"),
    "red_paper_lantern": ("葱油大虾", "plate", "scallion"),
    # 夜市篇
    "hamburger": ("烤鱿鱼须", "squid", "tentacles"),
    "hot_dog": ("烤秋刀鱼", "saury", ""),
    "pizza": ("油焖大虾", "plate", "signature"),
    "french_fries": ("糖醋大虾", "plate", "sweetsour"),
    "taco": ("蒜香大虾", "plate", "garlic"),
    "burrito": ("蒜蓉小龙虾", "crawfish", "garlic"),
    "poultry_leg": ("蒜香烤虾串", "prawn_skewer", "garlic"),
    "beer_mug": ("椒麻烤虾串", "prawn_skewer", "mala"),
    "sake": ("西兰花虾仁", "egg", "broccoli"),
    "shrimp": ("虾滑", "shrimp_paste", ""),
    "squid": ("虾丸", "shrimp_balls", ""),
}


# ---------------------------------------------------------------------------
# More BBQ illustrations
# ---------------------------------------------------------------------------
def _eggplant_half(scale=1.0):
    s = ""
    # purple skin boat
    s += path(
        "M -156 -10 C -148 -57 -98 -72 -24 -70 C 54 -73 131 -52 165 -8 "
        "C 153 31 102 58 27 64 C -47 68 -114 50 -147 24 C -160 13 -162 1 -156 -10 Z",
        "url(#gPurpleDeep)", "#3C1A39", 7,
    )
    s += path(
        "M -148 -2 C -134 -38 -82 -52 -24 -51 C 48 -54 113 -36 149 -5 "
        "C 126 24 74 40 22 43 C -40 47 -104 30 -132 6 C -142 0 -151 -1 -148 -2 Z",
        "url(#gCream)", "#744120", 5,
    )
    # soft garlic sauce smear
    s += path(
        "M -112 -5 C -70 -28 35 -35 112 -9 C 87 14 46 24 -3 25 C -50 28 -87 18 -112 -5 Z",
        "url(#gSauceGold)", None, 0, 'opacity=".86"',
    )
    s += path("M -105 -15 C -50 -39 58 -39 113 -14", "none", "#FFF3C2", 7, 'opacity=".65"')
    s += highlight(-52, -15, 31, 9, -8, 0.32)
    # scored flesh lines
    for fx in (-68, 6, 77):
        s += path(f"M {fx} -32 Q {fx + 15} -4 {fx - 4} 24", "none", "#9A5B21", 4, 'opacity=".5"')
    # minced garlic + scallion + chilli
    s += garlic_bits([(-78, 1), (-41, -18), (-25, 13), (10, -10), (31, 13), (60, -12), (88, 6), (-58, 18), (45, 20)], 5, 10)
    s += scallions([(-92, -13, 7, 25), (-15, -24, 6, -20), (29, -1, 7, 30), (76, 17, 6, -15), (-36, 24, 5, 35)], "#7DBF45")
    s += chili(58, -25, 43, 18, "#E74721", 0.85) + chili(-30, -28, 35, -20, "#F46830", 0.7)
    s += seeds([(-85, 17, 20), (1, 20, -15), (64, 12, 10), (103, -6, -10)])
    s += path("M -146 -23 C -118 -54 -61 -65 -21 -63", "none", "#E3B8FF", 5, 'opacity=".45"')
    return g(s, 0, 0, 0, scale)


def eggplant() -> str:
    out = shadow(256, 458, 190, 24) + plate(256, 390, 224, 112, "gPlate")
    out += g(_eggplant_half(0.79), 310, 235, 18)
    out += g(_eggplant_half(0.93), 231, 286, -8)
    out += garlic_bits([(122, 377), (388, 359), (360, 410), (183, 414)], 6, 10)
    out += scallions([(138, 390, 7, 20), (322, 411, 6, -20), (407, 351, 7, 35)])
    out += chili(366, 243, 45, 24, "#E74721", 0.85)
    return out


def drumstick(variant: str) -> str:
    grad = "gMeatDeep" if variant == "char" else "gMeatRed"
    ink = "#35150A" if variant == "char" else "#6D1D0F"
    out = shadow(256, 453, 182, 25)
    # wooden board / paper under the leg
    out += g(rect(-193, -165, 386, 330, 40, "url(#gWoodLight)", "#8C5528", 6), 256, 285, -8)
    leg = ""
    # bone (drawn behind the thick meat end)
    bone = path(
        "M 36 44 C 80 43 119 70 158 101 C 179 118 207 111 212 84 "
        "C 217 56 190 38 164 46 C 155 19 120 6 91 20 C 74 28 63 39 36 44 Z",
        "url(#gCream)", "#7A4B27", 6,
    )
    bone += highlight(147, 44, 17, 8, -25, 0.5)
    leg += bone
    # thick meat body
    leg += path(
        "M -148 -35 C -154 -125 -86 -183 0 -171 C 87 -164 138 -91 124 -17 "
        "C 112 62 49 112 -30 103 C -111 95 -143 36 -148 -35 Z",
        f"url(#{grad})", ink, 8,
    )
    leg += path(
        "M -132 -37 C -133 -102 -75 -153 -1 -146", "none", "#FFE0A0" if variant == "orleans" else "#F1B46B",
        12, 'opacity=".36"',
    )
    leg += highlight(-66, -91, 43, 19, -29, 0.36)
    leg += highlight(-91, -29, 21, 48, 21, 0.17)
    # char marks & scoring
    for mx, my, ang, ln in [(-30, -40, -32, 100), (10, -30, -28, 95), (-20, 24, -25, 85), (35, 23, -25, 67)]:
        leg += g(rect(-ln / 2, -4, ln, 8, 4, "#37170B", None, 0, 'opacity=".45"'), mx, my, ang)
    leg += path("M -102 21 Q -30 51 36 59", "none", ink, 5, 'opacity=".45"')
    leg += path("M -49 -129 Q -1 -91 54 -65", "none", ink, 4, 'opacity=".33"')
    leg += seeds([(-87, -76, 15), (-11, -98, -20), (28, -62, 0), (-52, 48, 25), (46, 68, -10), (84, -24, 30)])
    if variant == "char":
        leg += specks([(-93, -41, 0), (-60, 56, 0), (3, -118, 0), (47, 8, 0), (72, 52, 0), (-28, -5, 0)], "#F6C454", 4.2, 2.5, 0.93)
        leg += specks([(-76, 10, 0), (42, 34, 0), (15, -80, 0), (78, -62, 0)], "#25130B", 5, 3, 0.75)
        leg += scallions([(-86, 84, 8, 18), (8, 91, 7, -12), (71, -47, 7, 20)])
    else:
        leg += specks([(-114, 4, 15), (-28, 71, 0), (42, -88, 0), (67, 38, 0)], "#D55C25", 9, 4, 0.45)
        leg += chili(38, 85, 49, 12, "#E44521", 0.9)
        leg += scallions([(-75, 86, 7, 28), (64, -44, 7, -15)])
    out += g(leg, 246, 277, -22, 1.02)
    out += sesame(102, 398, 20, 0.9) + sesame(397, 144, -15, 0.9) + chili(374, 366, 37, 25, "#E74721", 0.75)
    return out


def sausage(variant: str) -> str:
    out = shadow(256, 448, 188, 24)
    out += g(rect(-208, -126, 416, 252, 44, "url(#gWoodLight)", "#8B5225", 6), 256, 300, -7)
    g_main = "gRed" if variant == "starch" else "gMeatRed"
    def one(scale=1.0, dx=0, dy=0, rot=0):
        s = wood_stick(-230, 0, 230, 0, 17)
        body = rect(-165, -49, 330, 98, 48, f"url(#{g_main})", INK, 7)
        s += body
        # top highlight band
        s += path("M -132 -27 Q -30 -45 76 -31", "none", "#FFD598", 8, 'opacity=".55"')
        # spiral / diagonal cuts
        if variant == "hotdog":
            for i in range(5):
                cx = -122 + i * 58
                s += path(f"M {cx - 10} -37 Q {cx + 22} 0 {cx - 7} 37", "none", "#551D10", 7, 'opacity=".65"')
                s += path(f"M {cx - 4} -28 Q {cx + 20} 0 {cx - 1} 27", "none", "#FFD99B", 4, 'opacity=".55"')
            # zigzag mustard + ketchup ribbons
            s += path("M -129 4 Q -111 -16 -92 4 T -54 4 T -16 4 T 22 4 T 60 4 T 98 4 T 136 4", "none", "#FFE16A", 8)
            s += path("M -128 24 Q -106 43 -83 24 T -38 24 T 7 24 T 52 24 T 97 24 T 138 24", "none", "#FF6A37", 6, 'opacity=".85"')
        else:
            for i in range(5):
                cx = -120 + i * 60
                s += path(f"M {cx - 23} -30 L {cx + 19} 28", "none", "#651D12", 7, 'opacity=".6"')
                s += path(f"M {cx - 17} -27 L {cx + 24} 28", "none", "#FFD195", 3.5, 'opacity=".6"')
            s += path("M -140 25 Q -50 37 135 16", "none", "#8E2717", 5, 'opacity=".45"')
            s += specks([(-106, -8, 0), (-21, -18, 0), (62, 8, 0), (112, 21, 0), (20, 27, 0)], "#FFE0A3", 4.2, 2.7, 0.9)
            s += specks([(-150, 6, 0), (-62, 23, 0), (29, -22, 0), (94, -8, 0)], "#B23F20", 3.5, 2.2, 0.7)
        return s
    if variant == "hotdog":
        out += g(one(0.78), 318, 208, 18, 0.8)
        out += g(one(1.0), 250, 291, -17)
        out += scallions([(109, 371, 8, 25), (388, 224, 7, -20), (365, 395, 6, 15)])
    else:
        out += g(one(1.0), 256, 282, -17)
        out += scallions([(110, 386, 7, 25), (404, 206, 8, -20), (349, 411, 6, 25)])
        out += garlic_bits([(143, 208), (356, 388), (112, 330)], 5, 8)
        out += chili(374, 178, 40, 20, "#E74721", 0.78)
    return out


def corn() -> str:
    # wood stick + corn cob with many individually drawn kernels
    out = shadow(256, 462, 170, 22)
    local = wood_stick(-14, 68, -4, 252, 20)
    local += path("M -18 100 Q -90 151 -91 201 Q -39 192 2 133 Z", "url(#gGreen)", INK, 6)
    local += path("M 16 113 Q 87 146 97 197 Q 45 197 -6 141 Z", "url(#gGreenDeep)", INK, 6)
    local += path("M -63 161 Q -21 191 11 198", "none", "#D0F189", 4, 'opacity=".65"')
    local += rect(-80, -200, 160, 360, 70, "url(#gGold)", INK, 8)
    local += rect(-66, -185, 132, 329, 58, "url(#gGold)", None, 0, 'opacity=".68"')
    clip = '<clipPath id="cornclip"><rect x="-66" y="-183" width="132" height="325" rx="57"/></clipPath>'
    kernels = ""
    cols = [-48, -24, 0, 24, 48]
    palf = ["#FFF2A8", "#FFE273", "#FFD25C", "#F9C250", "#FFE88A"]
    for r, y in enumerate(range(-170, 145, 21)):
        for c, x in enumerate(cols):
            xx = x + (8 if r % 2 else -8) * (1 if c % 2 else -1) * 0.42
            if abs(xx) + 12 > 69:
                continue
            col = palf[(r * 3 + c * 2 + (r * c) % 3) % len(palf)]
            kernels += ell(round(xx, 1), y, 10.2, 12.5, col, "#BA7A2B", 1.8, 'opacity=".9"')
            kernels += ell(round(xx - 2.7, 1), y - 3.6, 3.4, 4.2, "#FFFAD4", None, 0, 'opacity=".65"')
    local += f'<g clip-path="url(#cornclip)">{kernels}' + path("M -40 -169 Q 2 -157 48 -165", "none", "#9A541D", 8, 'opacity=".35"') + path("M -37 -89 Q 5 -77 51 -92", "none", "#9A541D", 6, 'opacity=".28"') + "</g>"
    local += path("M -57 -153 C -38 -190 29 -193 57 -151", "none", "#FFF5C1", 9, 'opacity=".58"')
    local += ell(-29, -114, 11, 24, "#FFFFFF", None, 0, 'opacity=".34" transform="rotate(-16 -29 -114)"')
    local += specks([(-40, -68, 0), (27, -115, 0), (-26, -28, 0), (43, 5, 0), (-14, 9, 0), (10, 70, 0), (34, 110, 0), (-34, 86, 0)], "#E57A28", 4.4, 2.5, 0.7)
    local += specks([(-47, -118, 0), (10, -55, 0), (36, -16, 0), (-4, 51, 0), (29, 98, 0)], "#A3551C", 5, 3.2, 0.35)
    local += scallions([(-47, -139, 8, 20), (35, -99, 7, -25), (53, 7, 8, 20), (-50, 30, 7, -20), (9, 127, 7, 30)], "#7DBA44")
    out += f"<defs>{clip}</defs>" + g(local, 256, 271, -24)
    out += sesame(139, 422, 15, 0.9) + sesame(396, 165, -30, 0.9) + chili(389, 376, 34, 25, "#E74721", 0.7)
    return out


def enoki() -> str:
    out = shadow(256, 454, 182, 24)
    # silver foil boat
    foil = path(
        "M -183 228 L -162 468 L 165 468 L 188 228 Q 80 260 0 258 Q -82 260 -183 228 Z",
        "url(#gFoil)", "#69757D", 6,
    )
    foil += path("M -162 468 L -178 250 M -110 470 L -132 248 M -54 471 L -68 250 M 4 471 L 4 250 M 62 470 L 69 250 M 118 468 L 134 244 M 167 461 L 185 246", "none", "#F6FAFC", 5, 'opacity=".65"')
    foil += path("M -174 318 Q -75 350 8 339 Q 105 334 180 301", "none", "#FFFFFF", 7, 'opacity=".5"')
    out += g(foil, 250, 0, 0, 1)
    # bundle of enoki stems
    rng = random.Random(17)
    stems = ""
    for i in range(19):
        sx = -134 + i * 15 + rng.uniform(-3, 3)
        ex = -152 + i * 16.9 + rng.uniform(-12, 12)
        ey = -144 + rng.uniform(-38, 38) + abs(i - 9) * 2.2
        col = ["#FFF7DB", "#F4E2B9", "#EED6A5", "#FFFBE8"][i % 4]
        d = f"M {sx:.1f} 328 C {sx + (ex - sx) * .24:.1f} 165 {ex + 9:.1f} {ey + 120:.1f} {ex:.1f} {ey:.1f}"
        stems += path(d, "none", "#9B7442", 14) + path(d, "none", col, 9)
        stems += ell(ex, ey, 15, 12, ["#E9C793", "#F6DEB1", "#D5AD75"][i % 3], "#8D6338", 4, f'transform="rotate({-28 + i * 3} {ex:.1f} {ey:.1f})"')
        stems += ell(ex - 3, ey - 4, 5, 3, "#FFF8DD", None, 0, 'opacity=".45"')
    out += g(stems, 256, 0, 0)
    # golden garlic sauce on top, chilli, scallion
    out += ell(246, 239, 125, 32, "url(#gSauceGold)", None, 0, 'opacity=".72"')
    out += path("M 131 232 Q 220 196 360 238", "none", "#FFEDAF", 8, 'opacity=".5"')
    out += garlic_bits([(157, 227), (204, 210), (247, 232), (297, 213), (341, 239), (191, 254), (286, 255), (370, 257)], 7, 13)
    out += chili(162, 218, 45, -22, "#E74721", 0.9) + chili(317, 209, 51, 20, "#E74721", 0.9)
    out += scallions([(123, 244, 10, 30), (224, 201, 9, 15), (269, 215, 8, -20), (346, 214, 10, 25), (393, 236, 8, -30), (187, 263, 8, 15)], "#83C448")
    out += sesame(141, 296, 20, 0.9) + sesame(352, 280, 30, 0.9) + sesame(226, 182, -10, 0.9)
    out += steam(186, 184, 0.62, "#FFFFFF", 0.42) + steam(326, 178, 0.52, "#FFFFFF", 0.32)
    return out


def chives() -> str:
    out = shadow(256, 445, 188, 24) + plate(256, 370, 220, 112, "gPlate")
    blades = []
    for i in range(10):
        off = (i - 4.5) * 17
        y0 = 296 + off
        y1 = 306 + off * 1.12
        bul = -37 + i * 3
        fill = "url(#gGreenDeep)" if i % 3 == 0 else "url(#gGreen)"
        d = (
            f"M -203 {y0 - 6} C -100 {y0 - 15 + bul} 62 {y0 - 20 + bul} 204 {y0 - 8} "
            f"L 209 {y1 - 10} C 78 {y1 + 14 + bul * .3} -82 {y1 + 24 + bul * .2} -208 {y1 + 8} Z"
        )
        blade = path(d, fill, "#2D4F1C", 5)
        blade += path(f"M -174 {y0 + 2} C -52 {y0 + 4 + bul} 99 {y0 - 8 + bul * .4} 176 {y0 - 3}", "none", "#E0F78B", 4, 'opacity=".5"')
        # charred stripes across the leaves
        for cx in (-128 + i % 3 * 9, 64 - i % 4 * 10, 121):
            blade += g(ell(0, 0, 19, 41, "#311C0D", None, 0, 'opacity=".22"'), cx, (y0 + y1) / 2 + 4, 25)
        blades.append(blade)
    body = "".join(blades)
    # tie band
    band = path("M -29 192 Q -5 236 14 389 Q 36 238 48 171 Q 7 180 -29 192 Z", "url(#gGold)", "#8C5C28", 5) if False else ""
    body += g(rect(-25, -135, 52, 270, 18, "#8CCE51", "#4A792B", 5), 245, 305, 17)
    body += g(rect(-13, -130, 9, 255, 4, "#E0F5A3", None, 0, 'opacity=".55"'), 245, 305, 17)
    out += g(body, 256, 0, 0)
    out += garlic_bits([(177, 307), (214, 333), (311, 263), (350, 316), (279, 377), (398, 341)], 7, 12)
    out += chili(347, 244, 46, 16, "#E74721", 0.85) + chili(193, 387, 50, -15, "#E74721", 0.85)
    out += seeds([(160, 366, 15), (238, 248, -20), (337, 359, 25), (368, 286, 10), (204, 275, 20), (288, 400, 10)])
    return out


def lotus() -> str:
    out = shadow(256, 446, 177, 24)
    out += g(rect(-188, -130, 376, 264, 44, "url(#gWoodLight)", "#8C5528", 6), 256, 310, 8)
    def slice_(r=72, seed=0):
        s = circ(0, 0, r, "url(#gGold)", "#6F3E1B", 7)
        s += circ(0, 0, r - 13, "none", "#FFEAA0", 5, 'opacity=".55"')
        s += ell(-r * .3, -r * .3, r * .27, r * .16, "#FFFFFF", None, 0, 'opacity=".26" transform="rotate(-28)"')
        hole_r = r * 0.155
        holes = [(0, 0)]
        for k in range(6):
            ang = math.radians(k * 60 + 30)
            holes.append((math.cos(ang) * r * 0.53, math.sin(ang) * r * 0.53))
        for hx, hy in holes:
            s += ell(round(hx, 1), round(hy, 1), hole_r, hole_r * 0.95, "#B17839", "#8B5527", 3)
            s += ell(round(hx - hole_r * .22, 1), round(hy - hole_r * .25, 1), hole_r * .3, hole_r * .22, "#FDE7A9", None, 0, 'opacity=".45"')
        for q in range(3):
            sx = -r * .77 + q * r * .59
            s += g(rect(-r * .21, -3, r * .42, 6, 3, "#8C4A21", None, 0, 'opacity=".45"'), sx, -r * .56 + q * 8, 18 + q * 24)
        return s
    stick = g(wood_stick(-232, 125, 225, -114, 17) + g(rect(-18, -12, 38, 24, 10, "#FFF4DF", INK, 4), 231, -119, -38), 256, 270, 0)
    out += stick
    out += g(slice_(75), 334, 235, 12)
    out += g(slice_(81), 241, 276, -11)
    out += g(slice_(67), 180, 354, 16)
    out += chili(369, 354, 42, 20, "#E74721", 0.8) + scallions([(121, 319, 8, 20), (370, 396, 7, -25), (304, 182, 7, 15)])
    out += seeds([(178, 264, 10), (259, 355, -15), (306, 269, 20), (366, 306, 30), (135, 378, 10), (397, 265, 20)])
    out += specks([(166, 277, 0), (249, 331, 0), (320, 241, 0), (372, 346, 0), (204, 346, 0)], "#B24C21", 4, 2.5, 0.7)
    return out


def _oyster_half():
    s = path(
        "M -135 -38 C -122 -85 -73 -102 -24 -91 C 31 -106 104 -88 132 -44 "
        "C 153 -10 139 39 100 65 C 56 96 -4 96 -50 75 C -95 60 -127 35 -142 4 C -150 -11 -147 -26 -135 -38 Z",
        "url(#gShellStriped)", "#4F404A", 7,
    )
    s += path(
        "M -121 -33 C -111 -71 -69 -86 -24 -77 C 31 -92 94 -75 117 -40 "
        "C 132 -11 119 28 88 49 C 50 73 -2 75 -45 59 C -84 46 -110 25 -123 -2 C -130 -14 -128 -25 -121 -33 Z",
        "#F7EAD8", "#8D775F", 5,
    )
    s += path(
        "M -105 -26 C -94 -56 -55 -68 -17 -58 C 30 -72 80 -56 101 -27 C 112 -4 101 22 74 36 C 44 54 2 58 -35 45 C -70 33 -93 17 -104 0 C -112 -10 -110 -18 -105 -26 Z",
        "url(#gSauceGold)", "#BC7324", 4,
    )
    # oyster plump meat under the garlic
    s += ell(2, 3, 62, 41, "url(#gCream)", "#A16A32", 5)
    s += highlight(-17, -12, 29, 12, -14, 0.46)
    s += path("M -37 20 Q 0 44 44 19", "none", "#B47B37", 4, 'opacity=".45"')
    # garlic + glass noodles + scallion + chilli
    s += garlic_bits([(-74, -18), (-40, -46), (-3, -35), (29, -50), (66, -30), (89, -5), (47, -8), (-12, -8), (-45, 20), (27, 27), (73, 22)], 6, 12)
    for k in range(5):
        s += path(f"M {-62 + k * 29} 14 Q {-36 + k * 27} -4 {-10 + k * 27} 12 T {39 + k * 23} 28", "none", "#FFEFBA", 4.5, 'opacity=".9"')
    s += scallions([(-85, -2, 8, 20), (-22, 33, 7, 20), (78, -33, 8, -20), (110, 10, 6, 30)], "#77B53F")
    s += chili(45, -45, 42, 15, "#E74721", 0.86)
    s += seeds([(-58, 23, 25), (5, -25, 0), (46, 22, 10), (92, 35, 20)])
    return s


def oyster() -> str:
    out = shadow(256, 450, 186, 24)
    # dark slate / charcoal grill base to make the pale oyster stand out
    out += g(rect(-186, -118, 372, 236, 46, "url(#gPlateDark)", "#171317", 6), 256, 321, -6)
    out += path("M -124 419 Q 22 449 186 413", "none", "#878186", 4, 'opacity=".25"')
    out += g(_oyster_half_from_outside(0.8), 335, 221, 22, 0.82)
    out += g(_oyster_half(), 233, 289, -8, 0.92)
    out += garlic_bits([(128, 384), (381, 360), (357, 396), (193, 185)], 6, 10)
    out += chili(372, 376, 46, -5, "#E74721", 0.86) + chili(117, 218, 34, 35, "#E74721", 0.8)
    out += scallions([(133, 341, 8, 20), (380, 321, 7, -20), (309, 385, 7, 30)])
    out += sesame(101, 323, 12, 0.85) + sesame(391, 267, 20, 0.85)
    return out


def _oyster_half_from_outside(scale=1.0):
    # a shell facing down / behind; gives depth behind the open oyster
    s = path(
        "M -120 -46 C -90 -93 -30 -97 18 -82 C 76 -92 129 -57 137 -10 C 143 34 105 79 48 92 C -5 102 -60 87 -92 55 C -120 28 -133 -8 -120 -46 Z",
        "url(#gShellDark)", "#211820", 7,
    )
    s += path("M -101 -40 Q -64 -74 -20 -69 M 1 -75 Q 57 -74 88 -44 M -111 8 Q -95 45 -63 62", "none", "#F5E9DA", 5, 'opacity=".45"')
    return s


def scallop() -> str:
    out = shadow(256, 447, 183, 24)
    out += g(rect(-182, -116, 364, 232, 44, "url(#gPlateDark)", "#171317", 6), 256, 315, 0)
    def one():
        shell = path(
            "M -140 55 C -151 15 -126 -53 -86 -89 C -57 -114 -24 -124 0 -127 "
            "C 24 -124 57 -114 86 -89 C 126 -53 151 15 140 55 C 105 96 56 107 0 108 C -56 107 -105 96 -140 55 Z",
            "url(#gShell)", "#7A5F45", 7,
        )
        for ang in range(-72, 73, 18):
            r = math.radians(ang)
            x = math.sin(r) * 133
            y = 68 - math.cos(r) * 180
            shell += path(f"M 0 66 Q {x * .55:.1f} {(66 + y) / 2:.1f} {x:.1f} {y:.1f}", "none", "#A38663", 4, 'opacity=".55"')
        shell += path("M -131 50 C -110 84 -61 98 0 100 C 62 98 112 83 132 49", "none", "#FFF9E9", 6, 'opacity=".65"')
        # inner sauce and vermicelli
        inner = path(
            "M -118 51 C -118 8 -76 -38 -32 -56 C -10 -68 10 -68 32 -56 C 76 -38 118 8 118 51 "
            "C 88 76 49 85 0 85 C -50 85 -88 76 -118 51 Z",
            "url(#gSauceGold)", "#B6782C", 5,
        )
        # vermicelli nest
        for k in range(7):
            inner += path(f"M {-88 + k * 4} {48 - k * 3} Q {-55 + k * 10} {7 + k * 4} {-17 + k * 7} {39 - k * 2} T {68 - k * 3} {19 + k * 4}", "none", "#FFF0BE", 4.5, 'opacity=".8"')
        # scallop medallion
        inner += circ(0, 12, 49, "url(#gCream)", "#B47931", 5)
        inner += circ(0, 11, 37, "url(#gSauceGold)", "#C48A36", 4)
        inner += circ(0, 11, 23, "url(#gGold)", "#FFF0B6", 3)
        inner += ell(-13, -2, 10, 5, "#FFFFFF", None, 0, 'opacity=".4" transform="rotate(-25)"')
        inner += garlic_bits([(-74, 20), (-55, -20), (-29, -32), (16, -38), (51, -21), (82, 21), (55, 35), (-21, 42), (7, -9)], 5, 10)
        inner += scallions([(-92, 49, 7, 20), (-34, 56, 7, -10), (33, -45, 8, 20), (86, 52, 6, 25)], "#77B53F")
        inner += chili(-17, -41, 38, 20, "#E74721", 0.85)
        inner += seeds([(-45, 4, 10), (37, 46, -20), (61, 1, 20), (-78, 41, -20)])
        return shell + inner
    out += g(one(), 332, 216, 18, 0.72)
    out += g(one(), 241, 292, -6, 0.94)
    out += garlic_bits([(125, 383), (377, 374), (186, 166)], 6, 9)
    out += chili(352, 352, 43, 23, "#E74721", 0.8)
    out += scallions([(137, 385, 8, 20), (367, 402, 7, -20), (402, 230, 7, 30)])
    return out


def squid(variant: str) -> str:
    out = shadow(256, 458, 180, 24) + plate(256, 393, 225, 115, "gPlate")
    if variant == "tentacles":
        # a sizzling pile of curled squid tentacles
        out += ell(256, 340, 187, 94, "url(#gSauceOrange)", None, 0, 'opacity=".42"')
        curls = [
            "M 112 373 C 69 303 146 254 195 302 C 231 340 186 385 150 346",
            "M 176 391 C 157 297 251 215 321 267 C 375 308 329 375 280 348",
            "M 256 404 C 301 329 375 308 407 346 C 432 390 375 421 341 377",
            "M 353 273 C 318 206 364 164 410 187 C 450 210 417 256 386 232",
            "M 152 228 C 168 169 228 143 267 176 C 299 206 250 247 224 210",
        ]
        for i, d in enumerate(curls):
            out += path(d, "none", INK, 41 if i % 2 else 36)
            out += path(d, "none", "url(#gGoldDeep)" if i % 2 else "url(#gMeat)", 29 if i % 2 else 25)
            out += path(d, "none", "#FFE2A0", 5, 'opacity=".3"')
        # little suckers
        for x, y, r in [(159, 292, 9), (215, 322, 8), (277, 259, 9), (326, 299, 8), (369, 353, 7), (362, 205, 7), (204, 180, 7), (294, 352, 7)]:
            out += circ(x, y, r, "#F7CE8B", "#935224", 3) + circ(x - 1, y - 1, r * .35, "#B8732F", None, 0, 'opacity=".6"')
        out += specks([(161, 368, 0), (258, 228, 0), (344, 341, 0), (238, 381, 0), (386, 268, 0), (207, 322, 0)], "#5B2812", 5, 3, 0.6)
        out += chili(132, 223, 58, -28, "#E74721", 1.0) + chili(399, 394, 54, 20, "#E74721", 1.0)
        out += garlic_bits([(139, 344), (267, 396), (389, 299), (266, 166)], 6, 10)
        out += scallions([(183, 220, 9, 25), (298, 315, 8, -15), (332, 411, 8, 30), (386, 250, 7, 15), (104, 351, 7, 25)], "#82C34A")
        out += seeds([(170, 334, 15), (289, 290, 20), (319, 381, -20), (219, 238, 0), (384, 333, 20)], "#FFF0BF", 1.1)
        return out
    # whole grilled squid on a skewer
    local = wood_stick(-14, -241, 10, 264, 16)
    # tentacles hanging below the mantle
    for i, (sx, ex) in enumerate([(-43, -85), (-20, -47), (0, -8), (19, 31), (39, 67)]):
        d = f"M {sx} 122 C {sx + ex * .12 - 20} 168 {ex - 20} 196 {ex + 14} 225 C {ex + 35} 245 {ex + 52} 217 {ex + 28} 203"
        local += path(d, "none", INK, 26) + path(d, "none", "url(#gGoldDeep)", 17) + path(d, "none", "#FFE1A1", 4, 'opacity=".42"')
        local += circ(ex + 12, 222, 5.5, "#FAD293", "#914A20", 2)
    # fins
    local += path("M -86 -76 Q -169 -122 -176 -48 Q -142 -39 -109 -3 Z", "url(#gMeatDeep)", INK, 7)
    local += path("M 86 -76 Q 169 -122 176 -48 Q 142 -39 109 -3 Z", "url(#gMeatDeep)", INK, 7)
    local += path("M -105 -88 C -62 -154 -32 -173 0 -176 C 33 -173 64 -154 106 -88 C 121 -26 83 52 40 110 L 0 140 L -40 110 C -83 52 -121 -26 -105 -88 Z", "url(#gMeat)", INK, 8)
    clip = '<clipPath id="squidclip"><path d="M -99 -88 C -55 -146 -26 -162 0 -166 C 27 -162 56 -146 99 -88 C 112 -24 76 48 34 105 L 0 132 L -34 105 C -76 48 -112 -24 -99 -88 Z"/></clipPath>'
    hatch = ""
    for k in range(-140, 150, 31):
        hatch += line(k, -170, k + 240, 150, "#5C2A11", 6, 'opacity=".55"')
        hatch += line(k, 150, k + 240, -170, "#5C2A11", 6, 'opacity=".55"')
    for k in range(-140, 150, 31):
        hatch += line(k + 4, -170, k + 244, 150, "#FFE5A9", 2.5, 'opacity=".45"')
    local += f'<g clip-path="url(#squidclip)">{hatch}' + ell(-34, -102, 26, 66, "#FFE9B1", None, 0, 'opacity=".22" transform="rotate(-30 -34 -102)"') + "</g>"
    local += path("M -0 -148 Q 28 -110 63 -70", "none", "#FFE9B2", 7, 'opacity=".4"')
    local += path("M -75 -55 Q 0 -28 75 -55 M -83 20 Q 0 47 83 20", "none", "#6A2A12", 5, 'opacity=".5"')
    local += seeds([(-46, -90, 20), (17, -108, -10), (-39, -22, 10), (47, -29, -20), (6, 15, 20), (-41, 75, -10), (38, 79, 20), (62, -93, 10)])
    local += specks([(-62, 17, 0), (39, -58, 0), (67, 49, 0), (-8, -31, 0), (-54, 103, 0)], "#E65528", 5, 2.7, 0.75)
    local += scallions([(-66, -101, 7, 25), (26, -69, 8, -20), (-12, 46, 7, 20), (49, 99, 7, -25), (-25, 117, 6, 25)])
    local += chili(44, -114, 44, 25, "#E74721", 0.9)
    out += f"<defs>{clip}</defs>" + g(local, 256, 265, 15)
    out += sesame(128, 385, 20, 0.9) + sesame(390, 354, 0, 0.9)
    return out


def _lemon_wedge(x, y, scale=1.0, rot=0):
    s = path("M -68 0 A 68 68 0 0 1 68 0 Z", "url(#gGold)", "#A26720", 5)
    s += path("M -51 -4 A 51 51 0 0 1 51 -4 Z", "#FFF0B0")
    for k in range(-3, 4):
        s += path(f"M 0 -4 L {k * 14} -48", "none", "#E6B440", 3, 'opacity=".7"')
    s += path("M -68 0 Q 0 16 68 0", "none", "#FFE782", 7, 'opacity=".55"')
    return g(s, x, y, rot, scale)


def saury() -> str:
    out = shadow(256, 448, 191, 24)
    out += g(rect(-207, -120, 414, 244, 46, "url(#gWoodLight)", "#8C5528", 6), 256, 305, -4)
    fish = ""
    # tail fin
    fish += path("M 160 -10 C 189 -25 213 -52 242 -68 C 230 -37 222 -15 223 0 C 222 17 232 42 248 72 C 216 58 186 31 162 12 Z", "url(#gWoodDark)", INK, 7)
    # dorsal fin
    fish += path("M -55 -55 C -21 -109 55 -109 110 -78 C 63 -75 23 -69 -10 -54 Z", "url(#gFish)", INK, 6)
    fish += path("M -203 5 C -161 -58 -75 -79 8 -67 C 93 -57 151 -29 182 0 C 146 39 76 61 5 62 C -81 63 -163 44 -203 5 Z", "url(#gFishGrill)", INK, 8)
    # belly silver and back blue glow
    fish += path("M -168 9 C -113 39 -42 45 31 40 C 98 35 144 20 176 2 C 132 43 66 57 5 57 C -71 58 -136 42 -168 9 Z", "#FFEBC0", None, 0, 'opacity=".58"')
    fish += path("M -160 -28 C -117 -56 -48 -68 18 -58", "none", "#A9D7EE", 7, 'opacity=".55"')
    # head, eye, mouth, gill
    fish += circ(-149, -18, 20, "url(#gCream)", INK, 5)
    fish += circ(-153, -18, 10, "#211511") + circ(-156, -21, 3.5, "#FFFFFF", None, 0, 'opacity=".9"')
    fish += path("M -198 8 Q -175 14 -158 10", "none", INK, 4, 'opacity=".65"')
    fish += path("M -107 -39 C -88 -10 -88 26 -101 45", "none", "#5D3520", 5, 'opacity=".65"')
    # grilled scoring
    for sx in (-58, -4, 50, 103):
        fish += path(f"M {sx} -49 Q {sx + 23} 0 {sx - 3} 47", "none", "#623315", 6, 'opacity=".55"')
        fish += path(f"M {sx + 8} -42 Q {sx + 28} 0 {sx + 7} 35", "none", "#FFE6AE", 2.8, 'opacity=".42"')
    fish += specks([(-32, -44, 0), (37, -24, 0), (78, 15, 0), (-22, 28, 0), (119, -17, 0), (41, 39, 0), (-69, 18, 0)], "#4B2916", 5, 3, 0.55)
    fish += specks([(-66, -27, 0), (12, -42, 0), (67, -39, 0), (15, 29, 0), (134, 2, 0), (-110, 23, 0)], "#FFF2CA", 3.4, 2.3, 0.9)
    # pectoral fin
    fish += path("M -88 9 Q -104 46 -64 69 Q -58 42 -38 24 Z", "url(#gWoodDark)", INK, 5)
    fish += path("M -83 22 Q -72 39 -64 54", "none", "#F4D49A", 3, 'opacity=".5"')
    # scallion + chili on top
    fish += scallions([(-26, -71, 8, 20), (74, -53, 7, -20), (136, -20, 6, 20)])
    fish += chili(96, 44, 44, -16, "#E74721", 0.85)
    out += g(fish, 248, 258, -17)
    out += _lemon_wedge(381, 366, 0.68, 25)
    out += scallions([(125, 386, 9, 20), (339, 185, 8, -20), (153, 238, 7, 25)])
    out += garlic_bits([(142, 402), (388, 259)], 6, 10)
    return out


def _small_fish(fill="gFishSmall"):
    s = path("M 98 3 C 70 -24 23 -37 -14 -32 C -45 -29 -66 -15 -84 3 C -67 17 -42 34 -5 36 C 25 38 67 26 99 8 Z", f"url(#{fill})", INK, 6)
    s += path("M 88 3 C 98 -13 110 -30 128 -40 C 119 -19 116 -6 117 4 C 117 16 123 31 131 44 C 110 32 96 19 86 10 Z", "url(#gWoodDark)", INK, 5)
    s += path("M -26 -32 Q 4 -53 35 -34 Q 11 -27 -26 -32 Z", "#E8B66B", INK, 4)
    s += circ(-76, -8, 9, "#FFF4D3", INK, 3) + circ(-78, -8, 4.5, "#2A1710")
    s += path("M -83 7 Q -69 9 -59 5", "none", INK, 3, 'opacity=".65"')
    for k in range(3):
        x = -45 + k * 37
        s += path(f"M {x} -29 Q {x + 15} 0 {x - 3} 30", "none", "#8D5122", 4.5, 'opacity=".52"')
    s += highlight(-18, -20, 34, 7, -8, 0.34)
    s += specks([(-22, 12, 0), (16, -8, 0), (38, 21, 0), (-42, -6, 0)], "#FFECBC", 3, 2, 0.85)
    return s


def capelin() -> str:
    out = shadow(256, 448, 185, 24) + plate(256, 388, 224, 114, "gPlate")
    stick = g(wood_stick(-224, 14, 230, -13, 15) + g(rect(-16, -11, 36, 22, 10, "#FFF4DF", INK, 4), 235, -17, -26), 256, 285, -20)
    out += stick
    out += g(_small_fish(), 266, 213, 6, 0.78)
    out += g(_small_fish(), 238, 295, -8, 0.85)
    out += g(_small_fish(), 316, 359, 10, 0.77)
    out += _lemon_wedge(393, 418, 0.57, 20)
    out += scallions([(122, 395, 7, 20), (388, 165, 7, 25), (304, 168, 6, 20)])
    out += garlic_bits([(140, 264), (389, 321)], 6, 9)
    out += sesame(127, 344, 10, 0.9) + sesame(348, 240, -15, 0.9) + sesame(214, 405, 20, 0.9)
    return out


def _rib(y, rot=0, scale=1.0, grad="gMeatRed"):
    s = ""
    # bone lane behind
    s += rect(-193, -17, 386, 34, 17, "url(#gCream)", INK, 5)
    s += circ(-189, 0, 18, "url(#gCream)", INK, 5) + circ(189, 0, 18, "url(#gCream)", INK, 5)
    # glazed rib meat
    s += path(
        "M -160 -30 C -89 -51 52 -48 143 -29 C 172 -20 178 12 153 32 "
        "C 101 50 52 48 9 40 C -42 37 -97 45 -143 29 C -179 16 -180 -16 -160 -30 Z",
        f"url(#{grad})", INK, 7,
    )
    s += path("M -137 -22 C -68 -35 63 -32 135 -19", "none", "#FFD89C", 9, 'opacity=".4"')
    s += highlight(-64, -23, 39, 10, -3, 0.27)
    for sx in (-95, -16, 64, 123):
        s += path(f"M {sx} -31 Q {sx + 15} -2 {sx - 3} 28", "none", "#541B0D", 5, 'opacity=".5"')
    # sticky glaze drips
    s += path("M 77 35 Q 92 62 110 47 Q 116 39 127 32 Z", "url(#gSauceGold)", "#98551D", 3)
    s += seeds([(-124, 4, 20), (-75, -12, 0), (-30, 20, 10), (15, -16, -20), (48, 21, 0), (109, -3, 20), (136, 17, 0)])
    s += scallions([(-118, -16, 6, 20), (-48, 29, 6, 15), (12, 0, 6, -15), (84, 24, 5, 25)])
    return g(s, 256, y, rot, scale)


def ribs() -> str:
    out = shadow(256, 448, 189, 24)
    out += g(rect(-203, -150, 406, 316, 48, "url(#gWoodDark)", "#4E2B11", 7), 256, 277, -4)
    out += g(rect(-185, -134, 370, 282, 35, "none", "#B98044", 5, 'opacity=".5"'), 256, 277, -4)
    # glossy honey glaze pool
    out += ell(250, 378, 151, 27, "url(#gSauceDark)", None, 0, 'opacity=".5"')
    out += _rib(212, 3, 0.9) + _rib(283, -5, 1.0) + _rib(355, 4, 0.95) + _rib(420, -2, 0.77)
    out += garlic_bits([(141, 336), (358, 401), (402, 193)], 6, 9)
    out += chili(384, 218, 40, 20, "#E74721", 0.8) + chili(128, 415, 39, -20, "#E74721", 0.8)
    out += scallions([(119, 290, 8, 25), (384, 370, 7, -20), (256, 154, 7, 15), (281, 440, 7, 20)])
    return out


def toast() -> str:
    out = shadow(256, 453, 183, 24) + plate(256, 398, 224, 110, "gPlate")
    def one():
        s = path(
            "M -157 -106 Q -157 -139 -124 -147 Q -38 -165 44 -152 Q 126 -146 150 -112 "
            "Q 165 5 153 110 Q 148 146 112 153 Q 28 163 -65 152 Q -143 146 -156 106 Q -167 2 -157 -106 Z",
            "url(#gGoldDeep)", "#6A3B17", 8,
        )
        s += path(
            "M -131 -99 Q -127 -123 -100 -126 Q -27 -140 38 -131 Q 108 -126 126 -99 "
            "Q 137 5 129 99 Q 124 124 96 129 Q 24 136 -55 128 Q -118 124 -128 96 Q -138 3 -131 -99 Z",
            "url(#gCream)", "#C78A36", 4,
        )
        # toasted spots & grill marks
        for px, py, rx, ry, op in [(-74, -70, 38, 20, .22), (49, -41, 30, 45, .16), (-25, 65, 49, 19, .28), (78, 73, 23, 15, .3), (-91, 62, 15, 23, .2)]:
            s += ell(px, py, rx, ry, "#BA7A33", None, 0, f'opacity="{op}"')
        for sx in (-55, 19, 97):
            s += path(f"M {sx} -113 Q {sx + 22} -14 {sx - 5} 113", "none", "#B57D3E", 6, 'opacity=".35"')
        # butter pat melting at centre
        s += g(rect(-42, -32, 84, 71, 15, "url(#gGold)", "#A16222", 5) + ell(-11, -12, 17, 9, "#FFFAD3", None, 0, 'opacity=".5" transform="rotate(-20)"'), 3, -12, -8)
        s += path("M -41 30 Q -63 62 -72 36 Q -78 15 -62 9 Z", "url(#gGold)", "#A16222", 4)
        s += path("M 34 22 Q 56 63 70 35 Q 76 13 55 8 Z", "url(#gGold)", "#A16222", 4)
        s += seeds([(-91, -74, 20), (66, -89, -15), (-99, 92, 0), (103, 34, 15)])
        s += scallions([(-91, -29, 7, 25), (84, -29, 7, -15), (12, 97, 6, 15)], "#79B643")
        return s
    out += g(one(), 323, 223, 17, 0.78)
    out += g(one(), 229, 284, -7, 0.95)
    out += chili(382, 402, 43, 20, "#E74721", 0.77) + scallions([(121, 388, 7, 20), (390, 162, 7, 20)])
    return out


def sweetpotato() -> str:
    out = shadow(256, 452, 180, 24)
    out += g(rect(-189, -118, 378, 240, 44, "url(#gWoodLight)", "#8C5528", 6), 256, 303, 5)
    # steam behind the split
    out += steam(177, 227, 0.65, "#FFFFFF", 0.5) + steam(319, 214, 0.55, "#FFFFFF", 0.38)
    local = ""
    local += path(
        "M -188 -37 C -177 -111 -98 -163 9 -155 C 116 -153 190 -96 201 -21 "
        "C 213 57 148 124 40 143 C -63 158 -164 117 -190 50 C -198 23 -199 -9 -188 -37 Z",
        "url(#gSweetPotato)", "#49172C", 8,
    )
    local += path(
        "M -149 -41 C -137 -91 -76 -119 -1 -111 C 79 -109 137 -64 145 -13 "
        "C 155 38 108 76 31 88 C -43 101 -113 73 -143 22 C -153 3 -156 -20 -149 -41 Z",
        "url(#gEgg)", "#9F4B16", 7,
    )
    local += path("M -125 -36 C -102 -73 -46 -94 4 -88 C 54 -83 98 -60 113 -26", "none", "#FFF7C0", 11, 'opacity=".43"')
    local += path("M -109 29 Q -46 60 35 49 Q 89 40 116 -1", "none", "#C9661F", 6, 'opacity=".45"')
    # glowing split edge with sour/sweet sugar
    local += path("M -135 -38 C -110 -66 -62 -86 -12 -84 C 46 -85 91 -59 113 -27", "none", "#8B3F17", 6, 'opacity=".5"')
    local += ell(-44, -18, 54, 28, "url(#gGold)", None, 0, 'opacity=".72" transform="rotate(-11 -44 -18)"')
    local += ell(-72, -27, 30, 10, "#FFF8C3", None, 0, 'opacity=".55"')
    # butter pat & glossy honey
    local += g(rect(-27, -36, 57, 47, 12, "url(#gGold)", "#9F5C18", 4) + ell(-9, -22, 12, 5, "#FFFCDD", None, 0, 'opacity=".55"'), 22, 15, 12)
    local += path("M 44 42 Q 57 88 65 53 Q 74 31 61 21 Z", "url(#gGold)", "#A8621B", 3)
    local += path("M -93 38 Q -85 67 -77 46 Q -73 30 -83 24 Z", "url(#gGold)", "#A8621B", 3)
    local += specks([(-109, -18, 0), (54, 61, 0), (109, 16, 0), (-42, 73, 0), (-143, 32, 0), (79, -51, 0)], "#4F1D2E", 5, 2.4, 0.45)
    local += seeds([(-99, 9, 15), (-12, -71, 0), (59, -36, 20), (87, 36, -10), (-54, 55, 20), (20, 78, 0)])
    local += scallions([(-116, -8, 7, 20), (-51, 58, 6, -15), (85, -25, 7, 20)])
    out += g(local, 256, 266, -21)
    out += garlic_bits([(135, 385), (380, 199)], 5, 8)
    return out


def marshmallow() -> str:
    out = shadow(256, 452, 176, 23)
    out += g(rect(-189, -124, 378, 248, 42, "url(#gWoodLight)", "#8C5528", 6), 256, 295, -9)
    local = wood_stick(-234, 12, 234, -8, 17)
    for i, (x, rot, col) in enumerate([(-151, -8, "#FFF7E2"), (-47, 6, "#FFEFCB"), (62, -5, "#FFF8E8"), (160, 8, "#FFEBC4")]):
        m = rect(-48, -53, 96, 106, 39, "url(#gCream)", "#80512D", 6)
        m += ell(-8, -25, 27, 22, "url(#gToasted)", None, 0, 'opacity=".86"')
        m += ell(11, 26, 29, 18, "#C98740", None, 0, 'opacity=".55"')
        m += path("M -28 -28 Q -6 -39 22 -24", "none", "#FFFCEB", 8, 'opacity=".6"')
        m += specks([(-23, -5, 0), (18, 12, 0), (-12, 30, 0)], "#9B5B24", 4, 2.4, 0.4)
        m += path("M 10 49 Q 13 72 24 50 Q 30 37 21 32 Z", "url(#gCream)", "#875831", 3)
        local += g(m, x, 0, rot)
    out += g(local, 256, 267, -37)
    out += garlic_bits([(122, 387), (401, 237)], 5, 8)
    out += seeds([(137, 169, 20), (357, 395, 20), (206, 381, 0), (318, 156, 0)])
    out += chili(131, 273, 37, -18, "#E74721", 0.72)
    return out


# ---------------------------------------------------------------------------
# Oil-braised prawn family
# ---------------------------------------------------------------------------
def _cubic(p0, p1, p2, p3, t):
    mt = 1 - t
    x = mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0]
    y = mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1]
    dx = 3 * mt * mt * (p1[0] - p0[0]) + 6 * mt * t * (p2[0] - p1[0]) + 3 * t * t * (p3[0] - p2[0])
    dy = 3 * mt * mt * (p1[1] - p0[1]) + 6 * mt * t * (p2[1] - p1[1]) + 3 * t * t * (p3[1] - p2[1])
    return x, y, dx, dy


def _prawn(
    x, y, scale=1.0, rot=0, *, light=False, char=False, flip=False, outline=True,
    grad=None, tail_grad="gPrawnTail", antennae=True, legs=True, claws=False,
):
    """A plump curled whole-prawn sticker drawn from one C-shaped spine."""
    seg1 = [(-82, -17), (-27, -72), (65, -67), (117, -5)]
    seg2 = [(117, -5), (147, 37), (122, 78), (75, 95)]
    curve = "M -82 -17 C -27 -72 65 -67 117 -5 C 147 37 122 78 75 95"
    grad = grad or ("gPrawnLight" if light else "gPrawn")
    ink = "#5B2112"
    p = ""
    # long antennae behind the carapace
    ant = "#D6572D"
    if antennae:
        p += path("M -145 -43 C -172 -66 -196 -85 -222 -93", "none", ink, 5)
        p += path("M -145 -43 C -172 -66 -196 -85 -222 -93", "none", ant, 2.7)
        p += path("M -136 -26 C -167 -33 -195 -37 -220 -39", "none", ink, 5)
        p += path("M -136 -26 C -167 -33 -195 -37 -220 -39", "none", ant, 2.6)
    # little legs under the head
    if legs:
        for d in [
            "M -101 29 Q -141 56 -135 94",
            "M -83 37 Q -108 66 -86 105",
            "M -58 39 Q -71 74 -47 102",
            "M 50 48 Q 47 83 71 99",
            "M 76 67 Q 82 101 108 113",
        ]:
            p += path(d, "none", ink, 8) + path(d, "none", "#E85528", 4)
    if claws:
        # crayfish: two chunky pincers raised forward, drawn before the carapace
        for d in ("M -109 -43 Q -149 -90 -182 -105", "M -119 -21 Q -165 -53 -195 -40"):
            p += path(d, "none", ink, 27) + path(d, "none", "url(#gRedDeep)", 18)
            p += path(d, "none", "#FFB67B", 4, 'opacity=".4" transform="translate(-2 -5)"')
        # pincer 1 (top-left)
        p += path("M -182 -105 C -207 -137 -192 -178 -159 -184 C -171 -160 -158 -137 -168 -113 Z", "url(#gRedDeep)", ink, 6)
        p += path("M -180 -103 C -211 -97 -224 -127 -210 -153 C -199 -134 -181 -133 -170 -121 Z", "url(#gRed)", ink, 6)
        p += path("M -177 -110 Q -197 -140 -171 -163", "none", "#FFB67B", 4, 'opacity=".42"')
        # pincer 2 (lower-left)
        p += path("M -195 -40 C -231 -58 -247 -16 -215 8 C -220 -13 -208 -27 -193 -22 Z", "url(#gRedDeep)", ink, 6)
        p += path("M -193 -38 C -220 -24 -239 -47 -228 -70 C -217 -56 -201 -57 -188 -55 Z", "url(#gRed)", ink, 6)
        p += path("M -198 -43 Q -219 -44 -220 -61", "none", "#FFB67B", 4, 'opacity=".4"')
        # little spikes on the back of the carapace
        p += path("M -88 -64 L -81 -80 L -70 -64 M -52 -70 L -40 -85 L -32 -66 M -9 -59 L 6 -72 L 9 -48", "#C33E29", ink, 4)
    # tail fan (three soft lobes)
    fan = path("M 0 -4 C 16 -40 55 -45 82 -24 C 64 -9 33 -2 0 -4 Z", f"url(#{tail_grad})", ink, 5)
    fan += path("M 0 0 C 27 -12 64 -8 93 4 C 66 15 25 17 0 0 Z", f"url(#{tail_grad})", ink, 5)
    fan += path("M 0 4 C 21 11 49 31 60 58 C 34 49 11 28 0 4 Z", f"url(#{tail_grad})", ink, 5)
    fan += path("M 26 -22 Q 48 -28 65 -20 M 30 1 Q 53 1 72 4", "none", "#FFD3A7", 4, 'opacity=".5"')
    p += g(fan, 73, 94, 150)
    # main C-curved body
    if outline:
        p += path(curve, "none", ink, 86)
    p += path(curve, "none", f"url(#{grad})", 72)
    # body shading + glossy strip
    p += path(curve, "none", "#9F2A14", 20, 'opacity=".24" transform="translate(0 19)"')
    p += path(curve, "none", "#FFE1A9", 11, 'opacity=".42" transform="translate(-8 -17)"')
    # belly shell segment lines crossing the curved abdomen
    for seg, ts in ((seg1, (0.52, 0.68, 0.84, 0.97)), (seg2, (0.18, 0.4, 0.63, 0.84))):
        for t in ts:
            px, py, dx, dy = _cubic(*seg, t)
            ln = math.hypot(dx, dy) or 1
            nx, ny = -dy / ln, dx / ln
            a = (px - nx * 32, py - ny * 32)
            b = (px + nx * 32, py + ny * 32)
            p += path(f"M {a[0]:.1f} {a[1]:.1f} Q {px + dx * .05:.1f} {py + dy * .05:.1f} {b[0]:.1f} {b[1]:.1f}", "none", "#9B2815", 5, 'opacity=".62"')
            p += path(f"M {px - nx * 20 - 3:.1f} {py - ny * 20 - 2:.1f} L {px - nx * 31 - 3:.1f} {py - ny * 31 - 2:.1f}", "none", "#FFE2B4", 3, 'opacity=".4"')
    # head carapace (covers the left end of the curved body)
    p += path(
        "M -140 -22 C -133 -59 -84 -80 -42 -66 C -8 -55 9 -26 -3 7 "
        "C -16 37 -58 54 -96 43 C -125 35 -146 9 -140 -22 Z",
        f"url(#{grad})", ink, 7,
    )
    p += path("M -124 -24 C -111 -50 -75 -62 -45 -54", "none", "#FFE0AC", 8, 'opacity=".42"')
    p += path("M -127 -8 C -117 -41 -79 -57 -49 -47", "none", "#6B1D11", 4, 'opacity=".3"')
    # pointed rostrum
    p += path("M -122 -30 L -172 -45 L -139 -6 Z", f"url(#{grad})", ink, 5)
    p += path("M -131 -26 L -160 -36", "none", "#FFE2B0", 3.5, 'opacity=".52"')
    # eye
    p += circ(-95, -20, 15, "#FFF6E4", ink, 4)
    p += circ(-98, -20, 8, "#231610")
    p += circ(-100.5, -23, 2.8, "#FFFFFF")
    # gill arc
    p += path("M -64 -43 C -72 -16 -65 13 -47 31", "none", "#8F2412", 5, 'opacity=".52"')
    # several tiny swimmerets on the underside of the abdomen
    for sx, sy in [(9, -20), (41, -26), (75, -20)]:
        p += path(f"M {sx} {sy} Q {sx + 11} {sy + 26} {sx + 31} {sy + 28}", "none", ink, 5)
        p += path(f"M {sx} {sy} Q {sx + 11} {sy + 26} {sx + 31} {sy + 28}", "none", "#F17836", 2.6)
    if light:
        p += path(curve, "none", "#FFF3DA", 8, 'opacity=".34" transform="translate(-7 -16)"')
    if char:
        # grill cross-hatch marks on carapace and abdomen
        p += g(ell(0, 0, 16, 37, "#3A170C", None, 0, 'opacity=".5"'), -82, -9, 28)
        p += g(ell(0, 0, 14, 39, "#3A170C", None, 0, 'opacity=".45"'), 14, -48, 72)
        p += g(ell(0, 0, 12, 37, "#3A170C", None, 0, 'opacity=".4"'), 106, 52, 15)
        p += path(curve, "none", "#FFE3AA", 3, 'opacity=".36" transform="translate(-4 -10)"')
    # white sesame / chopped scallion bits are placed per-dish by the caller
    if flip:
        p = f'<g transform="scale(-1 1)">{p}</g>'
    return g(p, x, y, rot, scale)


def _plate_base(grad="gPlate", rim="#FFFDF5", ring=True):
    return plate(256, 378, 220, 126, grad=grad, rim=rim, ring=ring)


def plate_dish(variant: str) -> str:
    """Nine styles of whole prawns, from signature 油焖 to 白灼 and 啤酒焖虾."""
    out = shadow(256, 462, 190, 24)
    light = variant == "boiled"
    char = variant == "saltpepper"
    if variant == "spicy":
        out += plate(256, 379, 223, 128, grad="gPlateDark", rim="#5E5F63", ring=False)
    elif variant == "beer":
        out += plate(256, 380, 223, 128, grad="gWoodDark", rim="#D19A58", ring=True)
    elif variant == "boiled":
        out += plate(256, 380, 224, 127, grad="gPlateCool", rim="#F8FFFF", ring=True)
    elif variant == "saltpepper":
        out += plate(256, 381, 221, 126, grad="gPlateDark", rim="#535156", ring=False)
    else:
        out += _plate_base()

    # sauce / oil pools suit the style of cooking
    sauce = {
        "signature": ("gSauceDark", 173, 92, 0.96),
        "red": ("gSauceRed", 173, 94, 0.95),
        "sweetsour": ("gSauceOrange", 170, 92, 0.95),
        "spicy": ("gSauceRed", 173, 93, 0.95),
        "saltpepper": ("gOil", 154, 78, 0.32),
        "garlic": ("gSauceGold", 171, 92, 0.94),
        "scallion": ("gSauceGold", 164, 88, 0.88),
        "boiled": ("gOil", 157, 80, 0.22),
        "beer": ("gSauceOrange", 170, 91, 0.95),
    }[variant]
    sg, srx, sry, sop = sauce
    out += ell(256, 369, srx, sry, f"url(#{sg})", None, 0, f'opacity="{sop}"')
    out += ell(255, 366, srx - 18, sry - 13, "none", "#FFE5B5", 5, 'opacity=".2"')
    out += path("M 106 353 Q 250 440 410 348", "none", "#FFE8B1", 6, 'opacity=".25"')

    # four plump prawns wreathing the plate
    placements = [
        (204, 303, -15, 0.60, False),
        (314, 305, 56, 0.57, False),
        (319, 371, 122, 0.57, True),
        (189, 378, 192, 0.59, True),
    ]
    for n, (px, py, rot, sc, fl) in enumerate(placements):
        # the pale boiled prawns stay un-charred, everything else gets a little flame kiss
        out += _prawn(px, py, sc, rot, light=light, char=(char or (n in (1, 3) and variant in ("signature", "beer", "sweetsour"))), flip=fl)

    # glaze shine sweeping over the shell
    if variant in ("signature", "red", "sweetsour", "beer"):
        out += path("M 162 277 C 214 246 283 251 331 283", "none", "#FFD8A2", 6, 'opacity=".56"')
        out += path("M 323 343 C 355 357 368 383 356 408", "none", "#FFE9C5", 5, 'opacity=".42"')
    #大蒜 / 姜 / 葱 / 干辣椒 / 花椒等配料
    out += garlic_bits([(160, 321), (260, 304), (340, 326), (263, 430), (352, 398), (167, 388)], 6, 11)
    if variant == "signature":
        out += scallions([(231, 264, 10, 20), (300, 284, 9, -20), (350, 345, 8, 25), (255, 370, 9, 10), (180, 349, 8, -20), (294, 412, 9, 20)], "#83C448")
        out += path("M 194 332 Q 228 362 208 393", "none", "#FFE8A9", 5, 'opacity=".4"')
        out += specks([(229, 334, 0), (283, 387, 0), (316, 305, 0), (189, 300, 0)], "#F4B33C", 4, 2.7, 0.8)
        out += seeds([(164, 300, 10), (299, 268, 20), (381, 361, -20), (246, 417, 20), (142, 385, 0)])
        out += chili(367, 274, 42, 20, "#E74721", 0.9)
    elif variant == "red":
        out += scallions([(199, 267, 9, 20), (292, 280, 9, -15), (342, 343, 8, 20), (229, 404, 9, 10), (174, 360, 8, 35), (293, 430, 8, -20)], "#83C448")
        out += gems([(163, 329), (265, 288), (346, 383), (215, 415)], "#F6C34E", 8, 6)
        out += chili(362, 295, 43, 10, "#E74721", 0.92) + chili(141, 322, 38, -28, "#E74721", 0.85)
        out += seeds([(181, 391, 20), (267, 421, -15), (327, 288, 20), (292, 340, -10), (227, 281, 20)])
    elif variant == "sweetsour":
        out += scallions([(228, 269, 8, 15), (321, 290, 8, 20), (315, 404, 8, 15), (174, 355, 8, 20)], "#83C448")
        out += path("M 162 333 C 213 378 306 382 360 337", "none", "#FFF0B2", 7, 'opacity=".57"')
        out += path("M 191 312 Q 243 290 298 303", "none", "#FFE6A8", 5, 'opacity=".55"')
        out += seeds([(165, 308, 20), (221, 282, 0), (283, 273, 20), (355, 312, 0), (380, 365, -20), (285, 421, 15), (191, 409, 15), (144, 380, 20)])
        out += gems([(211, 340), (334, 389), (260, 267)], "#F7CB5A", 8, 7)
    elif variant == "spicy":
        out += "".join(chili(x, y, ln, rt, "#E33420", sc) for x, y, ln, rt, sc in [(177, 275, 67, -28, 1), (351, 286, 68, 22, 1), (353, 373, 56, 65, .9), (244, 435, 62, 5, .95), (146, 360, 52, -52, .85), (267, 260, 45, 8, .8)])
        out += specks([(212, 307, 0), (258, 325, 0), (307, 342, 0), (271, 368, 0), (182, 392, 0), (331, 316, 0), (226, 389, 0), (295, 279, 0)], "#4D160F", 4.4, 3.2, 0.9)
        out += scallions([(232, 298, 9, 20), (300, 317, 8, 15), (318, 385, 8, -20), (209, 360, 8, 25), (249, 413, 8, 20), (170, 325, 8, 15)], "#83C448")
        out += seeds([(186, 305, 20), (265, 348, 0), (334, 355, 20), (276, 404, 20), (157, 384, 0)])
    elif variant == "saltpepper":
        out += specks([(169, 292, 0), (221, 278, 0), (283, 289, 0), (337, 309, 0), (369, 370, 0), (291, 419, 0), (214, 409, 0), (158, 361, 0), (252, 342, 0), (313, 355, 0)], "#FFF4CC", 5, 3, 0.9)
        out += specks([(188, 313, 0), (246, 297, 0), (301, 315, 0), (342, 339, 0), (329, 395, 0), (267, 399, 0), (196, 379, 0), (224, 432, 0)], "#FFD45E", 5, 3.2, 0.92)
        out += gems([(160, 336), (264, 279), (354, 356), (238, 397)], "#E84A2A", 8, 6) + gems([(193, 396), (301, 297), (330, 405), (250, 357)], "#79C34D", 8, 6)
        out += garlic_bits([(205, 287), (295, 360), (179, 376), (356, 318), (240, 425)], 6, 11)
        out += scallions([(223, 279, 7, 20), (311, 336, 8, -15), (301, 412, 7, 25), (173, 345, 7, 15)], "#83C448")
    elif variant == "garlic":
        out += garlic_bits([(144, 318), (175, 288), (214, 279), (252, 298), (290, 270), (329, 299), (371, 336), (353, 391), (312, 417), (267, 393), (224, 421), (175, 391), (254, 350), (322, 352), (209, 342)], 7, 14)
        out += path("M 124 352 Q 171 417 256 427 Q 335 423 386 355", "none", "#FFDF88", 6, 'opacity=".45"')
        out += scallions([(196, 311, 8, 20), (272, 284, 8, -15), (334, 310, 8, 20), (293, 400, 8, 15), (208, 397, 8, -20), (163, 361, 7, 25)], "#78BB42")
        out += seeds([(213, 281, 20), (333, 341, 0), (274, 428, 15), (152, 368, 20), (363, 394, 0)])
    elif variant == "scallion":
        out += scallions([(147, 318, 12, 20), (198, 278, 11, -15), (271, 270, 12, 15), (330, 287, 11, 25), (375, 346, 11, -20), (345, 403, 12, 20), (275, 427, 12, 5), (201, 407, 11, -20), (157, 372, 11, 25), (252, 342, 10, 20), (303, 355, 10, 15)], "#86C64A")
        out += path("M 135 364 C 189 419 306 433 379 371", "none", "#FFE49A", 6, 'opacity=".42"')
        out += garlic_bits([(230, 310), (338, 329), (184, 337), (288, 398)], 5, 9)
        out += seeds([(167, 294, 20), (277, 301, 0), (351, 372, 15), (235, 414, 20), (128, 382, 0)])
    elif variant == "boiled":
        out += g(rect(-27, -13, 54, 26, 11, "url(#gGold)", "#A36928", 4), 176, 283, 25)
        out += g(rect(-26, -12, 52, 24, 11, "url(#gGold)", "#A36928", 4), 330, 405, 35)
        out += scallions([(204, 283, 10, 20), (275, 275, 9, -20), (332, 303, 9, 20), (349, 372, 9, 15), (286, 421, 9, -20), (213, 405, 9, 20), (168, 352, 8, 20)], "#82C44A")
        out += garlic_bits([(216, 318), (308, 330), (269, 398), (353, 337), (172, 389)], 6, 11)
        out += seeds([(163, 307, 20), (256, 266, 0), (337, 348, 15), (241, 430, -20), (152, 390, 20)])
        out += chili(286, 316, 39, 15, "#E74721", 0.75)
        out += steam(149, 246, 0.55, "#FFFFFF", 0.42) + steam(336, 242, 0.47, "#FFFFFF", 0.31)
    elif variant == "beer":
        # amber sauce, scallion, a few white foam bubbles and gentle steam
        out += scallions([(209, 281, 9, 20), (281, 273, 9, -20), (341, 304, 8, 20), (355, 366, 8, 20), (278, 424, 9, 15), (203, 404, 8, -20), (165, 349, 8, 20)], "#83C448")
        for fx, fy, fr in [(141, 323, 11), (157, 311, 7), (371, 342, 10), (353, 333, 6), (207, 439, 9), (223, 435, 6), (311, 279, 7), (321, 274, 5), (181, 288, 6)]:
            out += circ(fx, fy, fr, "#FFF9E8", "#B67B39", 2, 'opacity=".92"')
        out += garlic_bits([(173, 355), (259, 306), (343, 396), (217, 428), (315, 350)], 6, 11)
        out += path("M 151 361 Q 236 427 361 354", "none", "#FFF1B9", 6, 'opacity=".5"')
        out += seeds([(166, 293, 20), (264, 284, 0), (348, 328, 20), (274, 400, 0), (137, 359, 20)])
        out += steam(169, 258, 0.55, "#FFFFFF", 0.42) + steam(332, 244, 0.51, "#FFFFFF", 0.32)
    return out


def gems(points, color="#F6C34E", r=8, ry=6):
    """Sweet corn / pineapple / chilli-oil cubes used as garnish."""
    out = ""
    for i, (x, y) in enumerate(points):
        out += g(rect(-r, -ry, r * 2, ry * 2, 3.5, color, "#8B4A20", 2.5), x, y, (i * 47) % 160 - 80)
        out += g(rect(-r * .62, -ry * .75, r * .9, ry * .5, 2, "#FFF5BF", None, 0, 'opacity=".5"'), x, y, (i * 47) % 160 - 80)
    return out


def _tail_fan(x, y, rot, scale=1.0, grad="gPrawnTail"):
    fan = path("M 0 0 C 15 -36 54 -45 86 -25 C 68 -8 35 1 0 0 Z", f"url(#{grad})", INK, 5)
    fan += path("M 0 0 C 26 -12 66 -8 98 3 C 68 16 25 16 0 0 Z", f"url(#{grad})", INK, 5)
    fan += path("M 0 0 C 18 10 47 31 60 59 C 33 48 10 25 0 0 Z", f"url(#{grad})", INK, 5)
    fan += path("M 27 -22 Q 48 -29 68 -19 M 33 1 Q 57 1 78 4", "none", "#FFD3A7", 4, 'opacity=".5"')
    return g(fan, x, y, rot, scale)


def _butterfly_one(top: str = "garlic") -> str:
    """A large butterflied prawn with tail fanned open, topped with garlic/noodles/cheese."""
    s = ""
    # two orange tail fans at the top corners
    s += _tail_fan(-54, -128, -118, 0.62)
    s += _tail_fan(54, -128, 238, 0.62)
    # outer shell wings
    s += path(
        "M -157 28 C -170 -34 -132 -89 -72 -112 C -35 -127 -10 -104 0 -79 "
        "C 10 -104 35 -127 72 -112 C 132 -89 170 -34 157 28 C 123 82 67 104 0 106 "
        "C -67 104 -123 82 -157 28 Z",
        "url(#gPrawn)", INK, 8,
    )
    s += path("M -139 24 C -144 -26 -111 -75 -68 -95 C -29 -112 -5 -86 0 -61 C 5 -86 29 -112 68 -95 C 111 -75 144 -26 139 24 C 108 67 55 85 0 87 C -55 85 -108 67 -139 24 Z", "url(#gCream)", "#8F4925", 5)
    s += path("M -128 15 C -128 -23 -98 -66 -63 -82 C -29 -97 -9 -73 0 -49 C 9 -73 29 -97 63 -82 C 98 -66 128 -23 128 15", "none", "#FFE6B7", 6, 'opacity=".9"')
    # shell ridges & tail connection
    for k in range(-5, 6):
        s += path(f"M {k * 17} {100 - abs(k) * 4} Q {k * 27} 38 {k * 22} -34", "none", "#D66A2B", 3.5, 'opacity=".35"')
    # prawn head peeking beneath / at bottom as a little orange bulb
    s += ell(0, 95, 62, 43, "url(#gPrawnDeep)", INK, 7)
    s += ell(-17, 82, 22, 11, "#FFE0AB", None, 0, 'opacity=".4" transform="rotate(-14 -17 82)"')
    s += circ(-34, 96, 10, "#FFF2D8", INK, 3) + circ(-37, 96, 5, "#20130D")
    s += circ(34, 96, 10, "#FFF2D8", INK, 3) + circ(31, 96, 5, "#20130D")
    # central split seam
    s += path("M 0 -66 C -8 -18 -12 33 -1 93", "none", "#A6532B", 5, 'opacity=".6"')
    if top == "garlic":
        s += ell(0, 3, 118, 71, "url(#gSauceGold)", None, 0, 'opacity=".62" transform="rotate(2)"')
        s += garlic_bits([(-79, -50), (-42, -32), (-13, -52), (28, -38), (68, -49), (97, -15), (74, 16), (31, 4), (-12, 28), (-55, 7), (-88, 23), (37, 46), (-22, 56), (97, 54), (-75, 67), (9, 71)], 6, 13)
        s += scallions([(-92, -29, 8, 20), (-36, 1, 7, -15), (19, -17, 7, 20), (61, 45, 7, 20), (-51, 56, 7, -20), (98, 21, 7, 15)], "#78B841")
        s += chili(62, -69, 42, 15, "#E74721", 0.85)
        s += seeds([(-101, 1, 20), (-19, -40, 0), (47, -56, 20), (87, 71, 10), (-46, 74, 20)])
    elif top == "vermicelli":
        # glass noodles curling around and under the flesh
        for k in range(11):
            s += path(
                f"M {-128 + k * 6} {73 - k * 9} C {-97 + k * 13} {6 - k * 5} {-39 + k * 11} {57 - k * 10} {2 + k * 8} {23 - k * 3} "
                f"C {39 + k * 9} {-13 + k * 3} {85 - k * 3} {48 - k * 4} {137 - k * 3} {10 + k * 2}",
                "none", "#8E652F" if k % 3 == 0 else "#FFF0C5", 5 if k % 3 == 0 else 3.6, f'opacity="{.45 if k % 3 == 0 else .86}"',
            )
        s += garlic_bits([(-79, -48), (-31, -25), (-6, -58), (31, -37), (69, -52), (92, -10), (59, 25), (8, 23), (-49, 40), (-18, 66), (61, 66), (-81, 62), (97, 43)], 6, 12)
        s += scallions([(-97, -31, 8, 20), (-39, 2, 8, -15), (22, -13, 7, 20), (64, 38, 7, 20), (-52, 58, 7, 20), (96, 22, 8, 15), (35, 80, 7, 20)], "#77B941")
        s += chili(59, -67, 43, 18, "#E74721", 0.85)
        s += seeds([(-98, 4, 20), (-15, -41, 0), (46, -52, 20), (84, 68, 10), (-39, 75, 20)])
    else:  # cheese
        # golden melted cheese blanket with a few toasted spots
        s += path(
            "M -114 -10 C -110 -59 -69 -83 -28 -75 C 0 -97 45 -89 72 -65 C 109 -58 122 -19 113 16 "
            "C 125 42 88 68 51 61 C 22 82 -25 74 -45 57 C -91 59 -122 31 -114 -10 Z",
            "url(#gGold)", "#A96519", 6,
        )
        s += path("M -84 -25 C -66 -58 -28 -62 -2 -45 C 27 -67 79 -46 88 -8", "none", "#FFF8C4", 9, 'opacity=".6"')
        for fx, fy, rx, ry in [(-58, 6, 20, 12), (14, -19, 25, 12), (56, 25, 24, 12), (-12, 44, 23, 10), (79, -30, 11, 8)]:
            s += ell(fx, fy, rx, ry, "#CB7C24", None, 0, f'opacity=".4" transform="rotate(-15 {fx} {fy})"')
        s += ell(29, -31, 19, 9, "#E8AF3D", None, 0, 'opacity=".45"')
        s += garlic_bits([(-79, -44), (-44, -15), (-10, -51), (24, -52), (60, -48), (91, -12), (66, 28), (-63, 25), (-15, 16), (33, 47), (-15, 62), (95, 46)], 6, 11)
        s += scallions([(-84, -53, 7, 20), (-21, -11, 7, -15), (38, -12, 7, 20), (47, 66, 6, 20), (-75, 60, 6, 20)], "#78B841")
        s += chili(64, -73, 38, 20, "#E74721", 0.8)
    return s


def butterfly(variant: str) -> str:
    out = shadow(256, 452, 187, 24)
    if variant == "cheese":
        out += plate(256, 382, 223, 122, "gPlateCool")
    elif variant == "vermicelli":
        out += plate(256, 382, 223, 122, "gPlateBlue")
    else:
        out += plate(256, 382, 223, 122, "gPlate")
    # glass noodle nest for the steamed version
    if variant == "vermicelli":
        for k in range(7):
            out += path(f"M 89 {368 + k * 5} Q 177 {286 + k * 9} 266 {347 + k * 4} T 424 {357 - k * 4}", "none", "#F5E7C4", 5, 'opacity=".72"')
    out += g(_butterfly_one(variant), 318, 258, 18, 0.63)
    out += g(_butterfly_one(variant), 249, 304, -7, 0.78 if variant != "vermicelli" else 0.75)
    # finishing garnish on the plate
    out += garlic_bits([(127, 365), (386, 370), (372, 410), (158, 414)], 6, 11)
    out += scallions([(132, 392, 8, 20), (398, 348, 8, -20), (349, 429, 7, 20), (209, 177, 7, 15)], "#7DBB45")
    if variant == "garlic":
        out += chili(378, 196, 43, 22, "#E74721", 0.86)
    elif variant == "vermicelli":
        out += chili(372, 180, 42, 20, "#E74721", 0.86) + seeds([(144, 388, 10), (373, 387, -20)])
    elif variant == "cheese":
        out += seeds([(132, 354, 20), (364, 399, 0), (196, 188, 20)])
    return out


def _crawfish_unit():
    """A crayfish in local coordinates, complete with both claws."""
    p = _prawn(0, 0, 1, 0, grad="gRedDeep", tail_grad="gRed", claws=True)
    # a couple of red spice flecks on the shell
    p += sesame(-87, -4, 25, 0.9, "#FFE3A0") + sesame(12, 17, 20, 0.9, "#FFE3A0")
    return p


def crawfish(variant: str) -> str:
    out = shadow(256, 462, 191, 24)
    if variant == "garlic":
        out += plate(256, 380, 223, 127, "gPlate")
        sauce, sr = "gSauceGold", 0.95
    elif variant == "thirteen":
        out += plate(256, 380, 223, 127, "gPlateCool")
        sauce, sr = "gSauceDark", 0.95
    else:
        out += plate(256, 380, 222, 127, "gPlateDark", rim="#56555A", ring=False)
        sauce, sr = "gSauceRed", 0.96
    out += ell(256, 366, 175, 94, f"url(#{sauce})", None, 0, f'opacity="{sr}"')
    out += path("M 112 353 Q 256 440 400 345", "none", "#FFE6B0", 6, 'opacity=".24"')
    for px, py, rot, sc in [(211, 294, -21, 0.55), (322, 308, 60, 0.54), (278, 370, 138, 0.57), (178, 372, -111, 0.50)]:
        out += _prawn(px, py, sc, rot, grad="gRedDeep", tail_grad="gRed", claws=True, char=(variant == "thirteen" and rot == -21))
    # garnish around and on top
    if variant == "garlic":
        out += garlic_bits([(149, 321), (185, 286), (235, 290), (276, 302), (315, 282), (358, 315), (377, 365), (338, 399), (292, 415), (246, 414), (197, 405), (155, 378), (232, 345), (329, 350)], 7, 14)
        out += scallions([(154, 346, 9, 20), (264, 275, 9, -20), (350, 337, 9, 20), (314, 407, 9, 15), (183, 393, 9, -20), (257, 340, 9, 15), (307, 375, 8, 20)], "#80C346")
        out += seeds([(172, 310, 20), (300, 262, 0), (382, 367, 20), (265, 433, 0), (132, 386, 20)])
    elif variant == "thirteen":
        out += scallions([(196, 271, 9, 20), (290, 273, 8, -20), (365, 346, 8, 25), (327, 409, 8, 15), (212, 417, 8, -20), (157, 355, 8, 20)], "#80C346")
        for sx, sy, sz in [(162, 302, 1.0), (247, 259, .9), (355, 286, .95), (371, 373, .9), (287, 431, .95), (159, 373, .85), (237, 337, .8)]:
            out += g(path("M -7 -15 L 0 -29 L 7 -15 L 23 -12 L 8 0 L 14 17 L 0 8 L -14 17 L -8 0 L -23 -12 Z", "#75401B", INK, 2.5), sx, sy, 15, sz)
        out += specks([(184, 333, 0), (257, 315, 0), (318, 321, 0), (361, 376, 0), (233, 398, 0), (306, 390, 0), (281, 272, 0), (151, 390, 0)], "#3D1A0E", 4.5, 3, 0.85)
        out += chili(348, 253, 52, 25, "#E74721", 0.98) + chili(147, 276, 45, -25, "#E74721", 0.9)
        out += seeds([(168, 320, 20), (303, 287, 0), (360, 391, 20), (244, 419, 0), (133, 360, 0)])
    else:
        for x, y, ln, rt, sc in [(139, 293, 72, -28, 1), (188, 264, 63, -6, .9), (275, 250, 63, 15, .9), (366, 262, 68, 27, 1), (385, 331, 60, 57, .9), (378, 407, 60, 24, .95), (288, 437, 67, 6, .95), (183, 429, 65, -14, .9), (134, 370, 56, -50, .85)]:
            out += chili(x, y, ln, rt, "#E2331F", sc)
        out += specks([(166, 333, 0), (251, 316, 0), (335, 329, 0), (366, 384, 0), (274, 406, 0), (192, 388, 0), (316, 270, 0), (145, 365, 0), (235, 351, 0)], "#4F160E", 4.5, 3.2, 0.9)
        out += scallions([(197, 310, 8, 20), (285, 282, 8, -15), (338, 325, 8, 20), (315, 390, 8, 10), (237, 417, 8, 20), (165, 398, 8, -15)], "#80C346")
        out += seeds([(173, 297, 20), (298, 315, 0), (362, 357, 20), (248, 393, 0), (133, 383, 0)])
    return out


def prawn_skewer(variant: str) -> str:
    out = shadow(256, 456, 177, 24)
    out += g(rect(-211, -117, 422, 238, 43, "url(#gWoodLight)", "#8C5528", 6), 256, 297, -5)
    local = wood_stick(-238, 6, 238, -6, 17)
    # three whole grilled prawns, threaded in a row along the stick
    for i, (px, py, sc, fl) in enumerate([(-126, -2, 0.43, False), (0, 4, 0.47, True), (122, -2, 0.43, False)]):
        local += _prawn(px, py, sc, (-12 if i % 2 else 9), light=False, char=True, flip=fl, antennae=False, legs=False)
    out += g(local, 256, 271, -30)
    # flavour toppings
    if variant == "garlic":
        out += garlic_bits([(137, 324), (175, 265), (230, 220), (278, 268), (300, 326), (242, 386), (192, 391), (344, 236), (150, 384), (363, 336), (222, 291), (295, 287)], 6, 12)
        out += scallions([(121, 350, 8, 20), (213, 241, 8, -15), (313, 212, 8, 20), (352, 359, 8, 15), (217, 406, 8, -20), (264, 310, 8, 20), (316, 300, 7, 20)], "#7BBB44")
        out += chili(303, 181, 42, 24, "#E74721", 0.83)
        out += seeds([(157, 303, 20), (246, 247, 0), (345, 277, 20), (296, 357, 0), (175, 392, 20)])
    elif variant == "spicy":
        for x, y, ln, rt, sc in [(160, 311, 53, -23, .9), (238, 238, 50, 5, .85), (308, 190, 48, 25, .85), (331, 306, 52, 40, .9), (276, 378, 50, 20, .9), (169, 390, 48, -35, .85)]:
            out += chili(x, y, ln, rt, "#E33320", sc)
        out += specks([(149, 346, 0), (227, 294, 0), (304, 244, 0), (350, 329, 0), (273, 359, 0), (200, 383, 0), (253, 336, 0)], "#50170E", 4.2, 3, 0.85)
        out += scallions([(146, 286, 7, 20), (221, 246, 7, 15), (318, 236, 7, -20), (346, 339, 7, 20), (222, 400, 7, -15)], "#7BBB44")
        out += seeds([(169, 362, 20), (258, 286, 0), (323, 280, 20), (285, 383, 0), (168, 256, 20)])
    else:  # mala
        for x, y, ln, rt, sc in [(157, 306, 55, -25, .9), (222, 239, 51, -6, .86), (313, 193, 49, 25, .85), (328, 309, 51, 38, .9), (269, 382, 52, 18, .9), (171, 389, 48, -34, .85)]:
            out += chili(x, y, ln, rt, "#DD3420", sc)
        for x, y in [(169, 333), (209, 281), (264, 266), (304, 260), (348, 280), (349, 345), (298, 368), (242, 404), (190, 395), (240, 333), (294, 316), (201, 241)]:
            out += g(ell(0, 0, 8, 7, "#5A3016", "#2C140B", 2.5) + path("M -4 -2 Q 0 -5 4 -2", "none", "#B27A42", 2, 'opacity=".8"'), x, y, (x * 3) % 90)
        out += scallions([(129, 338, 7, 20), (215, 247, 7, -15), (323, 221, 8, 20), (351, 365, 7, 15), (207, 403, 7, -20)], "#7BBB44")
        out += seeds([(171, 290, 20), (238, 300, 0), (304, 232, 20), (318, 348, 0), (250, 377, 20)])
    out += _lemon_wedge(396, 398, 0.56, 20)
    return out


def _shrimp(x, y, scale=0.3, rot=0, flip=False):
    """A small peeled-style pink prawn used as a topping in egg, rice and tofu dishes."""
    return _prawn(x, y, scale, rot, light=True, antennae=False, legs=False, flip=flip)


def _egg_mound():
    s = path(
        "M -154 30 C -169 -14 -135 -57 -89 -68 C -54 -96 -5 -76 7 -57 "
        "C 37 -81 92 -81 119 -53 C 162 -41 171 0 146 33 C 117 63 62 78 2 74 "
        "C -53 78 -118 66 -154 30 Z",
        "url(#gEgg)", "#8F571D", 7,
    )
    s += path("M -121 19 C -111 -17 -76 -40 -39 -38 C -8 -46 25 -35 45 -11 C 76 -31 105 -20 119 6", "none", "#FFF4B2", 10, 'opacity=".6"')
    s += path("M -109 34 Q -32 -2 8 17 Q 47 37 109 5", "none", "#D88925", 5, 'opacity=".5"')
    s += path("M -62 -48 Q -12 -26 23 9 M 24 -40 Q 58 -23 79 2", "none", "#C27822", 5, 'opacity=".36"')
    s += highlight(-67, -18, 42, 17, -15, 0.42)
    return s


def _broccoli_floret(x, y, s=1.0, rot=0):
    f = path("M -14 43 Q -11 10 0 -4 Q 11 10 14 43 Z", "url(#gGreenDeep)", "#2B5A1B", 5)
    for cx, cy, r, fill in [(-35, -4, 26, "gBroccoli"), (-12, -33, 29, "gBroccoli"), (23, -31, 29, "gGreen"), (44, -2, 25, "gBroccoli"), (9, 3, 36, "gGreen")]:
        f += circ(cx, cy, r, f"url(#{fill})", "#285A1B", 5)
        f += circ(cx - r * .24, cy - r * .27, r * .25, "#DBF7A2", None, 0, 'opacity=".5"')
    for cx, cy, r in [(-28, 5, 5), (-8, -27, 6), (26, -25, 5), (36, 6, 4), (4, 16, 5)]:
        f += circ(cx, cy, r, "#3C8527", None, 0, 'opacity=".55"')
    return g(f, x, y, rot, s)


def egg(variant: str) -> str:
    out = shadow(256, 459, 188, 24)
    if variant == "steamed":
        out += bowl(256, 288, 180, 50, body="#8FBCB1", grad="gPlate", rim="#EDF9F4", broth="#FFEBAF")
        # smooth custard surface with soy swirl and a silky highlight
        out += ell(256, 290, 161, 37, "url(#gEgg)", "#BA7C2C", 4)
        out += ell(245, 280, 123, 24, "#FFF1B1", None, 0, 'opacity=".57"')
        out += path("M 135 297 C 207 278 268 310 376 284", "none", "#9A5B20", 6, 'opacity=".55"')
        out += path("M 176 299 Q 250 320 335 296", "none", "#7F481A", 4, 'opacity=".4"')
        out += _shrimp(200, 286, .31, -8) + _shrimp(291, 299, .29, 32, True) + _shrimp(248, 271, .25, 8)
        out += garlic_bits([(153, 284), (345, 293), (236, 302)], 5, 8)
        out += scallions([(168, 274, 8, 20), (231, 293, 7, -20), (321, 278, 8, 20), (292, 322, 7, 15), (207, 311, 7, 15)], "#7CBA44")
        out += seeds([(177, 309, 20), (324, 282, 0), (259, 317, 10)])
        out += steam(185, 236, 0.65, "#FFFFFF", 0.52) + steam(319, 222, 0.54, "#FFFFFF", 0.44)
        return out
    # shallow plate for the other four egg / veggie dishes
    if variant == "broccoli":
        out += plate(256, 379, 224, 125, "gPlate")
        out += _broccoli_floret(161, 266, .84, -18) + _broccoli_floret(354, 258, .85, 17)
        out += _broccoli_floret(313, 376, .77, -5) + _broccoli_floret(189, 363, .80, 22)
        out += _broccoli_floret(254, 211, .70, 2)
        out += ell(250, 311, 113, 55, "url(#gOil)", None, 0, 'opacity=".5"')
        out += _shrimp(214, 301, .33, -19) + _shrimp(296, 315, .35, 25) + _shrimp(257, 350, .30, 10, True)
        out += garlic_bits([(164, 323), (327, 272), (291, 389), (214, 411), (356, 366), (185, 226), (248, 236)], 6, 11)
        out += scallions([(141, 325, 8, 20), (320, 287, 8, -20), (345, 379, 7, 15), (207, 389, 8, 20)], "#80BE48")
        out += seeds([(190, 294, 10), (273, 303, 20), (332, 350, 0), (224, 363, 15), (291, 382, 0)])
        return out
    if variant == "tomato":
        out += plate(256, 379, 222, 125, "gPlate")
        out += ell(256, 362, 172, 89, "url(#gSauceRed)", "#8F2D1B", 4)
        out += path("M 106 357 Q 252 451 416 347", "none", "#FFD8A5", 6, 'opacity=".3"')
        # egg curds half-submerged in tomato sauce
        out += g(_egg_mound(), 203, 331, -8, 0.65) + g(_egg_mound(), 300, 303, 15, 0.69)
        out += _shrimp(223, 389, .33, 185, True) + _shrimp(317, 356, .30, -10) + _shrimp(261, 277, .30, 10)
        # tomato wedges
        out += g(path("M -38 12 Q -39 -28 0 -36 Q 39 -28 38 12 Q 0 33 -38 12 Z", "url(#gTomato)", "#8E2C1C", 5) + ell(-10, -14, 15, 10, "#FFD9B4", None, 0, 'opacity=".4"'), 145, 330, -20)
        out += g(path("M -36 12 Q -36 -26 0 -35 Q 36 -26 36 12 Q 0 30 -36 12 Z", "url(#gTomato)", "#8E2C1C", 5) + ell(-10, -15, 14, 9, "#FFD9B4", None, 0, 'opacity=".4"'), 363, 302, 20)
        out += scallions([(180, 280, 8, 20), (247, 306, 8, -15), (328, 318, 8, 20), (282, 392, 7, 10), (194, 379, 7, 20)], "#80BE48")
        out += garlic_bits([(258, 251), (173, 346), (337, 363), (248, 382)], 5, 9)
        out += seeds([(179, 320, 20), (292, 332, 0), (344, 380, 20), (243, 403, 10)])
        return out
    # soft / tricolor scrambled egg plate
    out += plate(256, 379, 224, 125, "gPlateCool" if variant == "tricolor" else "gPlate")
    out += g(_egg_mound(), 249, 312, -5, 1.01)
    out += _shrimp(209, 278, .31, -24) + _shrimp(303, 282, .32, 34) + _shrimp(253, 348, .31, 165, True) + _shrimp(299, 353, .25, 22)
    if variant == "tricolor":
        for i, (x, y, col) in enumerate([(158, 304, "#FFD44F"), (192, 348, "#FFD44F"), (330, 313, "#FFD44F"), (230, 236, "#FFD44F"), (296, 242, "#FFD44F"), (275, 379, "#FFD44F"), (178, 257, "#83C348"), (330, 365, "#83C348"), (236, 291, "#83C348"), (281, 322, "#83C348"), (211, 322, "#F38536"), (348, 286, "#F38536"), (242, 390, "#F38536"), (308, 255, "#F38536")]):
            if i < 6:
                out += ell(x, y, 11, 9, col, "#A16626", 2.5) + ell(x - 3, y - 2, 3.5, 2.5, "#FFF6C0", None, 0, 'opacity=".65"')
            elif i < 10:
                out += circ(x, y, 11, col, "#41832A", 2.5) + circ(x - 3, y - 3, 3.5, "#D5F5A3", None, 0, 'opacity=".55"')
            else:
                out += g(rect(-10, -9, 20, 18, 4, col, "#9C4B21", 2.5), x, y, i * 31 - 50)
    out += scallions([(209, 242, 8, 20), (320, 338, 8, -20), (264, 272, 7, 15), (180, 347, 7, 15), (295, 390, 7, -15)], "#7ABC43")
    out += garlic_bits([(162, 282), (337, 308), (223, 389), (286, 227)], 5, 8)
    if variant == "soft":
        out += path("M 163 361 Q 215 330 252 329", "none", "#FFF5C2", 7, 'opacity=".5"')
    out += seeds([(178, 309, 20), (259, 260, 0), (329, 298, 20), (233, 354, 15), (312, 372, 0)])
    out += steam(164, 250, 0.55, "#FFFFFF", 0.4) + steam(334, 239, 0.46, "#FFFFFF", 0.3)
    return out


def fried_rice() -> str:
    out = shadow(256, 451, 185, 23)
    out += bowl(256, 300, 191, 54, body="#F4EDE3", grad="gPlate", rim="#FFFFFF")
    # heaping golden rice mound
    mound = path(
        "M 98 296 C 94 248 133 207 188 193 C 230 171 282 184 312 209 "
        "C 362 214 403 250 410 299 C 348 329 168 333 98 296 Z",
        "url(#gRice)", "#8D632E", 7,
    )
    out += mound
    rng = random.Random(21)
    grains = ""
    for i in range(55):
        gx = rng.uniform(126, 382)
        gy = rng.uniform(205, 304)
        # keep grains inside the mound silhouette
        if ((gx - 254) / 148) ** 2 + ((gy - 283) / 67) ** 2 > 1.04:
            continue
        ang = rng.uniform(-70, 70)
        col = rng.choice(["#FFF9DB", "#FFE898", "#F6D87F", "#FFF2BE"])
        grains += g(ell(0, 0, rng.uniform(5, 9), rng.uniform(3, 4.5), col, "#C4974C", 1.2), round(gx, 1), round(gy, 1), round(ang, 1))
    out += grains
    # vegetables & egg bits
    for i in range(17):
        gx = rng.uniform(139, 371)
        gy = rng.uniform(215, 297)
        if ((gx - 254) / 146) ** 2 + ((gy - 278) / 73) ** 2 > 1:
            continue
        if i % 3 == 0:
            out += circ(gx, gy, rng.uniform(8, 10), "#79BF43", "#3C7C27", 2) + ell(gx - 2, gy - 2, 3.2, 2.3, "#D5F5A1", None, 0, 'opacity=".5"')
        elif i % 3 == 1:
            out += ell(gx, gy, 8, 7, "#FFD64F", "#B87923", 2) + ell(gx - 2, gy - 2, 2.8, 2.2, "#FFF8C5", None, 0, 'opacity=".65"')
        else:
            out += g(rect(-8, -7, 16, 14, 3, "#F28A3A", "#9A4F25", 2), gx, gy, i * 19)
    out += _shrimp(182, 286, .34, -20) + _shrimp(291, 250, .33, 30) + _shrimp(342, 310, .30, 8, True)
    out += scallions([(154, 252, 8, 20), (247, 213, 8, -15), (317, 229, 8, 20), (349, 279, 7, 10), (239, 317, 8, 20), (304, 312, 8, -20), (177, 310, 7, 15)], "#7FBE45")
    out += path("M 135 277 C 168 218 294 194 360 247", "none", "#FFF6C9", 8, 'opacity=".5"')
    out += steam(174, 186, 0.6, "#FFFFFF", 0.48) + steam(324, 174, 0.54, "#FFFFFF", 0.38)
    # chopsticks tucked to the right under the bowl rim
    out += g(rect(-12, -5, 234, 9, 4.5, "#7A421E"), 346, 422, -26) + g(rect(-8, -3, 226, 6, 3, "#D49A54"), 346, 421, -26)
    return out


def fried_noodles() -> str:
    out = shadow(256, 454, 191, 24) + plate(256, 381, 224, 125, "gPlate")
    # dark savoury sauce beneath the noodle mound
    out += ell(256, 349, 160, 87, "url(#gSauceDark)", None, 0, 'opacity=".38"')
    out += ell(256, 322, 155, 85, "url(#gNoodle)", "#6C3E1D", 6)
    rng = random.Random(58)
    noodles = ""
    for i in range(27):
        y0 = 238 + i * 5.4
        amp = 18 + (i % 4) * 9
        x0 = 111 + (i % 5) * 6
        x1 = 404 - (i % 4) * 7
        d = (
            f"M {x0} {y0 + 30} C {x0 + 60} {y0 - amp} {x0 + 108} {y0 + 28} {x0 + 88} {y0 + 2} "
            f"C {x0 + 117} {y0 - 42} {x0 + 178} {y0 + 33} {x0 + 154} {y0 + 5} "
            f"C {x0 + 182} {y0 - 35} {x0 + 247} {y0 + 47} {x1} {y0 + 4}"
        )
        col = ["#F4C173", "#E7A556", "#C8863D", "#FFD58F", "#F7BC6B"][i % 5]
        noodles += path(d, "none", "#6B391A", 11, 'opacity=".58"')
        noodles += path(d, "none", col, 7)
        if i % 3 == 0:
            noodles += path(d, "none", "#FFEAB4", 2.4, 'opacity=".58"')
    out += noodles
    # toppings: prawns, greens, carrots, corn
    out += _shrimp(188, 299, .32, -20) + _shrimp(281, 260, .34, 30) + _shrimp(330, 336, .32, 12, True)
    for i in range(15):
        fx = rng.uniform(138, 376)
        fy = rng.uniform(251, 359)
        if ((fx - 256) / 131) ** 2 + ((fy - 306) / 66) ** 2 > 1:
            continue
        if i % 3 == 0:
            out += g(rect(-9, -4, 29, 8, 4, "#83C24A", "#3B7628", 2), fx, fy, rng.uniform(-70, 70))
        elif i % 3 == 1:
            out += g(rect(-6, -6, 12, 12, 3, "#F88E3B", "#9C4D23", 2), fx, fy, rng.uniform(-55, 55))
        else:
            out += g(ell(0, 0, 12, 5, "#FFD65A", "#B77B28", 2), fx, fy, rng.uniform(-65, 65))
    out += scallions([(157, 258, 8, 20), (245, 228, 8, -15), (314, 243, 8, 20), (361, 291, 7, 10), (208, 346, 7, 15), (284, 364, 8, -20)], "#81C148")
    out += garlic_bits([(235, 284), (311, 314), (189, 337), (336, 264)], 5, 9)
    out += path("M 144 289 C 178 231 305 215 379 267", "none", "#FFE6AC", 7, 'opacity=".38"')
    out += steam(173, 190, 0.55, "#FFFFFF", 0.42) + steam(329, 188, 0.52, "#FFFFFF", 0.32)
    return out


def _tofu_cube(x, y, s=1.0, rot=0):
    c = path("M -47 -18 L 0 -41 L 47 -18 L 0 5 Z", "#FFFBE2", "#9F703B", 5)
    c += path("M -47 -18 L 0 5 L 0 50 Q -6 52 -14 49 L -44 30 Q -47 28 -47 24 Z", "#FFE6B6", "#9F703B", 5)
    c += path("M 47 -18 L 0 5 L 0 50 Q 6 52 14 49 L 44 30 Q 47 28 47 24 Z", "#F2D497", "#9F703B", 5)
    c += path("M -37 -18 L 0 -35 L 31 -19", "none", "#FFFFFF", 4, 'opacity=".6"')
    c += path("M -35 -5 L -37 24 M 37 -6 L 37 23", "none", "#C99956", 3, 'opacity=".45"')
    c += ell(-11, -11, 8, 4, "#FFF5C4", None, 0, 'opacity=".65"')
    return g(c, x, y, rot, s)


def shrimp_tofu() -> str:
    out = shadow(256, 458, 186, 24) + plate(256, 381, 224, 124, "gPlate")
    out += ell(256, 361, 175, 92, "url(#gSauceGold)", "#C1852C", 4)
    out += path("M 112 354 Q 252 442 410 345", "none", "#FFF2BE", 6, 'opacity=".42"')
    # tofu cubes arranged loosely in golden garlic sauce
    cubes = [(156, 298, 0.86, -3), (244, 276, 0.92, 2), (337, 282, 0.9, 4), (193, 345, 0.88, 1), (284, 346, 0.95, -2), (365, 337, 0.80, 3), (232, 400, 0.77, 0), (311, 401, 0.80, -3)]
    for cx, cy, sc, rt in cubes:
        out += _tofu_cube(cx, cy, sc, rt)
    # glossy sauce running over tofu
    out += path("M 147 336 Q 231 377 301 367 Q 353 359 386 337", "none", "#FFEBA6", 6, 'opacity=".5"')
    out += _shrimp(204, 318, .35, -22) + _shrimp(304, 314, .34, 26) + _shrimp(258, 369, .34, 174, True)
    out += garlic_bits([(142, 292), (260, 262), (341, 307), (175, 373), (297, 379), (353, 371), (211, 251), (317, 343)], 6, 11)
    out += scallions([(140, 321, 8, 20), (222, 283, 7, -15), (314, 285, 8, 20), (286, 416, 8, 15), (190, 415, 8, -20), (350, 319, 7, 25)], "#7FBE45")
    out += seeds([(164, 329, 20), (279, 316, 0), (336, 390, 20), (228, 375, 0), (130, 360, 0)])
    out += steam(170, 241, 0.48, "#FFFFFF", 0.36) + steam(337, 232, 0.42, "#FFFFFF", 0.28)
    return out


def prawn_pot() -> str:
    out = shadow(256, 463, 198, 25)
    # claypot body
    out += bowl(256, 300, 194, 54, grad="gWoodDark", rim="#D0995F")
    # thick side handles
    out += ell(47, 330, 29, 18, "url(#gWoodDark)", "#4F2B14", 6) + ell(47, 330, 16, 9, "#4F2B14")
    out += ell(465, 330, 29, 18, "url(#gWoodDark)", "#4F2B14", 6) + ell(465, 330, 16, 9, "#4F2B14")
    # broth
    out += ell(256, 299, 165, 40, "url(#gSauceOrange)", "#763B1C", 4)
    out += path("M 117 296 Q 256 337 398 290", "none", "#FFF0BC", 5, 'opacity=".36"')
    # glass noodles curled in the broth
    for i in range(11):
        out += path(
            f"M {127 + i * 4} {309 - i * 2} C {173 + i * 8} {269 - i * 3} {198 + i * 9} {332 - i * 2} {241 + i * 7} {299 + i * 2} "
            f"C {275 + i * 9} {268 + i * 2} {311 + i * 4} {325 - i * 3} {381 - i * 4} {298 + i * 2}",
            "none", "#8D602C" if i % 4 == 0 else "#FFF0C2", 4.5 if i % 4 == 0 else 3.3, f'opacity="{.45 if i % 4 == 0 else .82}"',
        )
    # four butterflied / whole prawns peeking from the noodles
    out += _prawn(186, 279, .37, -11, antennae=False, legs=False)
    out += _prawn(303, 266, .37, 198, antennae=False, legs=False, flip=True)
    out += _prawn(279, 320, .34, 22, antennae=False, legs=False)
    out += _prawn(355, 308, .30, 52, antennae=False, legs=False, flip=True)
    # garnish and steam
    out += garlic_bits([(151, 276), (237, 254), (294, 292), (353, 279), (233, 327), (337, 342), (159, 318)], 6, 11)
    out += scallions([(147, 291, 8, 20), (228, 267, 8, -15), (332, 288, 8, 20), (276, 342, 7, 10), (208, 321, 7, 15), (386, 316, 7, -20)], "#80BE45")
    out += chili(248, 239, 43, 18, "#E74721", 0.84) + chili(360, 319, 38, -25, "#E74721", 0.8)
    out += seeds([(176, 309, 20), (258, 308, 0), (311, 340, 20), (230, 284, 0), (337, 257, 20)])
    out += steam(172, 220, 0.58, "#FFFFFF", 0.45) + steam(312, 203, 0.55, "#FFFFFF", 0.35)
    # small side towel / wooden coaster line
    out += path("M 104 436 Q 256 466 412 432", "none", "#6D4725", 4, 'opacity=".28"')
    return out


def _ball(x, y, r=52, pink=False, swirl=True):
    s = circ(x, y, r, "url(#gGoldDeep)" if not pink else "url(#gCream)", "#7B431A", 7)
    s += ell(x - r * .28, y - r * .3, r * .4, r * .25, "#FFFFFF", None, 0, 'opacity=".32" transform="rotate(-25)"')
    if pink:
        s += path(f"M {x - r * .78} {y + r * .15} Q {x - r * .28} {y - r * .35} {x + r * .45} {y - r * .22} Q {x + r * .8} {y + r * .28} {x + r * .3} {y + r * .62}", "none", "#F28A79", r * .17, 'opacity=".9"')
        s += path(f"M {x - r * .6} {y - r * .25} Q {x - r * .2} {y - r * .55} {x + r * .3} {y - r * .52}", "none", "#FFF9E9", r * .11, 'opacity=".8"')
    else:
        rng = random.Random(int(x * 13 + y))
        for _ in range(8):
            a = rng.uniform(0, math.tau)
            rr = rng.uniform(0, r * .72)
            s += ell(round(x + math.cos(a) * rr, 1), round(y + math.sin(a) * rr, 1), rng.uniform(2.4, 4.2), rng.uniform(1.8, 3), "#FFF0B0", None, 0, f'opacity="{rng.uniform(.3,.7):.2f}"')
        s += path(f"M {x - r * .54} {y + r * .23} Q {x - r * .2} {y + r * .52} {x + r * .28} {y + r * .46}", "none", "#A35B1F", r * .1, 'opacity=".45"')
    return s


def balls(variant: str) -> str:
    out = shadow(256, 459, 188, 24) + plate(256, 383, 223, 123, "gPlate")
    out += ell(256, 359, 162, 83, "url(#gSauceGold)", None, 0, 'opacity=".25"')
    # tower of crispy golden shrimp balls
    for cx, cy, rr in [(184, 355, 54), (258, 374, 56), (330, 352, 53), (216, 303, 51), (290, 299, 52), (252, 251, 49)]:
        out += _ball(cx, cy, rr)
    # zigzag mayonnaise and sweet chilli drizzle
    out += path("M 141 335 Q 161 300 188 330 T 233 294 T 280 325 T 324 287 T 374 321", "none", "#FFF8D9", 8, 'opacity=".9"')
    out += path("M 157 268 Q 182 246 211 262 T 264 244 T 317 265 T 354 246", "none", "#FFD76F", 6, 'opacity=".9"')
    out += _shrimp(158, 401, .24, -15) + _shrimp(351, 404, .24, 15, True)
    out += scallions([(144, 308, 7, 20), (225, 248, 8, 20), (285, 354, 7, -15), (342, 301, 7, 20), (206, 386, 7, 15), (291, 405, 5, 15)], "#80BE45")
    out += seeds([(163, 389, 20), (252, 328, 0), (300, 260, 20), (362, 376, 10), (220, 274, 20)])
    out += _lemon_wedge(383, 412, 0.41, 22)
    return out


def shrimp_cake() -> str:
    out = shadow(256, 455, 187, 24) + plate(256, 381, 223, 123, "gPlate")
    # small dipping sauce bowl
    out += ell(350, 264, 62, 31, "url(#gSauceRed)", "#842415", 5)
    out += ell(341, 254, 25, 10, "#FFD7A8", None, 0, 'opacity=".33" transform="rotate(-15 341 254)"')
    # two thick pan-fried patties
    def patty(cx, cy, rx=90, ry=53, rot=0, rot_inner=True):
        s = ell(0, 18, rx, ry, "#A75B20", "#542C12", 7)
        s += ell(0, 0, rx, ry, "url(#gGoldDeep)", "#6E3E16", 7)
        s += ell(0, -3, rx - 15, ry - 13, "url(#gGold)", None, 0, 'opacity=".78"')
        rng = random.Random(int(cx))
        for _ in range(12):
            a = rng.uniform(0, math.tau); rr = rng.uniform(.1, .78)
            gx, gy = math.cos(a) * rx * rr, math.sin(a) * ry * rr
            s += ell(round(gx, 1), round(gy, 1), rng.uniform(2.5, 5), rng.uniform(2, 3.4), "#9D5B1F", None, 0, 'opacity=".5"')
        for gx, gy in [(-34, -15), (18, -26), (42, 12), (0, 26), (-48, 14)]:
            s += ell(gx, gy, 6.5, 4.2, "#68AB3F", "#3E721F", 1.5, 'opacity=".9"')
        s += path(f"M {-rx * .69} {-ry * .36} Q {-rx * .22} {-ry * .77} {rx * .21} {-ry * .65}", "none", "#FFF7CA", 8, 'opacity=".45"')
        return g(s, cx, cy, rot)
    out += patty(224, 346, 93, 53, -13)
    out += patty(277, 288, 92, 52, 8)
    out += patty(252, 377, 78, 44, -4)
    out += _shrimp(164, 283, .3, -30) + _shrimp(343, 393, .29, 34, True)
    out += scallions([(133, 352, 7, 20), (232, 228, 8, 20), (340, 323, 7, 15), (193, 398, 7, -15), (310, 414, 7, 20)], "#80BE45")
    out += garlic_bits([(154, 368), (271, 256), (350, 297), (216, 317)], 5, 8)
    out += chili(260, 407, 38, -14, "#E74721", 0.82)
    return out


def mooncake() -> str:
    out = shadow(256, 458, 188, 24) + plate(256, 381, 223, 124, "gPlate")
    # sweet chilli dipping bowl
    out += ell(357, 286, 62, 35, "url(#gSauceRed)", "#811F11", 5)
    out += ell(345, 273, 25, 10, "#FFD8A6", None, 0, 'opacity=".33" transform="rotate(-15 345 273)"')
    # fried crescent shrimp cakes
    def crescent(cx, cy, rot=0, sc=1.0):
        d = "M 128 122 C 36 215 43 375 168 416"
        s = path(d, "none", "#5B2E12", 101)
        s += path(d, "none", "url(#gGoldDeep)", 83)
        s += path("M 128 122 C 36 215 43 375 168 416", "none", "url(#gGold)", 54, 'opacity=".7" transform="translate(-2 -3)"')
        s += path("M 128 122 C 36 215 43 375 168 416", "none", "#FFF3BE", 14, 'opacity=".42" transform="translate(-4 -6)"')
        rng = random.Random(88)
        for _ in range(28):
            t = rng.uniform(.05, .96)
            # approximate points along the arc
            ang = math.radians(205 + t * 130)
            px = 107 + math.cos(ang) * (149 if 0.15 < t < .8 else 130)
            py = 271 + math.sin(ang) * 145
            s += ell(round(px, 1), round(py, 1), rng.uniform(3, 7), rng.uniform(2.4, 4.5), "#FFF2C1" if rng.random() < .6 else "#B96C25", None, 0, f'opacity="{rng.uniform(.45,.85):.2f}" transform="rotate({rng.uniform(-40,40):.0f} {px:.0f} {py:.0f})"')
        for px, py in [(85, 212), (57, 298), (83, 380), (151, 422), (220, 401)]:
            s += ell(px, py, 7.2, 4.2, "#6AAE40", "#3D7021", 1.5, 'opacity=".88"')
        return g(s, cx, cy, rot, sc)
    out += crescent(284, 214, 23, 0.68)
    out += crescent(231, 268, 2, 0.87)
    out += _shrimp(160, 312, .29, -28) + _shrimp(345, 389, .29, 24, True)
    out += scallions([(125, 323, 8, 20), (303, 382, 7, -15), (226, 413, 7, 20), (389, 354, 7, 15)], "#80BE45")
    out += seeds([(133, 287, 20), (281, 392, 0), (358, 371, 20), (201, 231, 0)])
    out += chili(286, 416, 37, 16, "#E74721", 0.8)
    return out


def shrimp_paste() -> str:
    out = shadow(256, 454, 180, 24) + plate(256, 387, 220, 113, "gPlate")
    # bamboo cup, slightly tilted, with bands and blade highlights
    tube = rect(-78, -116, 156, 282, 26, "url(#gGreenDeep)", "#28491D", 8)
    tube += rect(-57, -93, 18, 242, 9, "#D7EDA0", None, 0, 'opacity=".24"')
    tube += rect(24, -98, 10, 238, 5, "#1F4318", None, 0, 'opacity=".28"')
    for yy in (-45, 39, 126):
        tube += rect(-82, yy, 164, 22, 8, "#B8D776", "#355524", 5)
        tube += path(f"M -58 {yy + 6} L 55 {yy + 6}", "none", "#E8F5B7", 4, 'opacity=".6"')
    tube += ell(0, -113, 74, 24, "#D4E5A0", "#365723", 6)
    tube += ell(0, -111, 57, 16, "#6B9150", "#3C5C2B", 3)
    # fresh pink shrimp paste mounded above the rim
    mound = path(
        "M -63 -112 C -79 -152 -58 -195 -21 -208 C -2 -243 46 -246 73 -215 "
        "C 108 -198 112 -151 88 -123 C 69 -100 21 -94 -12 -104 C -31 -94 -52 -99 -63 -112 Z",
        "url(#gPinkShrimp)", "#974537", 7,
    )
    mound += path("M -46 -132 C -51 -165 -26 -191 4 -194 C 27 -217 63 -202 74 -178 C 86 -156 72 -130 49 -121", "none", "#FFE7DC", 11, 'opacity=".5"')
    mound += path("M -22 -118 C -15 -151 14 -173 44 -162 C 57 -156 62 -141 54 -130", "none", "#C9534C", 6, 'opacity=".5"')
    mound += ell(-15, -197, 27, 12, "#FFFFFF", None, 0, 'opacity=".42" transform="rotate(-26 -15 -197)"')
    # white shrimp flecks + roe + scallion
    for fx, fy, fr in [(-34, -148, 8), (0, -172, 7), (33, -186, 6), (55, -154, 8), (18, -134, 9), (-12, -118, 6)]:
        mound += ell(fx, fy, fr, fr * .64, "#FFE8D8", None, 0, 'opacity=".8" transform="rotate(25)"')
    for fx, fy in [(2, -207), (38, -219), (65, -191), (-15, -223), (20, -151)]:
        mound += circ(fx, fy, 4.5, "#FFAE3C", None, 0, 'opacity=".9"')
    mound += scallions([(-38, -204, 7, 20), (13, -177, 6, -20), (64, -169, 7, 15), (-20, -129, 6, 15)], "#7BB845")
    out += g(tube + mound, 245, 313, -14)
    # a wooden spreader tucked beside the bamboo cup
    out += g(rect(-13, -5, 201, 13, 6, "#7A4822", None, 0) + rect(-9, -8, 170, 19, 9.5, "#DFAB65") + ell(151, 2, 11, 12, "#F2C486"), 385, 384, -33)
    out += scallions([(131, 386, 8, 20), (363, 212, 7, 20), (319, 417, 7, -15)], "#80BE45")
    out += chili(141, 237, 40, -20, "#E74721", 0.79)
    out += seeds([(126, 336, 20), (347, 399, 0), (322, 240, 20)])
    return out


def shrimp_balls() -> str:
    out = shadow(256, 456, 188, 24)
    out += bowl(256, 288, 188, 52, body="#B4D8CF", grad="gPlateCool", rim="#F5FFFF", broth="#FFE6A1")
    out += ell(256, 288, 167, 36, "url(#gSauceGold)", None, 0, 'opacity=".6"')
    out += ell(256, 288, 138, 26, "url(#gEgg)", None, 0, 'opacity=".28"')
    # five bouncy prawn balls nestled in the golden broth
    for cx, cy, rr in [(187, 292, 44), (255, 277, 46), (325, 293, 43), (220, 321, 42), (294, 323, 43)]:
        out += _ball(cx, cy, rr, pink=True)
    # translucent broth overlay edge across the bottom of the balls
    out += path("M 104 315 Q 177 352 260 337 Q 334 345 410 316", "none", "#FFE7A5", 15, 'opacity=".42"')
    # greens / scallion
    for x, y, rot in [(143, 294, 30), (318, 257, -20), (364, 325, 35), (169, 335, -20), (246, 347, 20)]:
        out += g(path("M -45 0 Q -10 -20 45 0 Q -10 21 -45 0 Z", "url(#gGreen)", "#3C7925", 4) + path("M -36 0 Q 0 -5 36 0", "none", "#D9F5A6", 3, 'opacity=".55"'), x, y, rot)
    out += scallions([(145, 278, 8, 20), (215, 266, 8, -20), (310, 282, 8, 20), (254, 328, 8, 15), (354, 287, 7, 15), (180, 343, 7, -15)], "#81C148")
    out += garlic_bits([(165, 316), (260, 311), (342, 331), (295, 291)], 5, 9)
    out += seeds([(174, 291, 20), (259, 301, 0), (330, 342, 20), (212, 302, 0)])
    out += steam(171, 235, 0.62, "#FFFFFF", 0.48) + steam(320, 224, 0.55, "#FFFFFF", 0.39)
    return out


def hargow() -> str:
    out = shadow(256, 457, 191, 24)
    # bamboo steamer basket
    out += ell(256, 372, 204, 132, "url(#gWoodLight)", "#7F4F25", 8)
    out += ell(256, 350, 184, 114, "#E3B776", "#9B6632", 5)
    for k in range(11):
        xx = 90 + k * 31
        out += line(xx, 249 + abs(k - 5) * 4, xx - 14, 438 - abs(k - 5) * 3, "#C28D4E", 7, 'opacity=".55"')
    out += ell(256, 351, 163, 97, "none", "#A6713C", 4, 'opacity=".65"')
    # banana leaf liner
    out += g(
        path("M -152 0 C -118 -86 -45 -112 5 -102 C 46 -122 117 -81 145 -27 C 168 14 147 76 91 106 C 39 135 -45 128 -94 99 C -137 74 -166 41 -152 0 Z", "url(#gGreen)", "#3F7A24", 5)
        + path("M 0 -99 Q -20 -3 4 114 M -2 -30 Q -66 -19 -121 11 M 5 8 Q 62 22 112 8 M 3 38 Q -44 61 -91 72", "none", "#356B23", 4, 'opacity=".48"'),
        256, 356, 4,
    )
    # three translucent 虾饺 with pleats and pink filling showing through
    def one():
        d = "M -87 18 C -99 -25 -59 -69 -5 -71 C 51 -73 96 -31 84 18 C 66 48 20 54 -9 48 C -42 55 -72 44 -87 18 Z"
        s = path(d, "#FFF1D7", "#A97040", 6, 'fill-opacity=".91"')
        s += ell(1, 3, 59, 29, "url(#gPinkShrimp)", None, 0, 'opacity=".66" transform="rotate(-7 1 3)"')
        s += ell(-28, -13, 20, 10, "#FFE9C7", None, 0, 'opacity=".85" transform="rotate(-15 -28 -13)"')
        s += ell(26, -18, 18, 9, "#FFD7C4", None, 0, 'opacity=".62" transform="rotate(-7 26 -18)"')
        # crescent-shaped pleats along the top
        for sx, ex, ey in [(-61, -73, -17), (-40, -48, -46), (-14, -17, -62), (14, 17, -64), (42, 47, -49), (63, 72, -22)]:
            s += path(f"M {sx} 15 Q {sx - 5} {ex * .4 + 2:.0f} {ex} {ey + 8:.0f}", "none", "#B48452", 5, 'opacity=".8"')
            s += path(f"M {sx + 6} 11 Q {sx + 4} {ex * .3 + 2:.0f} {ex + 5} {ey + 12:.0f}", "none", "#FFF9E8", 3.5, 'opacity=".7"')
        s += path("M -65 27 Q -10 50 61 24", "none", "#B0794A", 6, 'opacity=".65"')
        s += ell(-24, 12, 11, 5, "#FFFFFF", None, 0, 'opacity=".46" transform="rotate(-20 -24 12)"')
        return s
    out += g(one(), 179, 305, -17, 0.89)
    out += g(one(), 323, 293, 17, 0.88)
    out += g(one(), 253, 367, -2, 0.93)
    # scallion & garlic & sesame on top
    out += scallions([(138, 381, 8, 20), (344, 371, 8, -20), (256, 242, 8, 15), (314, 409, 7, 20), (207, 414, 7, -15), (276, 311, 7, 20)], "#7CBA45")
    out += seeds([(172, 343, 20), (284, 300, 0), (333, 342, 20), (236, 385, 0), (368, 403, 20)])
    out += garlic_bits([(155, 334), (301, 331), (224, 395)], 5, 8)
    out += steam(163, 235, 0.62, "#FFFFFF", 0.48) + steam(328, 216, 0.54, "#FFFFFF", 0.37)
    # soy dipping dish
    out += ell(396, 419, 55, 29, "url(#gSauceDark)", "#471D0D", 5) + ell(383, 410, 22, 8, "#FFE2AC", None, 0, 'opacity=".24"')
    return out


def _wonton_one():
    d = "M -91 4 C -98 -35 -67 -65 -25 -55 C -9 -85 37 -75 50 -49 C 86 -54 107 -15 86 12 C 92 42 49 56 17 42 C -10 64 -61 51 -72 28 C -84 23 -92 15 -91 4 Z"
    s = path(d, "#FFECC7", "#AB733E", 6, 'fill-opacity=".95"')
    s += ell(0, -2, 48, 26, "url(#gPinkShrimp)", None, 0, 'opacity=".57" transform="rotate(-6)"')
    s += path("M -67 -9 Q -45 -45 -11 -40 Q 0 -62 27 -48 Q 59 -44 66 -13", "none", "#BD8C59", 6, 'opacity=".63"')
    s += path("M -63 23 Q -20 47 21 32 Q 51 37 77 15", "none", "#C48B52", 6, 'opacity=".55"')
    s += path("M -52 -21 Q -24 -49 4 -47 Q 22 -62 44 -39", "none", "#FFF9E9", 5, 'opacity=".85"')
    s += path("M -30 15 Q 1 2 29 13", "none", "#C38A55", 4, 'opacity=".45"')
    s += path("M 30 -7 Q 49 11 69 10", "none", "#BD8C59", 4, 'opacity=".5"')
    s += ell(-26, 6, 13, 6, "#FFFFFF", None, 0, 'opacity=".4" transform="rotate(-15 -26 6)"')
    return s


def wonton() -> str:
    out = shadow(256, 455, 187, 24)
    out += bowl(256, 287, 188, 52, body="#D4E1D5", grad="gPlate", rim="#F8FCF7", broth="#F0CC8D")
    out += ell(256, 287, 166, 36, "#F4D79E", None, 0, 'opacity=".8"')
    out += ell(256, 293, 140, 27, "#C89147", None, 0, 'opacity=".14"')
    # wontons floating in the broth
    out += g(_wonton_one(), 183, 285, -20, 0.76)
    out += g(_wonton_one(), 326, 272, 25, 0.75)
    out += g(_wonton_one(), 254, 309, -4, 0.8)
    out += g(_wonton_one(), 314, 328, 34, 0.65)
    # shrimp tail peeking out of the front wonton
    out += _prawn(252, 337, .22, 16, light=True, antennae=False, legs=False)
    # clear broth shine, nori, scallion, sesame
    out += path("M 121 300 Q 235 340 396 298", "none", "#FFF2C4", 5, 'opacity=".42"')
    for x, y, rot, sc in [(140, 300, 20, 1.0), (348, 300, -25, .85), (291, 255, 45, .75)]:
        out += g(rect(-51, -15, 102, 30, 9, "#365D39", "#1D3520", 4) + path("M -42 -5 L 36 -5 M -42 5 L 23 5", "none", "#719464", 3, 'opacity=".65"'), x, y, rot, sc)
    out += scallions([(157, 265, 8, 20), (225, 258, 8, -15), (301, 290, 8, 20), (241, 334, 8, 15), (354, 322, 7, 15), (193, 327, 7, -20)], "#81C148")
    out += garlic_bits([(201, 298), (293, 266), (360, 301)], 5, 8)
    out += seeds([(170, 298, 20), (244, 278, 0), (317, 301, 20), (278, 333, 0)])
    out += steam(168, 231, 0.62, "#FFFFFF", 0.48) + steam(326, 219, 0.54, "#FFFFFF", 0.38)
    # chili oil dish
    out += ell(392, 415, 55, 29, "url(#gSauceOrange)", "#8D4A1E", 5) + ell(380, 406, 21, 8, "#FFF3C7", None, 0, 'opacity=".3"')

    return out


# ---------------------------------------------------------------------------
# Dispatch & build
# ---------------------------------------------------------------------------
DRAW = {
    "wing": wing,
    "skewer": skewer,
    "eggplant": lambda _variant: eggplant(),
    "plate": plate_dish,
    "butterfly": butterfly,
    "balls": balls,
    "crawfish": crawfish,
    "corn": lambda _variant: corn(),
    "chives": lambda _variant: chives(),
    "oyster": lambda _variant: oyster(),
    "enoki": lambda _variant: enoki(),
    "egg": egg,
    "fried_rice": lambda _variant: fried_rice(),
    "fried_noodles": lambda _variant: fried_noodles(),
    "drumstick": drumstick,
    "shrimp_cake": lambda _variant: shrimp_cake(),
    "marshmallow": lambda _variant: marshmallow(),
    "sausage": sausage,
    "sweetpotato": lambda _variant: sweetpotato(),
    "shrimp_tofu": lambda _variant: shrimp_tofu(),
    "capelin": lambda _variant: capelin(),
    "squid": squid,
    "prawn_pot": lambda _variant: prawn_pot(),
    "wonton": lambda _variant: wonton(),
    "lotus": lambda _variant: lotus(),
    "toast": lambda _variant: toast(),
    "hargow": lambda _variant: hargow(),
    "scallop": lambda _variant: scallop(),
    "mooncake": lambda _variant: mooncake(),
    "ribs": lambda _variant: ribs(),
    "saury": lambda _variant: saury(),
    "prawn_skewer": prawn_skewer,
    "shrimp_paste": lambda _variant: shrimp_paste(),
    "shrimp_balls": lambda _variant: shrimp_balls(),
}


def build() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    # Validate the catalogue: 68 ids, 68 distinct dish names, all art templates exist.
    names = [entry[0] for entry in DISHES.values()]
    if len(DISHES) != 68 or len(set(names)) != 68:
        raise SystemExit(f"Need 68 ids and 68 unique dish names (got {len(DISHES)} / {len(set(names))})")
    for item_id, (name, art, variant) in DISHES.items():
        if art not in DRAW:
            raise SystemExit(f"Missing art template '{art}' for {item_id} ({name})")
        body = DRAW[art](variant) if variant else DRAW[art]("")
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
            'role="img" aria-label="' + name + '">'
            + defs()
            + body
            + "</svg>"
        )
        (OUT / f"{item_id}.svg").write_text(svg, encoding="utf-8")
    print(f"Built {len(DISHES)} original BBQ × braised-prawn SVG dishes in {OUT}")


if __name__ == "__main__":
    build()
