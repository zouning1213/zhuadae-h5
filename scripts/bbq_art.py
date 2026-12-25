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
    "gWingHoney": ("#FFE18C", "#F3A437", "#AE5512"),
    "gWingOrleans": ("#FFC16C", "#EC6829", "#A22610"),
    "gWingSpicy": ("#FF985D", "#E34222", "#88150C"),
    "gWingCrisp": ("#FFE0A0", "#E38A39", "#8D4218"),
    "gChickenMeat": ("#FFF0C4", "#E9B268", "#B46B2B"),
    "gGluten": ("#FFE7A6", "#E8AD54", "#AD6B2B"),
    "gPotato": ("#FFF0A0", "#F4B947", "#C27924"),
    "gBeanCurd": ("#FFF6D6", "#EBC78B", "#B17D43"),
    "gRiceCake": ("#FFFFFF", "#FFF0C9", "#D3A16A"),
    "gMushroomCap": ("#E3AA6D", "#99592D", "#532B12"),
    "gSquid": ("#FFE0A0", "#E38937", "#9A4719"),
    "gRibs": ("#FFB661", "#CA4A1D", "#731C0C"),
    "gSweetSkin": ("#D49AB0", "#A15B79", "#5D3040"),
    "gSweetFlesh": ("#FFE47B", "#FFB141", "#D97A22"),
    "gOysterRough": ("#C9B6AF", "#836F75", "#493A45"),
    "gMallow": ("#FFFFFF", "#FFF2CC", "#E0B782"),
    "gDrumChar": ("#F2C178", "#C77A39", "#733817"),
    "gLamb": ("#E7A066", "#AC5B2C", "#632B11"),
    "gLambRed": ("#E27C52", "#A94521", "#641F0D"),
    "gBeefCube": ("#B66A48", "#74341D", "#3A160C"),
    "gPorkLean": ("#E9A070", "#B56433", "#6F3218"),
    "gGizzard": ("#C25749", "#81271F", "#42110C"),
    "gCartilage": ("#EFC37C", "#BB7536", "#6D3918"),
    "gPepper": ("#B3E36A", "#77BD42", "#3C7824"),
    "gOnion": ("#FFF4E7", "#E1BE9D", "#9F6E50"),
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
def _v2_wing_piece2(grad: str, ink: str, variant: str) -> str:
    """A single plump, bent whole wing (drumette + flat + pointed tip)."""
    outline = (
        "M -176 -22 C -176 -80 -137 -121 -84 -114 C -45 -110 -15 -80 -2 -52 "
        "C 26 -91 78 -108 119 -88 C 153 -72 180 -44 199 -12 C 205 11 195 36 175 48 "
        "C 158 67 135 68 116 47 C 92 25 57 5 18 6 C -15 41 -48 72 -88 82 "
        "C -137 95 -164 65 -171 29 C -174 15 -176 0 -176 -22 Z"
    )
    s = ""
    # exposed rounded joint bone at the drumette end
    s += ell(-163, 17, 24, 30, "url(#gCream)", ink, 7)
    s += ell(-170, 11, 10, 15, "#E2C198", None, 0, 'opacity=".64"')
    s += highlight(-171, 1, 7, 6, 0, 0.46)
    # one continuous silhouette: no separate blobs
    s += path(outline, f"url(#{grad})", ink, 9)
    # underside shadow & satin glaze on the two bulging lobes
    s += path("M -157 40 C -139 76 -98 84 -58 73 C -20 63 6 32 20 12 C 47 15 85 34 116 51 C 138 64 158 62 177 40", "none", "#7D310B", 11, 'opacity=".26"')
    s += highlight(-96, -61, 53, 24, -26, 0.37)
    s += highlight(73, -66, 43, 17, -17, 0.34)
    s += highlight(-101, 38, 38, 13, 21, 0.15)
    s += path("M -151 -51 C -131 -91 -89 -99 -48 -81 C -24 -71 -8 -52 1 -35", "none", "#FFF2C9", 10, 'opacity=".45"')
    s += path("M 35 -66 C 70 -87 112 -81 143 -52", "none", "#FFF2C9", 8, 'opacity=".42"')
    s += path("M 152 -36 C 175 -20 189 0 187 17", "none", "#FFE1A2", 6, 'opacity=".36"')
    # centre joint crease and radiating wing texture
    s += path("M -7 -43 C -6 -23 -11 -7 -23 8 M 18 -1 Q 42 -15 68 -29 M 105 39 Q 138 49 169 34", "none", ink, 4.5, 'opacity=".31"')
    s += path("M -124 -21 Q -93 -40 -62 -33 M -125 31 Q -96 49 -65 42", "none", ink, 4, 'opacity=".22"')
    s += g(rect(-30, -4, 59, 8, 4, "#4A1B0B", None, 0, 'opacity=".44"'), -94, -19, -50)
    s += g(rect(-23, -4, 46, 8, 4, "#4A1B0B", None, 0, 'opacity=".36"'), -109, 28, -42)
    s += g(rect(-28, -4, 55, 8, 4, "#4A1B0B", None, 0, 'opacity=".41"'), 77, -25, -54)
    s += g(rect(-22, -4, 43, 8, 4, "#4A1B0B", None, 0, 'opacity=".31"'), 133, 27, -37)
    # grill-kissed, blistered chicken skin
    for x, y, rx, ry, op, col in [(-127, -45, 9, 5, .2, "#FFE9B5"), (-77, -73, 8, 4, .22, "#FFE9B5"), (-62, 42, 9, 5, .23, "#9A4315"), (-133, 38, 7, 5, .22, "#FFF0C6"), (46, -45, 8, 5, .22, "#FFE9B5"), (104, -50, 8, 4, .23, "#FFE9B5"), (144, 13, 8, 5, .22, "#8D3912"), (27, 33, 7, 4, .20, "#9A4315"), (113, 27, 7, 4, .22, "#FFE6AB")]:
        s += ell(x, y, rx, ry, col, None, 0, f'opacity="{op}" transform="rotate(-24 {x} {y})"')
    # sticky glaze drips
    s += path("M -141 56 Q -133 75 -117 68 Q -118 58 -128 53 Z", "url(#gGold)", "#8F4618", 3.5)
    s += path("M 100 50 Q 110 67 124 61 Q 123 52 112 47 Z", "url(#gGold)", "#8F4618", 3)
    # sesame / scallion / chilli by flavour
    s += seeds([(-140, -8, 24), (-88, -38, -20), (-58, -6, 20), (-104, 49, 8), (26, -46, 20), (70, -55, -15), (120, -29, 24), (146, -2, -10), (64, 11, 15), (132, 46, 10)])
    s += scallions([(-151, -49, 6, 20), (-55, 57, 6, -15), (39, -56, 5, 15), (149, 37, 5, 20)])
    if variant == "honey":
        s += _v2_glaze_drop(40, 35, 0.65, "gGold") + _v2_glaze_drop(-150, 61, 0.58, "gGold")
        s += path("M -112 -82 Q -73 -103 -29 -88", "none", "#FFF9DB", 6, 'opacity=".48"')
        s += specks([(-116, -9, 0), (-70, 16, 0), (-44, -52, 0), (60, -33, 0), (115, -8, 0), (155, 18, 0), (91, 44, 0)], "#B65E1B", 3.4, 2.4, 0.32)
    elif variant == "orleans":
        s += specks([(-134, -24, 0), (-92, 15, 0), (-53, -42, 0), (-109, 48, 0), (22, -28, 0), (73, -42, 0), (122, -17, 0), (133, 38, 0), (163, 14, 0)], "#962D12", 5, 3, 0.54)
        s += specks([(-106, -57, 0), (-38, 38, 0), (-143, 28, 0), (46, 32, 0), (109, 49, 0), (158, -9, 0)], "#FFE2AE", 3.4, 2.4, 0.86)
        s += chili(26, 34, 38, -16, "#DF3B1D", 0.78) + chili(138, -43, 35, 22, "#DF3B1D", 0.72)
    else:
        s += chili(-72, -40, 46, -30, "#D92D1A", 0.9) + chili(42, -18, 43, 18, "#E43A20", 0.85) + chili(135, 7, 42, -12, "#D92D1A", 0.86)
        s += specks([(-126, -29, 0), (-88, -13, 0), (-122, 26, 0), (-58, 35, 0), (31, -32, 0), (62, -4, 0), (111, -28, 0), (151, 11, 0), (78, 25, 0)], "#FFD35B", 3.4, 2.3, 0.9)
        s += _v2_glaze_drop(78, 31, 0.60, "gRed") + _v2_glaze_drop(-106, 58, 0.54, "gRed")
    return s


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
# v2 refined BBQ illustrations – clearer silhouettes, larger food, no white
# plate underneath most skewers. These rebind the template names above so the
# dispatch table below instantiates the upgraded versions.
# ---------------------------------------------------------------------------
def _v2_shadow(rx=172, ry=24, cy=458, op=0.26):
    return shadow(256, cy, rx, ry, op)


def _v2_stick_handle(x1, y1, x2, y2, w=13):
    """Bamboo skewer: darker under-edge, warm body, pale highlight."""
    s = line(x1 + 3, y1 + 7, x2 + 3, y2 + 7, "#4C250F", w + 4, 'opacity=".24"')
    s += line(x1, y1, x2, y2, "#6E401F", w + 4)
    s += line(x1, y1, x2, y2, "#D9A25A", w)
    s += line(x1 + 2, y1 - 4, x2 - 2, y2 - 4, "#FFE3AC", max(3, w * 0.3), 'opacity=".65"')
    return s


def _v2_glaze_drop(x, y, s=1.0, grad="gGold"):
    d = path("M 0 -18 C 9 -5 15 4 11 13 C 6 24 -8 23 -12 12 C -15 3 -6 -5 0 -18 Z", f"url(#{grad})", "#7F4016", 3.5)
    d += ell(-4, 8, 3.4, 5.2, "#FFF6CC", None, 0, 'opacity=".6"')
    return g(d, x, y, 0, s)


def _v2_wing_piece(grad: str, ink: str, variant: str) -> str:
    s = ""
    # rounded bone knuckle at the left end of the drumette
    s += ell(-158, 10, 26, 32, "url(#gCream)", ink, 7)
    s += ell(-166, 2, 11, 16, "#E6C69D", None, 0, 'opacity=".65"')
    s += highlight(-168, -9, 8, 7, 0, 0.42)
    # flat / wingette lobe pointing to the right
    s += path("M -23 23 C 0 -30 56 -73 112 -63 C 160 -55 188 -14 183 30 C 179 67 148 86 113 74 C 69 59 21 54 -23 23 Z", f"url(#{grad})", ink, 8)
    # crisp wing tip tucked behind the lobe end
    s += path("M 143 58 C 177 83 204 111 223 143 C 193 132 159 114 127 89 Z", f"url(#{grad})", ink, 8)
    s += path("M 157 73 C 176 94 190 111 201 125", "none", "#FFE8B7", 4.5, 'opacity=".5"')
    s += highlight(73, -28, 45, 16, -29, 0.36)
    s += path("M 0 5 C 33 -32 99 -46 143 -23", "none", "#FFF0C4", 8, 'opacity=".44"')
    s += path("M 10 39 C 47 62 91 71 128 67", "none", "#FFD895", 6, 'opacity=".30"')
    # plump drumette lobe on the left
    s += path("M -171 7 C -179 -40 -143 -81 -92 -77 C -45 -74 -13 -42 -14 -1 C -15 45 -53 77 -101 73 C -146 70 -165 43 -171 7 Z", f"url(#{grad})", ink, 9)
    s += path("M -151 -22 C -134 -52 -102 -64 -73 -58", "none", "#FFF2C7", 9, 'opacity=".46"')
    s += highlight(-95, -40, 34, 13, -18, 0.36)
    s += path("M -157 25 C -147 46 -122 59 -95 59", "none", "#FFDCA0", 6, 'opacity=".24"')
    # centre joint crease & roasted skin folds
    s += path("M -17 22 Q 12 22 37 6", "none", ink, 5, 'opacity=".38"')
    s += path("M -137 10 Q -110 -2 -85 -4 M -76 48 Q -49 57 -27 45", "none", ink, 4, 'opacity=".27"')
    s += path("M 41 -24 Q 77 -43 119 -31 M 70 43 Q 108 52 142 41", "none", ink, 4, 'opacity=".25"')
    # scored marks & grill char
    s += g(rect(-27, -4, 55, 8, 4, "#4A1B0B", None, 0, 'opacity=".48"'), -105, -1, -48)
    s += g(rect(-21, -4, 43, 8, 4, "#4A1B0B", None, 0, 'opacity=".36"'), -73, 32, -44)
    s += g(rect(-24, -4, 48, 8, 4, "#4A1B0B", None, 0, 'opacity=".44"'), 52, -4, -56)
    s += g(rect(-19, -4, 39, 8, 4, "#4A1B0B", None, 0, 'opacity=".34"'), 115, 28, -42)
    # crisp blisters along the skin
    for x, y, rr in [(-126, -36, 7), (-86, -59, 5), (-52, 41, 6), (-119, 39, 5), (29, -27, 6), (101, -42, 5), (141, 5, 5), (76, 48, 5), (131, 56, 4)]:
        s += ell(x, y, rr * 1.5, rr, "#FFF0BD" if (x + y) % 3 else "#8B3A13", None, 0, 'opacity=".20" transform="rotate(-25)"')
    # glaze drips hugging the meat
    s += path("M -131 58 Q -123 72 -111 65 Q -108 58 -119 55 Z", "url(#gGold)", "#8F4618", 3)
    s += path("M 95 66 Q 103 79 117 72 Q 117 63 106 62 Z", "url(#gGold)", "#8F4618", 3)
    # garnish
    s += seeds([(-137, -13, 25), (-82, -33, -20), (-52, 6, 18), (-104, 52, 8), (24, -8, 20), (63, -43, -10), (106, -14, 25), (146, 13, -10), (63, 45, 15), (123, 46, 10)])
    s += scallions([(-154, -40, 6, 20), (-64, 53, 6, -15), (10, -42, 6, 15), (96, 68, 5, 20)])
    if variant == "honey":
        s += _v2_glaze_drop(48, 71, 0.72, "gGold") + _v2_glaze_drop(-145, 66, 0.62, "gGold")
        s += path("M -121 -56 Q -79 -83 -35 -60", "none", "#FFF8D6", 6, 'opacity=".42"')
    elif variant == "orleans":
        s += specks([(-127, -25, 0), (-78, 4, 0), (-47, -42, 0), (-111, 49, 0), (20, -19, 0), (72, -37, 0), (126, -8, 0), (94, 42, 0), (155, 36, 0)], "#962D12", 5, 3, 0.55)
        s += specks([(-98, -54, 0), (-39, 37, 0), (-145, 21, 0), (48, 33, 0), (119, 53, 0), (163, 8, 0)], "#FFE2AE", 3.5, 2.5, 0.85)
        s += chili(26, 62, 38, -16, "#DF3B1D", 0.78) + chili(148, -32, 35, 22, "#DF3B1D", 0.72)
    else:
        s += chili(-72, -39, 46, -30, "#D92D1A", 0.9) + chili(42, 12, 43, 18, "#E43A20", 0.85) + chili(128, 50, 42, -12, "#D92D1A", 0.86)
        s += specks([(-130, -28, 0), (-85, -7, 0), (-118, 31, 0), (-52, 30, 0), (35, -30, 0), (68, 20, 0), (115, -26, 0), (143, 12, 0), (87, 57, 0)], "#FFD35B", 3.4, 2.3, 0.9)
        s += _v2_glaze_drop(76, 60, 0.60, "gRed") + _v2_glaze_drop(-102, 60, 0.54, "gRed")
    return s


def wing(variant: str) -> str:
    grad, ink = {
        "honey": ("gWingHoney", "#69290D"),
        "orleans": ("gWingOrleans", "#641B0E"),
        "spicy": ("gWingSpicy", "#5E130A"),
    }[variant]
    out = _v2_shadow(174, 25)
    # subtle fire-oil / honey pool beneath the wings
    if variant == "honey":
        out += ell(241, 416, 137, 26, "url(#gSauceGold)", None, 0, 'opacity=".42"')
    elif variant == "spicy":
        out += ell(249, 417, 139, 27, "url(#gSauceRed)", None, 0, 'opacity=".42"')
    else:
        out += ell(247, 416, 138, 26, "url(#gSauceOrange)", None, 0, 'opacity=".38"')
    out += g(_v2_wing_piece2(grad, ink, variant), 351, 195, 21, 0.68)
    out += g(_v2_wing_piece2(grad, ink, variant), 230, 271, -12, 0.99)
    # a few flying garnish pieces for a hand-drawn sticker feel
    out += sesame(116, 389, 15, 1.05) + sesame(403, 334, -15, 1.05) + sesame(124, 167, 25, 1.0)
    if variant == "spicy":
        out += chili(104, 365, 45, -28, "#DE351D", 0.92) + chili(406, 384, 43, 25, "#E13B20", 0.9)
    elif variant == "orleans":
        out += scallions([(105, 381, 8, 25), (401, 341, 8, 20), (391, 399, 7, -20)], "#80BE48")
    else:
        out += _v2_glaze_drop(393, 402, 0.62, "gGold") + scallions([(112, 174, 7, 20), (137, 390, 7, 20)])
    return out


def drumstick(variant: str) -> str:
    grad, ink = ("gDrumChar", "#4B1D0D") if variant == "char" else ("gWingOrleans", "#671D0D")
    out = _v2_shadow(176, 24)
    # light glaze pool
    out += ell(260, 417, 133, 24, "url(#gSauceGold)" if variant == "orleans" else "url(#gSauceDark)", None, 0, 'opacity=".34"')
    local = ""
    # long exposed leg bone with a classic double-knob end (drawn first, behind meat)
    bone = "M -19 58 C 14 67 46 85 77 118 C 101 144 133 162 160 143 C 175 131 170 107 151 99 C 138 94 122 95 107 86 C 77 66 43 42 5 31 Z"
    local += path(bone, "url(#gCream)", ink, 8)
    local += circ(165, 143, 27, "url(#gCream)", ink, 8) + circ(158, 112, 20, "url(#gCream)", ink, 7)
    local += path("M 108 96 Q 133 112 149 133 M 142 105 Q 151 113 158 124", "none", "#BC986B", 5, 'opacity=".56"')
    local += highlight(153, 134, 10, 7, -25, 0.5)
    # plump teardrop drumstick meat
    meat = (
        "M -134 -16 C -146 -86 -96 -151 -20 -157 C 48 -164 112 -125 136 -55 "
        "C 157 5 146 69 102 112 C 59 154 -13 164 -75 134 C -121 111 -142 68 -138 21 "
        "C -137 8 -136 -4 -134 -16 Z"
    )
    local += path(meat, f"url(#{grad})", ink, 9)
    local += path("M -116 -24 C -119 -81 -69 -128 -11 -133", "none", "#FFF1C8", 11, 'opacity=".42"')
    local += highlight(-53, -77, 56, 25, -26, 0.34)
    local += highlight(-80, 51, 26, 48, 24, 0.15)
    local += path("M -117 48 C -99 93 -45 125 15 125", "none", "#FFD596", 7, 'opacity=".3"')
    # natural folds radiating around the meat
    local += path("M -118 7 Q -67 -23 -17 -4 M 22 -117 Q 39 -73 23 -26 M 68 48 Q 106 29 139 12", "none", ink, 5, 'opacity=".32"')
    local += path("M -73 95 Q -29 109 20 96 M -25 -112 Q 12 -123 52 -106", "none", "#FFE1A9", 5, 'opacity=".26"')
    # roasted score marks / char lines on the meat
    for x, y, ln, rt in [(-67, -70, 68, -60), (-23, -42, 61, -55), (39, -12, 58, -58), (-75, 24, 62, -48), (14, 48, 57, -45), (87, 21, 46, -42)]:
        local += g(rect(-ln / 2, -4, ln, 8, 4, "#3D170A", None, 0, 'opacity=".46"'), x, y, rt)
    local += specks([(-101, -23, 0), (-63, 11, 0), (-20, -87, 0), (27, -51, 0), (71, -71, 0), (97, 17, 0), (35, 76, 0), (-60, 92, 0), (-18, 110, 0)], "#391508" if variant == "char" else "#9C3316", 4.6, 3, 0.55)
    local += seeds([(-112, -14, 20), (-68, -52, -15), (-14, -23, 15), (29, -88, 20), (68, -45, -15), (109, 4, 20), (65, 61, 0), (2, 77, 20), (-56, 46, 0), (-89, 86, -15)])
    if variant == "orleans":
        local += scallions([(-105, -55, 7, 20), (-35, 31, 7, -15), (58, -8, 6, 20), (96, 65, 6, 15)])
        local += chili(38, 103, 42, 15, "#E74721", 0.84)
        local += g(rect(-22, -39, 44, 78, 16, "none", "#FFF1D5", 4, 'opacity=".34"'), 38, 43, -32)
    else:
        local += specks([(-51, -27, 0), (17, -68, 0), (73, 28, 0), (-32, 69, 0), (-92, 49, 0)], "#FFCD6F", 3.8, 2.5, 0.88)
        local += specks([(-84, -67, 0), (-22, 3, 0), (111, -25, 0), (32, 24, 0), (-45, 107, 0)], "#2C1308", 4, 2.6, 0.5)
        local += scallions([(-106, -29, 6, 20), (-22, 90, 6, -15), (102, 57, 6, 20)])
    out += g(local, 239, 271, -22, 1.05)
    out += _v2_glaze_drop(124, 408, 0.52, "gGold") + sesame(116, 380, 20, 1.05) + sesame(399, 374, -20, 1.05)
    return out


def drumstick(variant: str) -> str:
    """A proper roast chicken leg: plump meat lobe tapering into a clear long bone."""
    grad, ink = ("gDrumChar", "#48200D") if variant == "char" else ("gWingOrleans", "#621B0C")
    out = _v2_shadow(174, 24)
    out += ell(261, 418, 127, 23, "url(#gSauceDark)" if variant == "char" else "url(#gSauceGold)", None, 0, 'opacity=".36"')
    local = ""
    # exposed leg bone with the classic two knuckles, drawn behind the meat
    local += path("M 17 42 C 45 35 68 43 94 57 L 162 68 L 157 101 L 91 88 C 62 91 39 96 15 88 Z", "url(#gCream)", ink, 7)
    local += circ(174, 70, 27, "url(#gCream)", ink, 7) + circ(173, 111, 23, "url(#gCream)", ink, 7)
    local += path("M 112 67 Q 132 66 144 77 M 107 85 Q 129 91 144 100", "none", "#BD996D", 4.5, 'opacity=".58"')
    local += highlight(170, 60, 11, 7, -16, 0.52) + highlight(168, 103, 8, 6, -15, 0.42)
    # big teardrop-shaped roast meat
    meat = (
        "M -164 -38 C -165 -112 -98 -169 -14 -158 C 32 -152 68 -121 78 -77 "
        "C 86 -42 79 -4 62 31 C 54 50 46 67 39 86 C 32 103 7 120 -24 124 "
        "C -75 133 -140 105 -159 48 C -169 16 -168 -13 -164 -38 Z"
    )
    local += path(meat, f"url(#{grad})", ink, 9)
    local += highlight(-77, -78, 57, 25, -24, 0.36)
    local += path("M -147 -40 C -136 -94 -87 -131 -31 -138", "none", "#FFF2C9", 11, 'opacity=".46"')
    local += path("M 68 -88 C 94 -64 104 -32 103 0", "none", "#FFE3A8", 8, 'opacity=".36"')
    local += path("M -141 61 C -112 105 -54 124 4 117", "none", "#FFD493", 7, 'opacity=".3"')
    # taut roasted skin folds and scored slashes
    local += path("M -138 -8 Q -94 -37 -45 -22 M 26 -116 Q 49 -76 35 -33 M 66 32 Q 96 19 111 -9", "none", ink, 5, 'opacity=".3"')
    local += path("M -87 96 Q -42 111 3 104 M -12 -111 Q 13 -121 38 -110", "none", "#FFE3AE", 5, 'opacity=".28"')
    for x, y, ln, rt in [(-75, -60, 66, -62), (-25, -93, 54, -58), (48, -70, 56, -55), (-82, -4, 67, -58), (-25, -7, 60, -54), (34, 22, 54, -50), (-61, 62, 54, -45), (9, 70, 48, -40)]:
        local += g(rect(-ln / 2, -4, ln, 8, 4, "#3C180A", None, 0, 'opacity=".42"'), x, y, rt)
    local += specks([(-113, -35, 0), (-66, -21, 0), (-18, -75, 0), (28, -49, 0), (79, -79, 0), (96, -10, 0), (68, 27, 0), (35, 74, 0), (-17, 91, 0), (-75, 82, 0), (-126, 46, 0)], "#3B1709" if variant == "char" else "#9B3315", 4.6, 3, 0.55)
    local += seeds([(-122, -17, 20), (-75, -51, -15), (-28, -15, 15), (22, -105, 20), (71, -48, -15), (100, 0, 20), (64, 57, 0), (6, 70, 20), (-51, 41, 0), (-98, 88, -15), (-12, 111, 20), (28, 20, 15)])
    if variant == "orleans":
        local += scallions([(-111, -59, 7, 20), (-34, 20, 7, -15), (58, -7, 6, 20), (88, 59, 6, 15), (-70, 99, 6, 20)], "#80BE48")
        local += chili(34, 100, 42, 15, "#E74721", 0.86) + chili(-15, -120, 39, 24, "#E74721", 0.82)
        local += path("M -21 -39 C -8 -4 -8 29 -27 57", "none", "#FFF4D1", 8, 'opacity=".29"')
        local += _v2_glaze_drop(46, 112, 0.58, "gGold")
    else:
        local += specks([(-52, -77, 0), (-34, 31, 0), (18, -13, 0), (87, -54, 0), (72, 84, 0), (-13, 104, 0), (-99, 12, 0)], "#FFCD6F", 3.8, 2.5, 0.88)
        local += specks([(-90, -21, 0), (3, -62, 0), (58, 12, 0), (24, 61, 0), (-76, 55, 0)], "#241008", 4, 2.6, 0.62)
        local += scallions([(-141, -5, 6, 20), (-50, 101, 6, -15), (63, -41, 6, 20), (94, 30, 5, 15)], "#80BE48")
        local += _v2_glaze_drop(32, 108, 0.54, "gGold")
    out += g(local, 231, 264, 23, 1.03)
    out += _v2_glaze_drop(125, 402, 0.5, "gGold") + sesame(115, 380, 20, 1.05) + sesame(403, 374, -20, 1.05)
    if variant == "orleans":
        out += chili(103, 365, 42, -25, "#DE351D", 0.88) + chili(401, 252, 38, 20, "#E23B20", 0.82)
    return out


def _v2_pepper_piece(red=False) -> str:
    grad = "gRed" if red else "gPepper"
    edge = "#6B2112" if red else "#364F1C"
    s = path("M -27 -26 C -15 -36 18 -34 29 -19 C 39 -3 34 23 16 32 C -4 43 -32 34 -36 13 C -41 -4 -36 -19 -27 -26 Z", f"url(#{grad})", edge, 6)
    s += highlight(-12, -14, 13, 8, -30, 0.46)
    s += path("M 16 -24 Q 31 -3 20 24", "none", "#FFB69B" if red else "#E0F8A4", 5, 'opacity=".42"')
    s += specks([(-20, 8, 0), (0, 20, 0), (12, -8, 0), (22, 12, 0)], "#50200F", 3.8, 3, 0.45)
    return s


def _v2_onion_piece() -> str:
    s = path("M -24 -30 C -5 -39 19 -32 30 -13 C 42 4 34 25 17 35 C -4 45 -31 34 -38 14 C -44 -3 -36 -23 -24 -30 Z", "url(#gOnion)", "#735243", 5.5)
    s += path("M -17 -15 Q 5 -15 22 -17 M -23 2 Q 1 12 27 2 M -16 18 Q 3 25 22 16", "none", "#B17D9A", 3.5, 'opacity=".62"')
    s += highlight(-12, -17, 12, 7, -30, 0.48)
    s += specks([(-18, 10, 0), (8, 19, 0), (17, -7, 0)], "#5D3B2B", 3.2, 2.5, 0.5)
    return s


def _v2_chunk_meat(grad="gLamb", accent="#E09560", dark="#5B2510") -> str:
    s = path(
        "M -37 20 C -45 5 -42 -20 -28 -31 C -10 -44 17 -40 32 -31 C 45 -21 47 1 39 19 "
        "C 30 36 7 42 -14 38 C -26 36 -34 30 -37 20 Z",
        f"url(#{grad})", INK, 7,
    )
    # juicy fat marbling & lightly charred sear patches
    s += path("M -28 -13 Q -8 -24 12 -14 Q 26 -7 33 -13 M -30 12 Q -8 2 10 13 Q 24 21 32 15", "none", accent, 6, 'opacity=".44"')
    s += path("M -29 -20 Q -5 -33 19 -27", "none", "#FFE7BF", 6, 'opacity=".28"')
    s += ell(17, 18, 22, 12, dark, None, 0, 'opacity=".30" transform="rotate(-23 17 18)"')
    s += highlight(-15, -20, 20, 8, -20, 0.31)
    s += g(rect(-24, -3.5, 48, 7, 3.5, "#3B160A", None, 0, 'opacity=".52"'), -1, -4, -27)
    s += g(rect(-19, -3.5, 38, 7, 3.5, "#3B160A", None, 0, 'opacity=".38"'), 12, 26, -23)
    # cumin & sesame – the unmistakable grill smell
    s += specks([(-24, -3, 0), (-11, 16, 0), (3, -15, 0), (14, 4, 0), (27, 22, 0), (-29, 20, 0), (23, -19, 0)], "#F0B757", 3.7, 2.5, 0.86)
    s += specks([(-17, 27, 0), (6, 24, 0), (28, -5, 0), (-31, -9, 0), (3, -29, 0)], "#4A220F", 4.2, 3, 0.56)
    s += sesame(-6, 6, 24, 0.95) + sesame(20, 27, -20, 0.95) + sesame(-20, -21, 5, 0.95)
    return s


def _v2_pork_slab(i: int) -> str:
    cid = f"v2pork{i}"
    base = "M -34 -40 C -17 -48 17 -48 33 -41 C 38 -19 35 22 31 41 C 14 48 -16 47 -32 41 C -37 20 -38 -20 -34 -40 Z"
    defs_ = f'<clipPath id="{cid}"><path d="{base}"/></clipPath>'
    s = path(base, "url(#gPorkLean)", INK, 7)
    inner = rect(-42, -45, 84, 30, 4, "url(#gGoldDeep)")  # golden skin edge
    inner += rect(-42, -18, 84, 18, 0, "#FFE3B5")
    inner += rect(-42, 0, 84, 17, 0, "url(#gPorkLean)")
    inner += rect(-42, 17, 84, 15, 0, "#FFE9C4")
    inner += rect(-42, 32, 84, 18, 0, "url(#gPorkLean)")
    # wavy boundaries & crisp fat highlights
    wavies = path("M -45 -18 Q -24 -24 -4 -17 T 42 -18 M -45 0 Q -20 8 3 0 T 45 1 M -45 17 Q -20 11 4 18 T 45 17 M -45 32 Q -20 39 5 32 T 45 32", "none", "#8C4521", 4.5, 'opacity=".6"')
    wavies += path("M -34 -11 Q -10 -16 10 -12 M -32 24 Q -9 29 13 24", "none", "#FFF3D6", 4, 'opacity=".6"')
    s += defs_ + f'<g clip-path="url(#{cid})">{inner}{wavies}</g>'
    s += path(base, "none", INK, 7)
    s += highlight(-13, -7, 14, 24, 14, 0.24)
    # char strips across the outside
    s += g(rect(-23, -3.5, 46, 7, 3.5, "#4B1B0B", None, 0, 'opacity=".46"'), -4, -3, 80)
    s += g(rect(-20, -3.5, 40, 7, 3.5, "#4B1B0B", None, 0, 'opacity=".4"'), 7, 27, 77)
    # glaze + sesame + spring onion
    s += path("M -24 -35 Q 0 -40 25 -34", "none", "#FFE5AB", 5, 'opacity=".68"')
    s += path("M -2 -13 Q 8 7 -4 34", "none", "#FFE1A2", 5, 'opacity=".44"')
    s += seeds([(-18, -28, 15), (-8, 13, -20), (17, 23, 20), (19, -22, 0), (-18, 28, 10)])
    s += g(rect(-5, -13, 10, 26, 5, "#78B844", "#375F22", 2.5), 22, -12, 23) + g(rect(-4, -9, 8, 18, 4, "#C5E68C", None, 0, 'opacity=".7"'), 22, -12, 23)
    return s


def _v2_shiitake(i: int) -> str:
    s = ""
    # thick pale stem peeking under the cap
    s += path("M -17 11 C -21 27 -19 41 -9 47 C 2 54 19 46 20 30 C 21 21 15 13 13 9 Z", "url(#gCream)", "#613717", 6)
    s += path("M -4 23 Q -5 36 2 42", "none", "#FFF3CF", 4, 'opacity=".66"')
    # dark, plump shiitake cap with curled warm rim
    s += path("M -48 5 C -55 -28 -30 -53 0 -55 C 31 -55 56 -30 49 4 C 45 32 28 48 2 48 C -25 48 -45 32 -48 5 Z", "url(#gMushroomCap)", "#3F1D0B", 8)
    s += path("M -42 -2 C -42 26 -26 39 0 39 C 26 40 41 26 42 -1", "none", "#F2C38C", 6, 'opacity=".44"')
    s += highlight(-18, -29, 20, 9, -28, 0.34)
    # iconic flower cut showing pale flesh in the centre
    cut = "M 0 -35 L 8 -12 L 31 -13 L 14 2 L 23 26 L 0 13 L -23 26 L -14 2 L -31 -13 L -8 -12 Z"
    s += path(cut, "url(#gCream)", "#6B3B1B", 5)
    s += path("M 0 -27 L 0 4 M 0 -4 L 17 -7 M 0 -4 L -17 -8 M 0 -3 L 12 16 M 0 -3 L -12 17", "none", "#895428", 3.8, 'opacity=".6"')
    s += path("M -2 -20 L 9 -10 L 19 -8", "none", "#FFF9DF", 4, 'opacity=".74"')
    # char flecks, sauce gloss & garnish
    s += specks([(-39, -6, 0), (-28, 24, 0), (31, -27, 0), (38, 14, 0), (-7, 38, 0), (20, 24, 0)], "#2D1308", 4.5, 3, 0.58)
    s += specks([(-24, -24, 0), (30, 26, 0), (-33, 10, 0)], "#FFD49A", 8, 4, 0.24)
    s += seeds([(-28, -30, 20), (26, -35, -15), (36, 6, 20), (-10, 26, 10), (24, 35, 20)])
    s += g(rect(-4, -9, 8, 18, 4, "#6FB33D", "#355D1D", 2.3), -23, 23, -35) + g(rect(-4, -8, 8, 16, 4, "#A7DB6A", None, 0), 26, -15, 30)
    return s


def _v2_potato_slice(i: int) -> str:
    s = path(
        "M -48 -4 C -49 -26 -26 -40 -2 -37 C 21 -45 47 -25 47 -4 C 52 18 32 40 7 38 "
        "C -16 48 -45 29 -48 5 Z",
        "url(#gPotato)", "#633A16", 7,
    )
    s += path("M -46 -4 C -46 -25 -24 -38 -2 -35 C 20 -43 44 -24 45 -4 C 49 17 30 37 7 36 C -16 44 -43 27 -46 5 Z", "none", "#D9993B", 5)
    s += path("M -38 -2 C -37 -22 -20 -33 -1 -30 C 20 -38 38 -21 37 -2 C 41 16 25 30 5 29 C -13 37 -36 22 -38 5 Z", "none", "#FFF0A2", 5, 'opacity=".7"')
    s += highlight(-15, -17, 20, 8, -25, 0.4)
    # blistered bubbles & grill stripes
    for x, y, rx, ry in [(-23, 10, 8, 5), (8, -16, 11, 6), (23, 13, 7, 5), (-6, 22, 6, 4), (16, 1, 5, 3)]:
        s += ell(x, y, rx, ry, "#FFF3B4" if x % 2 else "#D99539", None, 0, 'opacity=".55"')
    s += g(rect(-30, -4, 60, 8, 4, "#4B200C", None, 0, 'opacity=".42"'), -2, -4, -40)
    s += g(rect(-22, -4, 44, 8, 4, "#4B200C", None, 0, 'opacity=".32"'), 10, 22, -36)
    # taco-style seasoning & herbs
    s += specks([(-30, -12, 0), (-20, 25, 0), (3, -26, 0), (19, 12, 0), (32, -9, 0), (1, 7, 0), (-6, -11, 0)], "#D74B23", 4, 2.8, 0.85)
    s += specks([(-8, 13, 0), (34, 15, 0), (-32, 3, 0), (17, -28, 0)], "#4C8F32", 4, 2.5, 0.8)
    s += sesame(-12, -8, 20, 0.9) + sesame(25, 22, -15, 0.9)
    return s


def _v2_gluten_spiral() -> str:
    d = "M -43 32 C -62 13 -52 -27 -21 -36 C 11 -47 44 -30 46 -3 C 48 24 21 41 -4 30 C -25 20 -29 -1 -12 -12 C 2 -22 18 -13 17 1"
    s = path(d, "none", "#5C2E12", 32)
    s += path(d, "none", "url(#gGluten)", 23)
    s += path("M -43 32 C -62 13 -52 -27 -21 -36 C 11 -47 44 -30 46 -3 C 48 24 21 41 -4 30", "none", "#FFF0BF", 7, 'opacity=".48" transform="translate(-3 -4)"')
    s += specks([(-24, -23, 0), (2, -27, 0), (26, -13, 0), (31, 12, 0), (13, 27, 0), (-21, 20, 0), (-37, 3, 0), (-3, -6, 0), (9, 7, 0)], "#C77328", 4.3, 3, 0.38)
    s += specks([(-31, -15, 0), (13, -27, 0), (29, 0, 0), (6, 19, 0), (-23, 24, 0)], "#C94A22", 3.7, 2.5, 0.83)
    s += g(rect(-17, -3, 33, 6, 3, "#52230E", None, 0, 'opacity=".35"'), 15, -16, -42) + g(rect(-13, -3, 27, 6, 3, "#52230E", None, 0, 'opacity=".35"'), -30, 11, -22)
    s += seeds([(-36, -22, 20), (17, -33, -15), (35, 5, 15), (13, 24, 20), (-12, 8, 10)])
    s += g(rect(-4, -8, 8, 16, 4, "#74B643", "#355B1F", 2.2), 27, 25, 30) + g(rect(-4, -7, 7, 14, 3.5, "#B8E284", None, 0), -32, -17, -25)
    return s


def _v2_ricecake_piece(toast=False) -> str:
    grad = "gGold" if toast else "gRiceCake"
    ink = "#8B4D1D" if toast else "#5D361F"
    s = path("M -37 -34 C -16 -40 16 -40 36 -35 C 43 -19 41 17 36 34 C 15 41 -15 41 -35 35 C -42 17 -42 -18 -37 -34 Z", f"url(#{grad})", ink, 7)
    if toast:
        s += path("M -31 -26 C -13 -31 13 -31 29 -27 C 34 -13 33 15 29 27 C 12 32 -12 32 -28 27 C -34 14 -34 -14 -31 -26 Z", "#FFEFC1", None, 0, 'opacity=".62"')
        s += ell(12, 10, 19, 13, "#FFE2A1", None, 0, 'opacity=".58" transform="rotate(-20 12 10)"')
        s += ell(-14, -17, 15, 8, "#F8BD55", None, 0, 'opacity=".52" transform="rotate(-20 -14 -17)"')
    else:
        s += ell(-9, -11, 22, 13, "#FFF9E9", None, 0, 'opacity=".54" transform="rotate(-22 -9 -11)"')
        s += ell(11, 16, 17, 10, "#F3C77F", None, 0, 'opacity=".49" transform="rotate(24 11 16)"')
        s += ell(-13, 18, 9, 13, "#FFE9BC", None, 0, 'opacity=".45" transform="rotate(-20 -13 18)"')
        s += path("M -29 -22 Q -10 -28 12 -25", "none", "#FFFDF4", 5, 'opacity=".64"')
    # toasted blisters / crisp edges
    for x, y, rx, ry, col, op in [(-24, -18, 8, 5, "#A85E27", .35), (20, -24, 10, 5, "#A85E27", .3), (15, 17, 10, 7, "#BB7130", .36), (-22, 19, 8, 6, "#B16B2D", .3), (5, 29, 9, 4, "#9B5423", .3)]:
        s += ell(x, y, rx, ry, col, None, 0, f'opacity="{op}" transform="rotate(-16 {x} {y})"')
    s += path("M -27 -32 Q 0 -38 29 -33 M -29 32 Q 1 37 29 32", "none", "#FFF3CC" if not toast else "#FFE3A4", 4.5, 'opacity=".5"')
    if toast:
        s += g(rect(-22, -3.5, 45, 7, 3.5, "#55240D", None, 0, 'opacity=".38"'), 3, -4, -37) + g(rect(-18, -3.5, 36, 7, 3.5, "#55240D", None, 0, 'opacity=".32"'), 8, 27, 42)
        s += g(rect(-12, -5, 24, 9, 4, "#FFF4D2", "#A56B32", 2.5), -4, -8, -25)
    else:
        s += path("M -14 -20 Q 2 4 -10 32", "none", "#E4B46C", 5, 'opacity=".44"')
        s += g(rect(-12, -3, 25, 6, 3, "#C5863F", None, 0, 'opacity=".34"'), 2, 24, -45)
    s += g(rect(-3.5, -8, 7, 17, 3.5, "#7FBB4D", "#345D21", 2), 23, 11, 35) + g(rect(-3.5, -7, 7, 14, 3.5, "#BCE584", None, 0), -26, 0, -25)
    s += sesame(-24, -25, 15, 0.85) + sesame(21, 23, -20, 0.85) + sesame(5, -3, 20, 0.85)
    return s


def _v2_tofu_piece() -> str:
    s = path("M -39 -34 C -18 -40 16 -39 37 -35 C 42 -15 40 18 36 34 C 17 41 -18 40 -37 35 C -42 15 -43 -15 -39 -34 Z", "url(#gBeanCurd)", "#77461E", 7)
    s += path("M -32 -27 C -14 -32 14 -32 30 -28 C 34 -13 33 13 30 28 C 14 34 -14 33 -30 28 C -35 13 -35 -13 -32 -27 Z", "none", "#B27E45", 4.5, 'opacity=".68"')
    s += path("M -23 -30 L -13 32 M 2 -33 L 3 34 M 24 -31 L 16 31 M -33 -11 Q 0 -6 33 -10 M -35 11 Q 0 17 33 12", "none", "#B98750", 3.8, 'opacity=".43"')
    s += highlight(-15, -17, 16, 10, -20, 0.38)
    s += ell(16, 18, 18, 10, "#A86C2F", None, 0, 'opacity=".26" transform="rotate(22 16 18)"')
    s += g(rect(-21, -3.5, 43, 7, 3.5, "#4C220C", None, 0, 'opacity=".42"'), -1, -5, -24)
    s += g(rect(-18, -3.5, 37, 7, 3.5, "#4C220C", None, 0, 'opacity=".35"'), 4, 24, -22)
    s += specks([(-23, 14, 0), (-7, -19, 0), (11, 11, 0), (27, -14, 0), (3, 27, 0)], "#CA4E25", 3.7, 2.4, 0.81)
    s += specks([(-29, 3, 0), (13, -29, 0), (30, 23, 0)], "#5E9B36", 4, 2.6, 0.8)
    s += sesame(-27, -23, 20, 0.85) + sesame(24, 1, -20, 0.85) + sesame(-3, 7, 15, 0.85)
    return s


def _v2_gizzard_piece() -> str:
    s = path("M -42 16 C -48 -12 -28 -38 1 -38 C 28 -39 46 -15 45 14 C 45 34 26 46 2 38 C -18 44 -37 33 -42 16 Z", "url(#gGizzard)", "#42140D", 7)
    s += path("M -32 10 C -30 -16 -12 -29 8 -27 C 24 -26 32 -10 32 10 C 31 26 17 31 1 27 C -12 36 -29 26 -32 10 Z", "url(#gGizzard)", None, 0, 'opacity=".64"')
    s += path("M -28 -22 L 10 24 M -3 -31 L 33 13 M -37 5 L 33 -17 M -25 26 L 40 -5", "none", "#350F0B", 5, 'opacity=".60"')
    s += path("M -23 -21 L 8 15 M -3 -24 L 24 6", "none", "#FFB59F", 3.3, 'opacity=".46"')
    s += highlight(-21, -18, 17, 7, -25, 0.35)
    s += path("M -28 23 Q -4 36 25 28", "none", "#FFD4A3", 6, 'opacity=".35"')
    s += specks([(-17, 18, 0), (6, -17, 0), (23, 5, 0), (-29, -4, 0)], "#FFD36A", 3.4, 2.3, 0.82)
    s += seeds([(-13, 9, 20), (17, 18, -20), (6, 31, 15)])
    s += g(rect(-4, -8, 8, 16, 4, "#79B548", "#3D6728", 2.2), 30, 22, 25)
    return s


def _v2_cartilage_piece() -> str:
    s = path(
        "M -43 8 C -48 -12 -31 -30 -14 -27 C -7 -43 15 -44 21 -27 C 41 -30 52 -12 47 6 "
        "C 52 25 34 41 15 35 C 3 48 -22 40 -24 26 C -39 29 -47 22 -43 8 Z",
        "url(#gCartilage)", "#65320F", 7,
    )
    # pale crunchy cartilage centres with crisp glazed shell
    s += path("M -28 -13 C -20 -25 -8 -27 1 -19 C 10 -33 29 -26 32 -12 C 39 2 27 21 13 20 C -2 30 -22 19 -25 8 C -34 4 -34 -6 -28 -13 Z", "url(#gChickenMeat)", "#7A3F1A", 4.5)
    s += path("M -22 -8 C -15 -19 -3 -17 2 -8 M 10 -20 Q 22 -14 23 -2 M 2 7 Q 14 16 24 8", "none", "#FFF9E3", 5, 'opacity=".66"')
    s += ell(-12, 12, 14, 7, "#B94E25", None, 0, 'opacity=".4" transform="rotate(-15 -12 12)"')
    s += highlight(-17, -20, 12, 6, -25, 0.46)
    s += g(rect(-19, -3.5, 39, 7, 3.5, "#4A1D0A", None, 0, 'opacity=".47"'), 2, -2, -35)
    s += g(rect(-15, -3.5, 30, 7, 3.5, "#4A1D0A", None, 0, 'opacity=".38"'), 8, 28, -30)
    s += specks([(-29, 2, 0), (-9, 20, 0), (8, -18, 0), (26, 5, 0), (35, -13, 0), (-5, -2, 0)], "#7E3F17", 3.9, 2.6, 0.5)
    s += specks([(-31, 17, 0), (8, 15, 0), (31, 22, 0), (-9, -21, 0)], "#D64A21", 3.5, 2.4, 0.83)
    s += sesame(-8, 5, 20, 0.9) + sesame(21, -2, -20, 0.9) + g(rect(-3.5, -7, 7, 14, 3.5, "#78B542", "#345B21", 2.2), 22, 24, 20)
    return s


def _v2_skewer_finish(inner: str, rot: float = -35, sc: float = 1.02, extra: str = "") -> str:
    body = _v2_shadow(168, 22) + g(_v2_stick_handle(-236, 12, 236, -10, 14) + inner, 256, 271, rot, sc)
    return body + extra


def skewer(kind: str) -> str:
    """Refined BBQ skewers, each with a recognisable ingredient silhouette."""
    if kind == "lamb":
        under = g(_v2_pepper_piece(), -119, -22, 12, 0.82) + g(_v2_onion_piece(), 42, -25, -16, 0.80) + g(_v2_pepper_piece(), 124, 18, -12, 0.75)
        meat = "".join(
            g(_v2_chunk_meat("gLamb", "#E8A36A", "#5A2510"), x, (i % 2) * 2, (-5 if i % 2 else 4), 0.9)
            for i, x in enumerate([-157, -79, 0, 79, 157])
        )
        extra = scallions([(119, 391, 7, 20), (398, 196, 7, -20), (392, 381, 7, -15)], "#7FBE45") + chili(109, 182, 39, -24, "#E33B20", 0.82)
        return _v2_skewer_finish(under + meat, -35, 1.03, extra)
    if kind == "lamb_willow":
        branch = line(-239, 13, 240, -12, "#552313", 29) + line(-239, 10, 238, -15, "#A95734", 20)
        branch += line(-233, 0, 231, -25, "#DF9A67", 6, 'opacity=".57"')
        branch += path("M -229 13 L -218 19 M -188 -19 L -179 -26 M 191 11 L 203 16 M 225 -24 L 236 -30", "none", "#6A2B18", 5, 'opacity=".6"')
        chunks = "".join(
            g(_v2_chunk_meat("gLambRed", "#FFBD87", "#6B1D0D"), x, yy, rt, 1.24)
            for x, yy, rt in [(-141, 0, -6), (0, 2, 5), (141, -2, -4)]
        )
        # one golden fat cap between the big chunks
        chunks += g(rect(-18, -13, 36, 26, 9, "#FFE4B4", "#703516", 5) + ell(-7, -4, 12, 6, "#FFF7D6", None, 0, 'opacity=".7"'), -71, 2, 15)
        extra = sesame(112, 386, 20, 1.05) + sesame(402, 331, -20, 1.05) + chili(113, 168, 40, -20, "#D93920", 0.8)
        return _v2_skewer_finish(branch + chunks, -34, 1.0, extra)
    if kind == "beef":
        under = g(_v2_pepper_piece(), -119, -26, -16, 0.86) + g(_v2_pepper_piece(red=True), 44, 24, 14, 0.8) + g(_v2_onion_piece(), 118, -22, 10, 0.78)
        meat = ""
        for i, x in enumerate([-158, -79, 0, 79, 158]):
            chunk = _v2_chunk_meat("gBeefCube", "#B8896A", "#24100A")
            chunk = g(chunk, 0, 0, 0, 0.9)
            meat += g(chunk, x, (i % 2) * 2, (-6 if i % 2 else 5))
        # coarse cracked pepper crust proudly visible
        for x, y in [(-181, -8), (-165, 17), (-148, -20), (-111, 5), (-86, 23), (-70, -15), (-25, -12), (5, 23), (21, -9), (55, 22), (78, 2), (92, -19), (127, -8), (147, 16), (172, 4)]:
            meat += specks([(x, y, 0)], "#1B0E0A", 5.2, 3.8, 0.9) + specks([(x + 4, y + 2, 0)], "#F1C6A0", 2.8, 1.8, 0.7)
        extra = scallions([(110, 386, 7, 20), (399, 181, 7, -20), (403, 359, 7, 15)], "#7FBE45")
        return _v2_skewer_finish(under + meat, -35, 1.03, extra)
    if kind == "porkbelly":
        meat = "".join(g(_v2_pork_slab(i), x, 0, (-4 if i % 2 else 3), 1.11) for i, x in enumerate([-155, -52, 52, 155]))
        extra = garlic_bits([(114, 387), (399, 187), (396, 343)], 6, 10) + scallions([(114, 183, 7, 20), (395, 383, 7, 20)], "#7FBE45")
        return _v2_skewer_finish(meat, -35, 1.03, extra)
    if kind == "gizzard":
        under = g(_v2_pepper_piece(), -99, -18, 15, 0.73) + g(_v2_onion_piece(), 52, 18, -18, 0.72)
        meat = "".join(g(_v2_gizzard_piece(), x, (i % 2) * 2, (-4 if i % 2 else 5), 1.06) for i, x in enumerate([-152, -51, 51, 151]))
        extra = chili(112, 185, 41, -25, "#D9351D", 0.86) + scallions([(396, 365, 7, 20), (121, 385, 7, 20)], "#7FBE45")
        return _v2_skewer_finish(under + meat, -35, 1.03, extra)
    if kind == "cartilage":
        under = g(_v2_onion_piece(), 0, 22, 10, 0.74)
        meat = "".join(g(_v2_cartilage_piece(), x, (i % 2) * 1 - 1, (-3 if i % 2 else 4), 1.07) for i, x in enumerate([-151, -50, 50, 151]))
        extra = sesame(108, 393, 20, 1.0) + sesame(402, 365, -20, 1.0) + scallions([(400, 202, 7, 20), (117, 177, 7, 25)], "#7FBE45")
        return _v2_skewer_finish(under + meat, -35, 1.03, extra)
    if kind == "gluten":
        meat = "".join(g(_v2_gluten_spiral(), x, 0, (-3 if i % 2 else 3), 1.12) for i, x in enumerate([-139, 0, 139]))
        extra = sesame(106, 389, 20, 1.0) + sesame(405, 186, -20, 1.0) + chili(114, 178, 38, -25, "#DE3B20", 0.8)
        return _v2_skewer_finish(meat, -35, 1.03, extra)
    if kind == "potato":
        meat = "".join(g(_v2_potato_slice(i), x, (i % 2) * 2, (-7 if i % 2 else 8), 1.08) for i, x in enumerate([-151, -50, 50, 151]))
        extra = scallions([(110, 383, 7, 20), (400, 191, 7, -20), (398, 370, 7, 15)], "#7FBE45") + sesame(111, 182, 20, 1.0)
        return _v2_skewer_finish(meat, -35, 1.03, extra)
    if kind == "mushroom":
        under = g(_v2_pepper_piece(), -69, -21, 14, 0.76) + g(_v2_onion_piece(), 68, 20, -12, 0.76)
        meat = "".join(g(_v2_shiitake(i), x, (i % 2) * 2, (-5 if i % 2 else 5), 1.1) for i, x in enumerate([-135, 0, 135]))
        extra = sesame(108, 388, 20, 1.0) + scallions([(400, 183, 7, 20), (398, 374, 7, 15)], "#7FBE45")
        return _v2_skewer_finish(under + meat, -36, 1.03, extra)
    if kind == "ricecake":
        meat = "".join(g(_v2_ricecake_piece(False), x, (i % 2) * 1.5, (-3 if i % 2 else 3), 1.09) for i, x in enumerate([-151, -50, 50, 151]))
        extra = _v2_glaze_drop(113, 391, 0.55, "gGold") + sesame(402, 364, -20, 1.0) + scallions([(397, 189, 7, 20)], "#7FBE45")
        return _v2_skewer_finish(meat, -35, 1.03, extra)
    if kind == "mantou":
        meat = "".join(g(_v2_ricecake_piece(True), x, (i % 2) * 1.5, (-4 if i % 2 else 3), 1.09) for i, x in enumerate([-151, -50, 50, 151]))
        extra = sesame(110, 387, 20, 1.0) + scallions([(400, 190, 7, 20), (401, 365, 7, 15)], "#7FBE45")
        return _v2_skewer_finish(meat, -35, 1.03, extra)
    if kind == "tofu":
        meat = "".join(g(_v2_tofu_piece(), x, (i % 2) * 1.5, (-3 if i % 2 else 4), 1.09) for i, x in enumerate([-151, -50, 50, 151]))
        extra = chili(109, 385, 42, -24, "#DD371E", 0.86) + scallions([(402, 193, 7, 20), (402, 362, 7, 15)], "#7FBE45")
        return _v2_skewer_finish(meat, -35, 1.03, extra)
    raise KeyError(kind)


def _v2_sausage(kind: str) -> str:
    hotdog = kind == "hotdog"
    grad = "gMeatRed" if hotdog else "gRed"
    ink = "#651C0D" if hotdog else "#711B13"
    s = _v2_stick_handle(-238, 6, 238, -6, 14)
    # rounded meaty ends
    body = "M -158 -41 C -155 -62 -125 -70 -88 -68 L 90 -68 C 128 -69 156 -59 158 -37 C 163 -13 163 13 158 38 C 155 59 126 69 89 68 L -88 68 C -126 69 -155 60 -159 38 C -164 12 -164 -13 -158 -41 Z"
    s += path(body, f"url(#{grad})", ink, 8)
    # top glaze ridge / underside core shadow
    s += path("M -132 -43 C -67 -59 66 -59 132 -43", "none", "#FFD39E", 10, 'opacity=".52"')
    s += path("M -134 41 C -60 56 59 56 133 41", "none", "#7C2213", 12, 'opacity=".38"')
    s += ell(-52, -38, 41, 9, "#FFE9BF", None, 0, 'opacity=".6" transform="rotate(-3 -52 -38)"')
    if hotdog:
        # classic spiral scoring: juicy inner meat peeks through every cut
        for i in range(7):
            cx = -142 + i * 47
            s += path(f"M {cx - 4} -67 C {cx - 28} -34 {cx - 9} 5 {cx + 18} 34 C {cx + 29} 50 {cx + 20} 63 {cx + 13} 67", "none", "#551A0F", 11, 'opacity=".67"')
            s += path(f"M {cx + 2} -61 C {cx - 15} -32 {cx + 1} 4 {cx + 25} 31 C {cx + 32} 42 {cx + 31} 52 {cx + 25} 59", "none", "#FFD699", 5, 'opacity=".86"')
        # ketchup & mustard squiggles
        s += path("M -135 -4 Q -116 -30 -97 -7 T -58 -8 T -19 -5 T 20 -8 T 59 -5 T 98 -8 T 135 -5", "none", "#FFE36F", 9, 'opacity=".97"')
        s += path("M -134 -2 Q -116 22 -99 1 T -62 4 T -22 1 T 18 4 T 58 1 T 98 4 T 135 2", "none", "#FFF6CF", 3, 'opacity=".5"')
        s += path("M -128 26 Q -108 48 -90 27 T -49 25 T -8 29 T 33 25 T 74 29 T 115 25 T 140 28", "none", "#C9341D", 8, 'opacity=".93"')
        s += path("M -126 24 Q -108 43 -92 27", "none", "#FFA055", 2.5, 'opacity=".7"')
    else:
        # pineapple cut / scored starch sausage with browned edges and cumin
        for row, yy in enumerate([-34, 0, 33]):
            for i in range(8):
                cx = -130 + i * 38 + (18 if row % 2 else 0)
                if cx > 141:
                    continue
                s += g(rect(-14, -19, 28, 38, 8, "#C93C2B", ink, 3.5), cx, yy, 0)
                s += path("M -10 -12 Q 2 -17 10 -9", "none", "#FFD6A4", 4.5, 'opacity=".62"')
                s += ell(2, 10, 7, 4, "#F0A253", None, 0, 'opacity=".4"')
            s += path(f"M -153 {yy + 18} Q 0 {yy + 25} 155 {yy + 17}", "none", "#A32619", 4, 'opacity=".6"')
        s += path("M -126 -49 Q -44 -60 37 -57", "none", "#FFF0C9", 6, 'opacity=".46"')
        s += specks([(-105, -8, 0), (-65, -22, 0), (-28, 15, 0), (8, -36, 0), (45, 29, 0), (79, -12, 0), (112, 13, 0), (133, -23, 0)], "#FFD35D", 4, 2.7, 0.88)
        s += specks([(-126, 22, 0), (-82, 32, 0), (-42, -30, 0), (-12, 6, 0), (32, -3, 0), (64, -32, 0), (94, 34, 0), (131, -3, 0)], "#5B1A0E", 3.8, 2.5, 0.6)
        s += sesame(-79, 2, 20, 0.9) + sesame(29, 5, -20, 0.9) + sesame(104, -3, 15, 0.9)
        s += g(rect(-5, -12, 10, 24, 4, "#71B441", "#355D20", 2.5), 68, 24, 65)
    return s


def sausage(variant: str) -> str:
    out = _v2_shadow(172, 23)
    if variant == "hotdog":
        out += ell(252, 416, 132, 24, "url(#gSauceRed)", None, 0, 'opacity=".34"')
        out += g(_v2_sausage("hotdog"), 256, 267, -22, 1.02)
        out += scallions([(112, 384, 8, 20), (401, 354, 8, -20), (395, 189, 7, 15)], "#7FBE45")
        out += seeds([(120, 185, 20), (402, 374, 15), (146, 374, -10)])
    else:
        out += ell(249, 417, 129, 24, "url(#gSauceGold)", None, 0, 'opacity=".36"')
        out += g(_v2_sausage("starch"), 255, 267, -23, 1.03)
        out += garlic_bits([(111, 381), (401, 373), (399, 180), (122, 170)], 6, 11)
        out += scallions([(139, 384, 8, 20), (385, 332, 7, -20), (148, 181, 7, 15)], "#7FBE45")
        out += _v2_glaze_drop(389, 399, 0.55, "gSauceRed") + chili(108, 273, 40, 70, "#D9361E", 0.88)
        out += seeds([(117, 265, 20), (401, 325, 15), (158, 390, -10)])
    return out


def corn() -> str:
    out = _v2_shadow(146, 22)
    # short bamboo pick at the base
    local = _v2_stick_handle(-4, 125, 4, 246, 16)
    # curled husk leaves peeking from the bottom
    leaf1 = path("M -20 108 Q -148 110 -163 204 Q -99 196 -65 154 Q -51 184 -87 221 Q -33 177 5 130 Z", "url(#gGreenDeep)", "#2D521A", 7)
    leaf2 = path("M 21 117 Q 123 122 146 200 Q 99 195 74 162 Q 57 190 75 221 Q 22 175 -5 140 Z", "url(#gGreen)", "#315C1D", 7)
    leaf1 += path("M -29 122 Q -105 143 -139 190 M -44 133 Q -53 169 -76 203 M 26 132 Q 94 151 127 187 M 42 133 Q 54 169 66 196", "none", "#D3EE8D", 4.5, 'opacity=".55"')
    local += leaf1 + leaf2
    # cob body, slightly tapered
    local += path("M -78 -170 C -82 -196 -45 -210 0 -209 C 45 -210 82 -196 78 -170 L 92 97 C 95 135 49 157 0 158 C -49 157 -95 135 -92 97 Z", "url(#gGoldDeep)", "#754116", 9)
    local += path("M -69 -166 C -72 -187 -40 -199 0 -198 C 40 -199 72 -187 69 -166 L 81 94 C 83 124 44 144 0 145 C -44 144 -83 124 -81 94 Z", "url(#gGold)", "#A26420", 4)
    # kernels with individual round-shaded highlights
    clip = '<clipPath id="v2cornclip"><path d="M -68 -166 C -71 -187 -40 -199 0 -198 C 40 -199 71 -187 68 -166 L 81 94 C 83 124 44 144 0 145 C -44 144 -83 124 -81 94 Z"/></clipPath>'
    kernels = ""
    palette = ["#FFF5AE", "#FFE777", "#FFDC5E", "#FFD052", "#FFE98B", "#F9C64F"]
    for r, y in enumerate(range(-181, 142, 20)):
        xs = [-63, -38, -13, 13, 38, 63] if r % 2 == 0 else [-57, -32, -4, 21, 47, 67]
        for c, x in enumerate(xs):
            if r % 2 and c == 5:
                continue
            if r % 2 == 0 and c == 5:
                x = 58
            col = palette[(r * 2 + c * 3) % len(palette)]
            kern = ell(x, y, 11.5, 13.5, col, "#B47524", 2.2)
            kern += ell(x - 3.2, y - 4, 4.4, 5.5, "#FFFBDC", None, 0, 'opacity=".68"')
            kern += path(f"M {x - 8} {y + 7} Q {x} {y + 12} {x + 8} {y + 7}", "none", "#CE8B2C", 2.5, 'opacity=".46"')
            kernels += kern
    # grill char patches & butter sheen within silhouette
    char = ell(-35, -94, 38, 19, "#8D4D17", None, 0, 'opacity=".28" transform="rotate(-27 -35 -94)"')
    char += ell(31, -51, 26, 13, "#7D4013", None, 0, 'opacity=".24" transform="rotate(24 31 -51)"')
    char += ell(-15, 67, 35, 16, "#884612", None, 0, 'opacity=".25" transform="rotate(-24 -15 67)"')
    char += ell(33, 116, 29, 12, "#884612", None, 0, 'opacity=".24" transform="rotate(20 33 116)"')
    local += f"<defs>{clip}</defs><g clip-path=\"url(#v2cornclip)\">{kernels}{char}</g>"
    # glistening butter line & charred edge
    local += path("M -64 -162 C -69 -188 -38 -200 0 -200 C 38 -200 69 -188 64 -162", "none", "#FFFADA", 9, 'opacity=".7"')
    local += path("M -67 -123 Q -14 -144 67 -120", "none", "#FFF4BF", 8, 'opacity=".67"')
    local += ell(-29, -111, 12, 30, "#FFFFFF", None, 0, 'opacity=".27" transform="rotate(-16 -29 -111)"')
    # melted butter drizzle and seasoning
    local += path("M 18 -168 Q 34 -140 25 -117 Q 19 -98 26 -81", "none", "#FFF1A6", 7, 'opacity=".86"')
    local += ell(26, -79, 7, 10, "#FFF1A6", "#CC8A2D", 2.5)
    local += specks([(-48, -157, 0), (39, -137, 0), (-55, -77, 0), (58, -25, 0), (-41, 17, 0), (18, 39, 0), (48, 73, 0), (-53, 99, 0), (3, 119, 0)], "#D64D22", 4.2, 2.8, 0.85)
    local += specks([(-49, -59, 0), (48, -96, 0), (8, -10, 0), (-61, 53, 0), (20, 81, 0), (-31, 130, 0), (64, 20, 0)], "#6A3712", 4, 2.6, 0.6)
    local += scallions([(-42, -186, 7, 25), (37, -179, 6, -20), (-67, 14, 6, 40), (61, -64, 6, -25), (51, 102, 6, 30)], "#79B942")
    out += g(local, 256, 259, -18, 1.03)
    out += _v2_glaze_drop(113, 398, 0.52, "gGold") + sesame(116, 381, 20, 1.0) + sesame(399, 355, -20, 1.0)
    return out


def eggplant() -> str:
    out = _v2_shadow(167, 23)
    # a glistening banana leaf as a natural serving bed
    leaf = path("M -192 -8 C -155 -104 -44 -151 22 -130 C 84 -158 173 -103 202 -8 C 212 33 190 87 133 111 C 68 145 -55 145 -120 113 C -169 91 -200 47 -192 -8 Z", "url(#gGreenDeep)", "#27461A", 8)
    leaf += path("M 0 -126 C -7 -52 -8 57 4 130 M -2 -22 Q -77 -57 -151 -24 M -2 31 Q -78 52 -142 82 M 6 -4 Q 81 -50 148 -32 M 7 44 Q 93 41 158 76", "none", "#9FCE66", 5, 'opacity=".52"')
    leaf += path("M -169 -22 C -130 -95 -37 -134 20 -115", "none", "#D7EC9A", 6, 'opacity=".4"')
    out += g(leaf, 256, 311, 14, 1.0)
    out += ell(256, 307, 152, 83, "url(#gSauceGold)", None, 0, 'opacity=".26"')
    out += g(_eggplant_half(0.91), 319, 225, 16)
    out += g(_eggplant_half(1.11), 229, 278, -8)
    out += garlic_bits([(103, 356), (385, 361), (395, 300), (173, 404), (337, 402), (297, 165), (385, 219)], 7, 13)
    out += scallions([(131, 393, 9, 20), (370, 420, 8, -20), (415, 337, 8, 20), (253, 178, 8, 15), (172, 215, 7, -15), (322, 140, 8, 20)], "#7DBE47")
    out += chili(356, 241, 50, 18, "#E74721", 0.92) + chili(207, 400, 44, -18, "#E74721", 0.88)
    out += sesame(120, 319, 20, 1.05) + sesame(393, 282, -15, 1.05) + sesame(314, 410, 20, 1.05) + sesame(242, 156, 10, 1.0)
    out += path("M 118 406 Q 245 456 392 409", "none", "#FFE6AC", 5, 'opacity=".24"')
    return out


def chives() -> str:
    out = _v2_shadow(174, 23)
    # oily glaze pool & a soft fan of tied green chive ribbons
    out += ell(252, 311, 152, 49, "url(#gOil)", None, 0, 'opacity=".23" transform="rotate(-9 252 311)"')
    blades = ""
    rng = random.Random(34)
    for i in range(13):
        u = (i - 6) / 6.0
        y0 = -9 + u * 55 + rng.uniform(-3, 3)
        y1 = -5 + u * 65 + rng.uniform(-5, 5)
        start_x = -216 + abs(u) * 14 + rng.uniform(-6, 6)
        end_x = 208 - abs(u) * 22 + rng.uniform(-8, 8)
        mid = 42 + u * 20 + rng.uniform(-8, 8)
        w = 14 + rng.uniform(-2.5, 3.0)
        fill = "url(#gGreenDeep)" if i in (0, 4, 8, 12) else ("url(#gGreen)" if i % 2 else "#9DD654")
        d = (
            f"M {start_x:.0f} {y0:.0f} Q {mid - 90:.0f} {y0 + 26:.0f} {mid:.0f} {y0 + 10:.0f} "
            f"T {end_x:.0f} {y1:.0f} Q {mid + 86:.0f} {y1 + 14:.0f} {mid - 3:.0f} {y0 + 10 + w:.0f} "
            f"Q {mid - 89:.0f} {y0 + 24 + w:.0f} {start_x:.0f} {y0 + w:.0f} Z"
        )
        blade = path(d, fill, "#2C521B", 5.2)
        blade += path(f"M {start_x + 18:.0f} {y0 + 5:.0f} Q {mid - 64:.0f} {y0 + 18:.0f} {mid:.0f} {y0 + 8:.0f} T {end_x - 28:.0f} {y1 - 3:.0f}", "none", "#DDF48C" if i % 2 else "#F3FFAE", 4.3, 'opacity=".54"')
        # charred, blistered leaf tips
        for cx, side in ((start_x + 18, -1), (end_x - 20, 1)):
            blade += g(ell(0, 0, 9, 22, "#2B1A0C", None, 0, 'opacity=".36"'), cx, y0 + w * .5 + u * 10, -20 + i * 3 + side * 12)
            blade += g(ell(0, 0, 4.5, 16, "#A86A22", None, 0, 'opacity=".45"'), cx + side * 9, y0 + w * .5 + 3, -20 + i * 3)
        blade += ell(start_x + 47, y0 + 8, 28, 4, "#F8FFD0", None, 0, 'opacity=".4" transform="rotate(-11)"')
        blades += blade
    out += g(blades, 256, 275, -8, 1.02)
    # tie band wrapped around the middle
    band = rect(-84, -8, 168, 22, 11, "url(#gGreenDeep)", "#2C511B", 5)
    band += ell(-67, -19, 24, 15, "none", "#3D6D24", 16) + ell(-67, -19, 24, 15, "none", "#A3D567", 8)
    band += ell(-67, -22, 25, 16, "none", "#3D6D24", 14) + ell(-67, -22, 25, 16, "none", "#B1DF76", 7)
    band += path("M -61 2 Q 0 13 61 1", "none", "#E4F6A8", 4, 'opacity=".55"')
    out += g(band, 252, 322, -7)
    # minced garlic, sesame, chilli flakes and spring onion
    out += garlic_bits([(143, 344), (186, 321), (279, 286), (338, 338), (311, 399), (206, 385), (369, 382), (133, 283), (262, 241)], 5.5, 11)
    out += sesame(182, 272, 20, 1.0) + sesame(329, 272, -20, 1.0) + sesame(283, 356, 20, 1.0) + sesame(213, 339, 0, 1.0) + sesame(360, 316, 25, 1.0)
    out += chili(347, 273, 47, 22, "#E74721", 0.88) + chili(158, 343, 40, -16, "#E74721", 0.86)
    out += seeds([(126, 311, 20), (203, 264, 0), (355, 409, 20), (295, 239, 0), (394, 342, 20)])
    return out


def _v2_lotus_slice(r: int, idx: int) -> str:
    s = path(
        f"M {-r} 1 C {-r} {-r * .48:.0f} {-r * .54:.0f} {-r * .96:.0f} 0 {-r} "
        f"C {r * .54:.0f} {-r * .96:.0f} {r} {-r * .48:.0f} {r} 1 C {r} {r * .48:.0f} {r * .52:.0f} {r * .96:.0f} 0 {r} "
        f"C {-r * .52:.0f} {r * .96:.0f} {-r} {r * .48:.0f} {-r} 1 Z",
        "url(#gPotato)", "#6B3F1B", 7,
    )
    # skin rim + roasted inner ring
    s += path(f"M {-r + 8} 1 C {-r + 8} {-r * .44:.0f} {-r * .49:.0f} {-r * .86:.0f} 0 {-r + 10} C {r * .49:.0f} {-r * .86:.0f} {r - 8} {-r * .44:.0f} {r - 8} 1 C {r - 8} {r * .45:.0f} {r * .47:.0f} {r * .86:.0f} 0 {r - 10} C {-r * .47:.0f} {r * .86:.0f} {-r + 8} {r * .45:.0f} {-r + 8} 1 Z", "url(#gCream)", None, 0, 'opacity=".58"')
    s += ell(0, 0, r * .88, r * .82, "none", "#C58A40", 5, 'opacity=".7"')
    s += highlight(-r * .27, -r * .3, r * .23, r * .13, -26, 0.4)
    # seven lotus-root holes, shaded for depth
    hr = r * .15
    pts = [(0, 0)]
    for k in range(6):
        a = math.radians(k * 60 + 30 + idx * 7)
        pts.append((math.cos(a) * r * .55, math.sin(a) * r * .52))
    for hx, hy in pts:
        s += ell(round(hx, 1), round(hy, 1), hr, hr * .95, "#9D6931", "#7B4B20", 3.5)
        s += ell(round(hx - hr * .19, 1), round(hy - hr * .24, 1), hr * .58, hr * .5, "#C28B4A", None, 0, 'opacity=".8"')
        s += ell(round(hx - hr * .33, 1), round(hy - hr * .35, 1), hr * .22, hr * .17, "#FFE1A1", None, 0, 'opacity=".7"')
    # grilled marks, crisp bubbles, chili & scallion
    for k in range(2):
        yy = -r * .67 + k * r * .55
        s += g(rect(-r * .55, -4, r * 1.1, 8, 4, "#5A2A10", None, 0, 'opacity=".4"'), 0, yy, 15 + idx * 4)
    for k in range(12):
        a = math.radians(k * 31 + idx * 47)
        rr = r * (0.34 + (k % 5) * 0.11)
        s += ell(round(math.cos(a) * rr, 1), round(math.sin(a) * rr * .9, 1), 3.2 + (k % 3), 2.2, "#FFE7A2" if k % 3 else "#9D5B24", None, 0, 'opacity=".52"')
    s += specks([(-r * .62, r * .22, 0), (-r * .32, -r * .48, 0), (r * .1, r * .61, 0), (r * .62, -r * .24, 0), (r * .17, -r * .11, 0)], "#CF421F", 4.4, 3, 0.85)
    s += g(rect(-5, -13, 10, 26, 4, "#76B642", "#345A20", 2.4), -r * .38, r * .15, 55) + g(rect(-4.5, -11, 9, 22, 4, "#AFDF77", None, 0), r * .37, -r * .27, -28)
    s += sesame(-r * .13, -r * .45, 20, 0.9) + sesame(r * .27, r * .33, -20, 0.9)
    return s


def lotus() -> str:
    out = _v2_shadow(171, 23)
    local = _v2_stick_handle(-238, 5, 238, -5, 14)
    for i, (x, y, rot, sc) in enumerate([(-151, -3, -8, 1.08), (-51, 3, 5, 1.15), (52, -1, -4, 1.17), (152, 5, 6, 1.06)]):
        local += g(_v2_lotus_slice(74 if i in (1, 2) else 68, i), x, y, rot, sc)
    out += g(local, 256, 273, -34, 1.03)
    out += garlic_bits([(111, 386), (401, 191), (396, 365)], 6, 10)
    out += scallions([(122, 384, 7, 20), (399, 361, 7, -20)], "#7FBE45")
    out += chili(104, 203, 41, 17, "#E33A20", 0.86)
    return out
# --- v2 toast, sweet potato and marshmallow --------------------------------
def _v2_toast_slice() -> str:
    top = (
        "M -155 -75 C -158 -118 -120 -151 -71 -150 C -32 -150 -5 -133 12 -110 "
        "C 32 -134 63 -149 99 -145 C 143 -140 165 -108 158 -72 L 148 104 "
        "Q 146 146 103 150 L -98 150 Q -142 149 -150 105 Z"
    )
    s = path(top, "url(#gGoldDeep)", "#612C0D", 9)
    inner = (
        "M -134 -70 C -136 -102 -107 -127 -69 -126 C -33 -126 -10 -111 5 -84 "
        "C 22 -113 57 -126 91 -122 C 126 -118 139 -96 134 -67 L 126 96 "
        "Q 123 126 91 127 L -87 127 Q -121 126 -127 95 Z"
    )
    s += path(inner, "url(#gCream)", "#C68D4B", 5)
    s += path("M -120 -72 C -121 -97 -99 -114 -68 -114 C -36 -114 -14 -99 0 -73 C 20 -108 56 -115 87 -112 C 113 -109 124 -94 123 -70", "none", "#FFF3D0", 7, 'opacity=".57"')
    # bread pores & toasted blush
    for x, y, rx, ry in [(-82, -46, 9, 6), (-47, 14, 8, 5), (28, -44, 10, 6), (76, 52, 9, 5), (-82, 70, 8, 5), (92, -67, 7, 4), (-28, -86, 6, 4), (38, 94, 8, 5), (-107, 29, 6, 4), (110, 21, 6, 4), (4, 32, 5, 4)]:
        s += ell(x, y, rx, ry, "#D5A05F", None, 0, 'opacity=".5" transform="rotate(-22)"')
        s += ell(x - 2, y - 2, rx * .35, ry * .35, "#FFF9E4", None, 0, 'opacity=".63"')
    for x, y, rx, ry, op in [(-96, -70, 34, 26, .24), (67, -78, 39, 23, .24), (-98, 92, 26, 20, .26), (67, 105, 44, 19, .25), (0, -22, 26, 35, .16), (120, 4, 12, 43, .18)]:
        s += ell(x, y, rx, ry, "#C17B33", None, 0, f'opacity="{op}" transform="rotate(-20 {x} {y})"')
    # grill stripes across the surface
    for x, ln in [(-73, 118), (-10, 142), (64, 126)]:
        s += g(rect(-ln / 2, -4, ln, 8, 4, "#7D461D", None, 0, 'opacity=".36"'), x, -78 - (x % 7), -63)
        s += g(rect(-ln / 2, -2, ln, 4, 2, "#FFF2C4", None, 0, 'opacity=".31"'), x + 2, -74, -63)
    return s


def toast() -> str:
    out = _v2_shadow(169, 24)
    back = g(_v2_toast_slice(), 333, 209, 17, 0.72)
    out += back
    front = _v2_toast_slice()
    # melting salted butter pat + honey drips on the front slice
    front += g(rect(-37, -28, 74, 60, 13, "url(#gGold)", "#985619", 5) + highlight(-13, -15, 18, 7, -18, 0.55) + rect(-28, 4, 56, 9, 4, "#D89131", None, 0, 'opacity=".36"'), 1, -13, -9)
    front += path("M -35 18 C -39 45 -54 65 -63 44 C -67 31 -57 21 -47 19 Z", "url(#gSauceGold)", "#9C5A1C", 4)
    front += path("M 33 20 C 46 48 54 70 67 43 C 72 30 62 20 50 19 Z", "url(#gSauceGold)", "#9C5A1C", 4)
    front += ell(-51, 35, 6, 9, "#FFFBDE", None, 0, 'opacity=".56"') + ell(58, 40, 5, 8, "#FFFBDE", None, 0, 'opacity=".54"')
    front += seeds([(-99, -41, 20), (-25, 87, -15), (66, -85, 15), (107, 19, 0), (22, -52, -20), (-69, 106, 15), (93, 96, 10)])
    front += scallions([(-105, 45, 7, 20), (58, -17, 7, -15), (81, -71, 6, 15), (-11, 106, 6, 20)], "#7EB947")
    out += g(front, 225, 271, -8, 0.92)
    out += _v2_glaze_drop(135, 394, 0.62, "gGold") + _v2_glaze_drop(394, 359, 0.54, "gGold") + sesame(392, 179, 20, 1.0) + sesame(122, 187, -15, 1.0)
    return out


def sweetpotato() -> str:
    out = _v2_shadow(168, 24)
    # fragrant steam behind the split skin
    out += steam(176, 226, 0.66, "#FFFFFF", 0.56) + steam(326, 212, 0.57, "#FFFFFF", 0.42) + steam(275, 177, 0.42, "#FFFFFF", 0.31)
    local = ""
    # roasted purple-red skin with organic teardrop ends
    local += path(
        "M -194 -26 C -185 -109 -103 -166 6 -164 C 111 -163 190 -102 201 -18 "
        "C 211 67 147 137 42 151 C -65 163 -164 123 -192 48 C -202 25 -201 2 -194 -26 Z",
        "url(#gSweetSkin)", "#3F1628", 9,
    )
    local += path("M -177 -30 C -164 -100 -91 -148 5 -146 C 99 -145 171 -94 184 -20 C 190 57 133 120 39 133 C -55 144 -143 110 -172 43", "none", "#F2B4D9", 7, 'opacity=".32"')
    local += highlight(-108, -91, 57, 18, -32, 0.2)
    local += path("M -166 6 Q -153 83 -93 111 M 154 -39 Q 178 27 144 88", "none", "#7D2B59", 5, 'opacity=".44"')
    # split open, jammy golden flesh with a toasted edge
    local += path(
        "M -158 -37 C -146 -94 -84 -127 -2 -121 C 83 -118 145 -70 151 -12 C 163 45 111 91 28 105 "
        "C -48 118 -124 82 -152 32 C -162 12 -164 -14 -158 -37 Z",
        "url(#gSweetFlesh)", "#844014", 8,
    )
    local += path("M -135 -37 C -123 -78 -70 -103 -5 -98 C 60 -94 115 -59 126 -12 C 137 33 95 69 24 82 C -36 93 -99 67 -128 26 C -138 9 -140 -14 -135 -37 Z", "url(#gEgg)", "#B36319", 5)
    local += path("M -122 -38 C -106 -67 -59 -88 -3 -84 C 52 -81 98 -53 111 -14", "none", "#FFF8C5", 11, 'opacity=".54"')
    local += highlight(-59, -53, 47, 18, -23, 0.42)
    local += path("M -109 27 Q -39 62 37 51 Q 93 41 118 -5", "none", "#D06D20", 6, 'opacity=".44"')
    # glossy sugar blisters, caramelized edges and fiber lines
    for x, y, rx, ry in [(-73, -61, 9, 6), (-11, -34, 7, 5), (73, -27, 8, 5), (61, 39, 8, 5), (-36, 45, 10, 5), (12, 19, 6, 4), (-89, 10, 6, 4), (107, 15, 5, 4), (9, 76, 8, 4), (-106, 39, 6, 3)]:
        local += ell(x, y, rx, ry, "#FFF7B9", None, 0, 'opacity=".7" transform="rotate(-24)"')
        local += ell(x + 2, y + 2, rx * .8, ry * .55, "#B86A1C", None, 0, 'opacity=".3"')
    local += path("M -91 -84 C -68 -102 -45 -107 -24 -105 M 21 62 Q 63 57 88 37 M -89 23 Q -84 48 -62 62", "none", "#8F4A18", 4.5, 'opacity=".44"')
    # butter pat melting into the flesh
    local += g(rect(-27, -38, 56, 46, 12, "url(#gGold)", "#98591B", 4) + highlight(-8, -26, 13, 6, -15, 0.58), 18, 13, 13)
    local += path("M 42 22 Q 58 61 67 36 Q 73 22 60 17 Z", "url(#gGold)", "#A4611C", 3.5)
    local += path("M -37 41 Q -29 73 -21 53 Q -16 40 -27 32 Z", "url(#gGold)", "#A4611C", 3.5)
    local += specks([(-128, -3, 0), (49, 93, 0), (122, 27, 0), (-58, 79, 0), (-153, 20, 0), (85, -63, 0), (26, -94, 0)], "#4B1828", 4.6, 2.6, 0.46)
    local += seeds([(-125, 10, 20), (-48, -91, -20), (55, -77, 15), (112, 33, -10), (-63, 82, 15), (44, 72, 0), (-4, -39, 15)])
    local += scallions([(-136, -34, 7, 20), (-96, 70, 6, -15), (91, 0, 7, 20), (39, -67, 6, -15)], "#7EB947")
    out += g(local, 252, 274, -21, 1.02)
    out += garlic_bits([(132, 399), (380, 194)], 5, 8) + sesame(122, 381, 20, 1.0) + sesame(399, 374, -20, 1.0)
    return out


def _v2_mallow_piece() -> str:
    s = path("M -48 -42 C -53 -68 -31 -84 -4 -82 C 25 -85 53 -68 48 -40 L 46 38 C 52 63 30 84 1 82 C -29 86 -53 67 -48 40 Z", "url(#gMallow)", "#6B431E", 7)
    # golden toasted shoulders and blistered spots
    s += ell(-8, -42, 37, 24, "url(#gToasted)", None, 0, 'opacity=".79" transform="rotate(-5)"')
    s += ell(8, 41, 35, 22, "url(#gToasted)", None, 0, 'opacity=".74"')
    s += ell(-20, -61, 18, 9, "#A75819", None, 0, 'opacity=".42" transform="rotate(-10 -20 -61)"')
    s += ell(21, 60, 17, 8, "#A75819", None, 0, 'opacity=".38"')
    s += path("M -29 -44 Q -8 -58 20 -42", "none", "#FFFDF1", 8, 'opacity=".7"')
    s += path("M -35 -19 Q -42 3 -36 22", "none", "#FFFFFF", 8, 'opacity=".54"')
    s += path("M 29 -20 Q 39 4 31 23", "none", "#FFF2D3", 5, 'opacity=".5"')
    s += g(ell(0, 0, 10, 27, "#713611", None, 0, 'opacity=".3"'), 2, 2, -30) + g(ell(0, 0, 9, 27, "#713611", None, 0, 'opacity=".26"'), -10, 0, 32)
    s += specks([(-22, -43, 0), (13, -32, 0), (23, 38, 0), (-19, 28, 0)], "#85501E", 4, 2.8, 0.48)
    return s


def marshmallow() -> str:
    out = _v2_shadow(172, 23)
    out += ell(253, 418, 130, 23, "url(#gSauceGold)", None, 0, 'opacity=".24"')
    local = _v2_stick_handle(-238, 9, 238, -9, 14)
    for i, (x, rr) in enumerate([(-165, -8), (-56, 6), (54, -5), (164, 7)]):
        local += g(_v2_mallow_piece(), x, 1, rr, 1.02)
        # stretchy melted foot on a couple of mallows
        if i in (0, 2):
            local += path(f"M {x - 15} 50 Q {x - 10} 83 {x + 2} 70 Q {x + 15} 84 {x + 23} 48 Z", "url(#gMallow)", "#6B431E", 4)
            local += ell(x + 3, 74, 8, 4, "#FFFBEB", None, 0, 'opacity=".7"')
    out += g(local, 256, 264, -34, 1.03)
    # crumbs & smoke-kissed garnish
    for x, y, r in [(117, 393, 6), (127, 403, 4), (116, 406, 3), (399, 343, 5), (389, 353, 4), (410, 351, 3), (130, 189, 4)]:
        out += circ(x, y, r, "#C4884E", "#67401D", 2)
    out += sesame(113, 377, 20, 0.95) + sesame(404, 367, -20, 0.95) + _v2_glaze_drop(396, 391, 0.45, "gGold")
    out += chili(106, 262, 36, 64, "#E74721", 0.8)
    return out


# --- v2 enoki, oysters and scallops ----------------------------------------
def enoki() -> str:
    out = _v2_shadow(176, 24)
    # crinkled silver-foil boat catching the garlic butter
    foil = path(
        "M -168 286 L -196 431 Q -102 457 -2 447 Q 115 459 200 420 L 178 282 "
        "Q 94 319 2 315 Q -83 313 -168 286 Z",
        "url(#gFoil)", "#46535B", 8,
    )
    foil += path("M -159 296 L -188 426 Q -112 449 -27 445 M -118 300 L -138 444 M -63 307 L -74 442 M -7 309 L -9 443 M 53 307 L 61 443 M 109 300 L 129 444 M 161 291 L 185 432", "none", "#F5FAFB", 5, 'opacity=".57"')
    foil += path("M -154 321 Q -48 358 62 350 Q 136 344 183 309", "none", "#3B4B56", 5, 'opacity=".43"')
    foil += path("M -171 303 L -181 371 L -174 407 M 174 299 L 189 372 M -112 392 Q -18 419 63 411", "none", "#FFFFFF", 6, 'opacity=".52"')
    # rich golden oil pooled inside the boat
    out += g(foil, 256, 16)
    out += ell(250, 342, 168, 63, "url(#gOil)", None, 0, 'opacity=".52"')
    out += ell(250, 325, 141, 38, "url(#gSauceGold)", None, 0, 'opacity=".68"')
    # enoki stems fan from the pool; each ends in a distinct little golden cap
    rng = random.Random(129)
    stems, caps = "", ""
    n = 25
    for i in range(n):
        t = (i - (n - 1) / 2) / ((n - 1) / 2)
        bx = 253 + t * 133 + rng.uniform(-4, 4)
        by = 353 - (1 - t * t) * 38 + rng.uniform(-6, 6)
        ex = 254 + t * 168 + (1 if i % 2 else -1) * rng.uniform(3, 13)
        ey = 152 + abs(t) ** 1.35 * 79 + rng.uniform(-12, 8)
        cx = bx + t * 22 + rng.uniform(-18, 18)
        cy = 250 + rng.uniform(-19, 19)
        col = ["#FFF8DF", "#F9E9C3", "#F2DAAE", "#FFFBE9"][i % 4]
        d = f"M {bx:.1f} {by:.1f} Q {cx:.1f} {cy:.1f} {ex:.1f} {ey:.1f}"
        stems += path(d, "none", "#76512D", 11.5) + path(d, "none", col, 7.2)
        stems += path(d, "none", "#FFFADF", 2.4, 'opacity=".65" transform="translate(-2 -2)"')
        # caps: tiny round mushroom buttons, edges kissed with garlic oil
        ang = math.degrees(math.atan2(ey - cy, ex - cx))
        cap = ell(0, 0, 14.5, 10.5, "url(#gGoldDeep)" if i % 3 else "#E8BF81", "#7A4B24", 4)
        cap += ell(-4, -3.5, 5.2, 3.2, "#FFF0C4", None, 0, 'opacity=".65"')
        cap += path("M -11 4 Q 0 10 11 4", "none", "#8D5324", 3, 'opacity=".5"')
        caps += g(cap, round(ex, 1), round(ey - 1, 1), ang + 90)
    out += stems + caps
    # sizzling garlic oil, scallion, chilli and sesame spooned across the fan
    out += ell(250, 284, 122, 36, "url(#gSauceGold)", None, 0, 'opacity=".76"')
    out += path("M 133 289 Q 110 256 153 234 Q 229 196 325 225 Q 376 240 372 277", "none", "#FFEEB1", 9, 'opacity=".52"')
    out += garlic_bits([(135, 277), (162, 302), (190, 254), (215, 274), (240, 302), (268, 258), (288, 280), (314, 302), (341, 264), (360, 291), (223, 234), (300, 241), (179, 230), (253, 222)], 6, 13)
    out += chili(139, 253, 48, -22, "#E74721", 0.95) + chili(319, 224, 51, 20, "#E74721", 0.93) + chili(362, 316, 38, -10, "#E74721", 0.8)
    out += scallions([(124, 302, 9, 25), (201, 218, 8, -20), (275, 247, 9, 15), (339, 307, 9, 25), (379, 242, 8, -15), (230, 319, 8, 15), (302, 279, 8, 20)], "#7FBE45")
    out += seeds([(176, 269, 20), (233, 231, 0), (284, 303, 15), (330, 277, -20), (375, 322, 15), (201, 304, 0), (258, 213, 20)])
    out += steam(172, 201, 0.52, "#FFFFFF", 0.42) + steam(329, 198, 0.45, "#FFFFFF", 0.34)
    return out


def _v2_oyster_open() -> str:
    outer = (
        "M -163 -4 L -153 -23 L -160 -42 L -141 -52 L -136 -75 L -110 -79 L -98 -101 L -68 -99 "
        "L -48 -119 L -19 -112 L 9 -130 L 37 -117 L 68 -121 L 92 -102 L 121 -96 L 136 -72 L 158 -56 "
        "L 155 -29 L 169 -6 L 157 15 L 164 39 L 144 52 L 137 75 L 111 83 L 92 104 L 62 98 L 33 113 "
        "L 4 99 L -25 108 L -46 93 L -77 96 L -97 77 L -125 73 L -135 50 L -158 38 L -149 17 Z"
    )
    s = path(outer, "url(#gOysterRough)", "#3C2833", 8)
    # layered, knobbly shell rim
    s += path("M -143 -31 C -137 -75 -95 -105 -45 -101 M 61 -118 C 103 -104 140 -76 144 -34 M 156 15 C 158 49 135 72 105 83 M -125 59 C -97 86 -62 94 -26 91", "none", "#F7E7DA", 6, 'opacity=".47"')
    s += path("M -151 -17 L -164 -13 M -137 -58 L -151 -67 M -95 -105 L -104 -118 M 109 -107 L 120 -117 M 147 -47 L 159 -55 M 150 39 L 164 47 M -134 66 L -148 79 M -37 101 L -45 113 M 79 95 L 88 107", "none", "#4A3641", 5, 'opacity=".6"')
    inner = (
        "M -141 -7 C -137 -49 -109 -82 -67 -92 C -35 -110 14 -111 49 -99 C 88 -91 124 -66 134 -32 "
        "C 147 6 136 43 108 63 C 77 86 36 91 4 85 C -34 95 -77 81 -101 61 C -127 47 -144 21 -141 -7 Z"
    )
    s += path(inner, "url(#gCream)", "#967E65", 5)
    s += path("M -128 -10 C -125 -51 -98 -77 -63 -84 C -31 -102 12 -103 47 -93 C 82 -86 113 -62 124 -31 C 136 4 126 36 101 53 C 72 76 34 81 2 76 C -35 86 -72 73 -95 54 C -118 39 -132 15 -128 -10 Z", "none", "#FFFFFF", 7, 'opacity=".66"')
    s += path("M -149 -8 C -146 -55 -110 -92 -66 -101 C -28 -122 22 -119 60 -105 C 103 -94 138 -62 143 -23 C 154 17 139 52 110 70 C 82 92 38 99 2 93 C -37 100 -81 84 -110 64", "none", "#B9A9B0", 5, 'opacity=".58"')
    # savoury garlic-butter sauce + plump oyster centre
    s += path(
        "M -116 -24 C -101 -64 -61 -85 -17 -79 C 19 -99 69 -86 101 -61 C 128 -40 127 -6 114 21 "
        "C 108 52 80 71 45 74 C 14 89 -30 80 -55 65 C -89 54 -117 30 -121 3 C -125 -8 -122 -17 -116 -24 Z",
        "url(#gSauceGold)", "#A56523", 5,
    )
    s += ell(0, 2, 70, 47, "url(#gCream)", "#9B632C", 5)
    s += ell(-5, -2, 58, 38, "#FFF2D4", None, 0, 'opacity=".58"')
    s += highlight(-23, -17, 25, 10, -20, 0.42)
    s += path("M -52 15 Q -11 39 46 18", "none", "#C68B43", 5, 'opacity=".52"')
    for k in range(5):
        s += path(f"M {-88 + k * 33} 51 Q {-64 + k * 29} 26 {-40 + k * 29} 40 T {12 + k * 22} 35", "none", "#FFF4CF", 4.5, 'opacity=".82"')
    s += garlic_bits([(-89, -26), (-57, -55), (-18, -49), (24, -61), (57, -42), (91, -23), (101, 15), (69, 6), (36, -12), (3, 24), (-38, 4), (-71, 20), (-29, 42), (47, 40), (8, -30), (87, 40)], 5.5, 12)
    s += scallions([(-117, -4, 8, 20), (-58, 56, 7, 20), (4, -66, 8, -15), (55, 57, 8, 20), (120, 5, 8, 15), (-27, -35, 6, 20), (73, -19, 6, -20)], "#7DBE45")
    s += chili(63, -51, 44, 18, "#E74721", 0.88) + chili(-43, 48, 35, -18, "#E74721", 0.84)
    s += seeds([(-70, 0, 20), (-21, -15, 0), (28, 20, 15), (72, 19, -20), (16, -37, 20), (104, -11, 0), (-47, 40, 20)])
    return s


def oyster() -> str:
    out = _v2_shadow(170, 24)
    out += _v2_shadow(146, 18, 420, 0.18)
    out += g(_v2_oyster_open(), 331, 216, 17, 0.72)
    out += g(_v2_oyster_open(), 240, 281, -9, 1.02)
    out += garlic_bits([(119, 367), (380, 331), (371, 394), (150, 414), (333, 418)], 6, 11)
    out += scallions([(126, 385, 8, 20), (375, 364, 8, -20), (393, 273, 7, 20)], "#7DBE45")
    out += _lemon_wedge(393, 405, 0.52, 24) + chili(112, 256, 39, -20, "#E74721", 0.86)
    out += sesame(107, 322, 20, 1.0) + sesame(386, 295, 20, 1.0)
    return out


def _v2_scallop_open() -> str:
    shell = path(
        "M -132 35 C -145 -9 -119 -59 -84 -88 C -55 -115 -25 -130 0 -130 "
        "C 25 -130 55 -115 84 -88 C 119 -59 145 -9 132 35 C 123 74 67 111 0 115 "
        "C -67 111 -123 74 -132 35 Z",
        "url(#gShell)", "#785A3D", 8,
    )
    # scallop ears near the top of the fan
    shell += path("M -63 -98 Q -103 -119 -118 -94 Q -99 -74 -74 -75 Z M 63 -98 Q 103 -119 118 -94 Q 99 -74 74 -75 Z", "url(#gShell)", "#785A3D", 7)
    # ribs radiating from the hinge
    for k in range(-6, 7):
        ang = k * 13.5
        if abs(ang) > 80:
            continue
        x1 = math.sin(math.radians(ang)) * 35
        y1 = 69 - math.cos(math.radians(ang)) * 24
        x2 = math.sin(math.radians(ang)) * 128
        y2 = 69 - math.cos(math.radians(ang)) * 203
        if abs(k) == 6:
            x2 *= .72; y2 = 69 + (y2 - 69) * .70
        shell += path(f"M {x1:.1f} {y1:.1f} Q {(x1+x2)/2 + k*2:.1f} {(y1+y2)/2 - 8:.1f} {x2:.1f} {y2:.1f}", "none", "#9B7B59", 4.2, 'opacity=".57"')
        shell += path(f"M {x1 + 3:.1f} {y1 - 4:.1f} Q {(x1+x2)/2 + k*2 + 5:.1f} {(y1+y2)/2 - 12:.1f} {x2 - k*2:.1f} {y2 + 12:.1f}", "none", "#FFFADE", 3, 'opacity=".67"')
    shell += path("M -113 37 C -108 64 -69 94 -6 99 C 59 96 108 67 117 29", "none", "#F9E4C5", 8, 'opacity=".64"')
    # golden garlic butter + glass noodles inside the fan
    inner = (
        "M -111 38 C -121 -2 -97 -48 -67 -72 C -38 -96 -17 -105 0 -105 C 17 -105 38 -96 67 -72 "
        "C 97 -48 121 -2 111 38 C 103 67 57 91 0 95 C -57 91 -103 67 -111 38 Z"
    )
    shell += path(inner, "url(#gSauceGold)", "#AE6F29", 5)
    for k in range(8):
        shell += path(f"M {-97 + k * 7} {40 - k * 1.5} Q {-70 + k * 11} {9 + k * 4} {-25 + k * 9} {34 - k * 3} T {88 - k * 4} {16 + k * 3}", "none", "#FFF0BD" if k % 3 else "#F6D694", 4.2, 'opacity=".82"')
    # seared scallop medallion with coral roe
    shell += circ(-4, 14, 55, "url(#gCream)", "#A66A2A", 6)
    shell += circ(-4, 13, 44, "url(#gSauceGold)", "#BA7A2F", 4)
    shell += circ(-4, 12, 26, "url(#gEgg)", "#FFE1A0", 3)
    shell += ell(-16, 0, 11, 5, "#FFFFFF", None, 0, 'opacity=".42" transform="rotate(-25 -16 0)"')
    shell += circ(-4, 13, 13, "#FFAB46", "#C26D1C", 3)
    shell += ell(-7, 10, 4, 3, "#FFE0A4", None, 0, 'opacity=".72"')
    shell += garlic_bits([(-82, 30), (-65, -17), (-38, -43), (-4, -48), (34, -40), (65, -13), (87, 31), (65, 52), (32, 63), (-28, 66), (-63, 51), (12, 73), (-4, -16), (22, 21)], 5.2, 11)
    shell += scallions([(-102, 35, 8, 20), (-35, 78, 7, 15), (41, 81, 8, -20), (104, 23, 8, 20), (0, -77, 7, 10), (-65, -33, 6, 25)], "#7CBD45")
    shell += chili(58, -49, 43, 18, "#E74721", 0.86) + chili(-36, 34, 32, -25, "#E74721", 0.76)
    shell += seeds([(-40, -8, 20), (30, 45, 0), (70, 17, 20), (-22, 29, 15), (14, -52, 0)])
    return shell


def scallop() -> str:
    out = _v2_shadow(170, 24)
    out += g(_v2_scallop_open(), 333, 222, 16, 0.70)
    out += g(_v2_scallop_open(), 240, 281, -8, 0.99)
    out += garlic_bits([(123, 392), (388, 375), (371, 414), (132, 211)], 6, 11)
    out += scallions([(113, 390, 8, 20), (395, 320, 8, -20), (366, 409, 7, 15)], "#7CBD45")
    out += _lemon_wedge(393, 405, 0.5, 24) + chili(111, 264, 37, -18, "#E74721", 0.84)
    out += sesame(122, 320, 20, 1.0) + sesame(376, 288, 20, 1.0)
    return out


def _v2_squid_whole_local() -> str:
    s = _v2_stick_handle(-2, -236, 12, 250, 15)
    # curly tentacle skirt below the mantle
    for i, (sx, ex, bend) in enumerate([(-44, -93, -24), (-23, -54, -33), (0, -13, -30), (21, 24, 27), (42, 69, 30), (55, 109, 20)]):
        d = f"M {sx} 116 C {sx + bend} 157 {ex - bend} 174 {ex - 6} 211 C {ex - 22} 233 {ex + 26} 231 {ex + 22} 198"
        s += path(d, "none", "#59250E", 28) + path(d, "none", "url(#gGoldDeep)" if i % 2 else "url(#gSquid)", 20)
        s += path(d, "none", "#FFE6AC", 4.5, 'opacity=".48" transform="translate(-3 -2)"')
        for cx, cy in [(ex - 4, 207), (ex + 12, 205), (ex + 12, 220), (sx + bend * .4, 163)]:
            s += circ(round(cx), round(cy), 5.5, "#FFE7AF", "#8F4B20", 3) + circ(round(cx - 1), round(cy - 1), 1.8, "#B56D2E", None, 0, 'opacity=".66"')
    # triangular side fins
    s += path("M -84 -77 Q -166 -115 -180 -45 Q -145 -35 -106 -2 Z", "url(#gSquid)", "#59250E", 7)
    s += path("M 84 -77 Q 166 -115 180 -45 Q 145 -35 106 -2 Z", "url(#gSquid)", "#59250E", 7)
    s += path("M -168 -73 Q -148 -93 -122 -80 M 168 -73 Q 148 -93 122 -80", "none", "#FFE4AD", 5, 'opacity=".4"')
    body = (
        "M -102 -88 C -61 -150 -29 -171 0 -171 C 29 -171 61 -150 102 -88 C 118 -27 82 48 39 106 "
        "L 0 142 L -39 106 C -82 48 -118 -27 -102 -88 Z"
    )
    s += path(body, "url(#gSquid)", "#57240D", 9)
    clip = '<clipPath id="v2squidclip"><path d="M -94 -87 C -56 -143 -26 -160 0 -160 C 26 -160 56 -143 94 -87 C 108 -29 75 42 34 98 L 0 131 L -34 98 C -75 42 -108 -29 -94 -87 Z"/></clipPath>'
    hatch = ""
    for k in range(-270, 270, 34):
        if k < -200 or k > 200:
            continue
        hatch += line(k, -174, k + 227, 130, "#6B2F0F", 5.5, 'opacity=".58"')
        hatch += line(k, 130, k + 227, -174, "#6B2F0F", 5.5, 'opacity=".58"')
    for k in range(-270, 270, 34):
        if k < -200 or k > 200:
            continue
        hatch += line(k + 4, -174, k + 231, 130, "#FFE5A5", 2.6, 'opacity=".46"')
        hatch += line(k + 4, 130, k + 231, -174, "#FFE5A5", 2.6, 'opacity=".46"')
    # golden sizzle glaze inside the scored body, then the crisp crosshatch
    inner = ell(-27, -83, 33, 80, "url(#gGold)", None, 0, 'opacity=".44" transform="rotate(-29 -27 -83)"') + ell(42, 24, 28, 65, "url(#gSauceGold)", None, 0, 'opacity=".36" transform="rotate(21 42 24)"')
    s += f"<defs>{clip}</defs><g clip-path=\"url(#v2squidclip)\">{inner}{hatch}</g>"
    s += path(body, "none", "#57240D", 9)
    s += path("M 0 -149 Q 31 -108 67 -66 M -71 -42 Q -82 25 -45 91", "none", "#FFF1BE", 7, 'opacity=".5"')
    s += path("M 72 -49 Q 94 -8 80 40", "none", "#8A4318", 6, 'opacity=".38"')
    s += seeds([(-51, -94, 20), (10, -115, -10), (-38, -24, 10), (48, -30, -20), (3, 11, 20), (-39, 69, -10), (34, 75, 20), (64, -99, 10), (-75, -49, 15)])
    s += specks([(-64, 16, 0), (38, -58, 0), (66, 45, 0), (-10, -31, 0), (-54, 97, 0), (19, 89, 0), (-85, -14, 0)], "#D94A22", 4.8, 2.8, 0.83)
    s += scallions([(-68, -102, 8, 25), (28, -72, 8, -20), (-13, 45, 7, 20), (50, 96, 7, -25), (-27, 113, 6, 25), (-88, 47, 6, 20), (73, -33, 6, -20)], "#7DBE45")
    s += chili(30, -128, 41, 22, "#E74721", 0.9) + chili(-78, 81, 36, -22, "#E74721", 0.85)
    return s


def _v2_banana_leaf(rx: int, ry: int, rot: float, cy: int) -> str:
    leaf = path("M -188 -10 C -160 -89 -79 -134 0 -130 C 79 -134 160 -89 188 -10 C 166 59 97 106 0 112 C -97 106 -166 59 -188 -10 Z", "url(#gGreenDeep)", "#244419", 8)
    leaf += path("M 0 -118 C -7 -49 -9 38 3 103 M -2 -19 Q -72 -43 -150 -18 M -2 23 Q -74 44 -138 67 M 4 -2 Q 75 -39 150 -22 M 5 34 Q 78 34 152 59 M -1 -69 Q -35 -85 -79 -79", "none", "#9FCE66", 5, 'opacity=".48"')
    leaf += path("M -167 -19 C -130 -76 -70 -106 -23 -106", "none", "#D7EC9A", 6, 'opacity=".42"')
    return g(leaf, 256, cy, rot, rx / 188, ry / 112)


def squid(variant: str) -> str:
    if variant == "tentacles":
        out = _v2_shadow(168, 24)
        out += _v2_banana_leaf(182, 110, 0, 318)
        out += ell(256, 321, 142, 72, "url(#gSauceOrange)", None, 0, 'opacity=".49"')
        # plump grilled mantle peeking from the top-right, so it still reads as squid
        mant = path("M 335 180 C 361 158 407 170 421 208 C 434 244 408 281 369 274 C 338 270 319 241 315 216 C 312 201 319 191 335 180 Z", "url(#gSquid)", "#57240D", 8)
        mant += path("M 342 203 Q 378 181 408 206 M 340 230 Q 369 254 398 246", "none", "#5B280F", 5, 'opacity=".53"')
        mant += highlight(364, 196, 28, 12, -20, 0.34)
        out += mant
        # curly tentacles with rows of suckers
        paths = [
            ("M 133 363 C 84 303 140 237 193 276 C 230 303 209 352 176 325", "gSauceOrange", 1),
            ("M 194 384 C 170 302 244 219 309 249 C 359 274 341 331 299 309", "gSauceOrange", 1),
            ("M 270 405 C 304 327 386 283 415 322 C 446 361 406 398 374 369", "gSauceOrange", 1),
            ("M 345 244 C 313 188 363 143 403 170 C 443 197 421 237 394 211", "gSauceOrange", 1),
            ("M 174 224 C 192 163 250 139 278 174 C 300 202 262 232 239 206", "gSauceOrange", 1),
            ("M 226 352 C 208 293 150 257 119 287 C 92 315 121 350 145 323", "gSauceOrange", 1),
        ]
        for i, (d, _, __) in enumerate(paths):
            out += path(d, "none", "#57240D", 44 if i in (1, 3) else 39)
            out += path(d, "none", "url(#gSquid)" if i in (0, 2, 4) else "url(#gSauceOrange)", 34 if i in (1, 3) else 30)
            out += path(d, "none", "#FFE6AB", 6.5, 'opacity=".44" transform="translate(-3 -5)"')
            out += path(d, "none", "#8E3C13", 4, 'opacity=".35" transform="translate(5 7)"')
            # caramelized char patches
            out += g(ell(0, 0, 11, 25, "#592409", None, 0, 'opacity=".39"'), 172 + i * 23, 301 + (i % 3) * 14, -48 + i * 29)
        for x, y, r in [(151, 294, 8.5), (177, 269, 7), (214, 327, 8), (240, 288, 8), (263, 255, 7), (299, 371, 8.5), (330, 321, 7.5), (344, 271, 8), (370, 345, 7), (392, 327, 7.5), (384, 191, 6), (363, 168, 7), (226, 170, 6.5), (246, 184, 7), (118, 315, 7), (137, 338, 6)]:
            out += circ(x, y, r, "#FFE2A2", "#824316", 3) + circ(x - r * .17, y - r * .16, r * .42, "#B36B2B", None, 0, 'opacity=".7"')
        out += garlic_bits([(147, 350), (252, 379), (326, 354), (388, 265), (211, 270), (348, 216)], 6, 10)
        out += scallions([(120, 344, 8, 25), (238, 305, 8, -15), (312, 391, 8, 30), (392, 342, 7, 15), (332, 176, 7, 25), (190, 238, 7, -20)], "#7DBE45")
        out += chili(117, 274, 43, -28, "#E74721", 0.9) + chili(363, 403, 39, 20, "#E74721", 0.87) + chili(285, 221, 35, 35, "#E74721", 0.82)
        out += sesame(150, 224, 20, 1.0) + sesame(310, 337, -20, 1.0) + sesame(404, 213, 0, 1.0) + sesame(258, 409, 15, 1.0)
        return out
    out = _v2_shadow(168, 24)
    out += ell(255, 430, 124, 20, "url(#gSauceGold)", None, 0, 'opacity=".25"')
    out += g(_v2_squid_whole_local(), 255, 257, 15, 1.03)
    out += sesame(115, 394, 20, 1.0) + sesame(400, 365, -20, 1.0) + scallions([(124, 360, 8, 20), (387, 398, 7, -20), (401, 230, 7, 20)], "#7DBE45")
    out += chili(106, 256, 38, 20, "#E74721", 0.83) + _lemon_wedge(389, 404, 0.5, 20)
    return out


def saury() -> str:
    out = _v2_shadow(171, 24)
    # brewed soy glaze under the fish
    out += ell(256, 385, 153, 50, "url(#gSauceDark)", None, 0, 'opacity=".28" transform="rotate(-12 256 385)"')
    fish = ""
    # elegant forked tail
    fish += path("M 153 -9 C 184 -25 208 -55 238 -71 C 227 -40 220 -18 221 -1 C 221 20 231 48 248 80 C 215 63 184 35 158 15 Z", "url(#gWoodDark)", "#47250F", 7)
    fish += path("M 185 0 Q 207 -20 222 -41 M 190 8 Q 209 30 226 52", "none", "#E0AA6C", 4, 'opacity=".44"')
    # dorsal & pectoral fins
    fish += path("M -57 -57 C -23 -111 51 -113 111 -80 C 66 -77 24 -70 -9 -55 Z", "url(#gFish)", "#4D2C1A", 6)
    fish += path("M -88 10 Q -110 54 -64 73 Q -58 43 -36 23 Z", "url(#gWoodDark)", "#4F2B17", 5)
    fish += path("M -76 26 Q -82 45 -69 57", "none", "#E9B579", 4, 'opacity=".46"')
    # long slender saury body
    fish += path("M -204 4 C -163 -59 -75 -80 5 -68 C 93 -58 152 -29 187 0 C 146 41 77 63 6 64 C -80 64 -163 45 -204 4 Z", "url(#gFishGrill)", "#452411", 8)
    fish += path("M -170 13 C -111 44 -39 51 33 45 C 101 40 149 22 175 4 C 131 43 67 58 6 59 C -71 61 -141 44 -170 13 Z", "#FFE8B8", None, 0, 'opacity=".67"')
    fish += path("M -163 -29 C -116 -60 -44 -71 21 -60 C 75 -51 122 -37 151 -16", "none", "#C5E7F4", 8, 'opacity=".52"')
    # glistening grilled skin patches
    for x, y, rx, ry, op in [(-53, -41, 38, 16, .24), (38, -44, 35, 16, .24), (90, -7, 27, 20, .2), (-93, 16, 32, 12, .18), (4, 24, 35, 10, .18)]:
        fish += ell(x, y, rx, ry, "#6C3717", None, 0, f'opacity="{op}" transform="rotate(-11 {x} {y})"')
    # head, eye, gill plate
    fish += circ(-151, -19, 21, "url(#gCream)", "#452411", 5) + circ(-155, -19, 11, "#23130B") + circ(-158, -23, 4, "#FFFFFF", None, 0, 'opacity=".94"')
    fish += path("M -201 8 Q -177 15 -159 10", "none", "#452411", 5, 'opacity=".7"')
    fish += path("M -111 -43 C -91 -13 -91 28 -104 48", "none", "#572F1A", 5.5, 'opacity=".65"')
    # scored knife cuts along the body
    for sx in (-64, -12, 42, 97):
        fish += path(f"M {sx} -54 Q {sx + 25} -3 {sx - 3} 53", "none", "#592B12", 6.5, 'opacity=".55"')
        fish += path(f"M {sx + 8} -44 Q {sx + 29} -1 {sx + 5} 41", "none", "#FFE4A8", 3, 'opacity=".55"')
    fish += specks([(-34, -34, 0), (17, -15, 0), (68, 23, 0), (-32, 38, 0), (111, -20, 0), (36, 42, 0), (-82, 25, 0), (132, 6, 0)], "#3F200E", 4.8, 3, 0.58)
    fish += specks([(-67, -18, 0), (6, -45, 0), (59, -25, 0), (16, 23, 0), (108, 9, 0), (-119, 22, 0), (75, 39, 0)], "#FFF3CE", 3.4, 2.4, 0.9)
    fish += scallions([(-23, -70, 8, 20), (77, -54, 7, -20), (142, -18, 6, 20)], "#7FBE45")
    fish += chili(103, 46, 43, -16, "#E74721", 0.86) + chili(-78, 63, 38, 15, "#E74721", 0.82)
    out += g(fish, 241, 254, -16, 1.04)
    out += _lemon_wedge(389, 392, 0.65, 24)
    out += garlic_bits([(128, 392), (378, 224), (158, 240)], 6, 10)
    out += scallions([(137, 398, 8, 20), (369, 163, 7, -20), (171, 173, 7, 25)], "#7FBE45")
    return out


def _v2_small_fish_fresh() -> str:
    s = path("M 96 3 C 68 -24 22 -37 -13 -32 C -44 -29 -65 -15 -82 3 C -65 17 -40 33 -5 35 C 25 37 65 26 97 8 Z", "url(#gFishSmall)", "#4D2B13", 6.5)
    s += path("M 85 3 C 96 -13 110 -30 129 -42 C 121 -21 118 -7 118 4 C 118 17 124 32 132 46 C 110 34 95 20 84 11 Z", "url(#gWoodDark)", "#4D2B13", 5.5)
    s += path("M -25 -32 Q 3 -52 36 -35 Q 11 -28 -25 -32 Z", "url(#gGoldDeep)", "#633814", 4.5)
    s += circ(-74, -8, 9.5, "#FFF3D2", "#4D2B13", 3) + circ(-76, -8, 4.8, "#25140C") + circ(-77.5, -9.5, 1.5, "#FFFFFF")
    s += path("M -82 7 Q -67 10 -57 5", "none", "#4D2B13", 3.5, 'opacity=".7"')
    for k in range(3):
        x = -45 + k * 37
        s += path(f"M {x} -29 Q {x + 15} 0 {x - 3} 30", "none", "#774019", 5, 'opacity=".55"')
        s += path(f"M {x + 5} -25 Q {x + 19} 0 {x + 3} 25", "none", "#FFE5A7", 2.6, 'opacity=".6"')
    s += highlight(-18, -20, 35, 7, -8, 0.38)
    s += specks([(-22, 12, 0), (16, -8, 0), (38, 21, 0), (-42, -6, 0), (9, 25, 0)], "#FFECBC", 3.4, 2.3, 0.88)
    s += specks([(-50, -15, 0), (-28, 19, 0), (27, -23, 0), (67, 13, 0)], "#6E3615", 4.2, 2.5, 0.55)
    return s


def capelin() -> str:
    out = _v2_shadow(168, 23)
    # light soy glaze on the plate-less platter shadow
    out += ell(254, 382, 132, 35, "url(#gSauceGold)", None, 0, 'opacity=".28" transform="rotate(-22 254 382)"')
    local = _v2_stick_handle(-225, 10, 230, -12, 14)
    for i, (x, y, rot, sc) in enumerate([(-127, 0, 10, 0.79), (0, 5, -7, 0.88), (129, -4, 11, 0.80)]):
        local += g(_v2_small_fish_fresh(), x, y, rot, sc)
    out += g(local, 256, 282, -24, 1.03)
    out += _lemon_wedge(391, 406, 0.58, 16)
    out += garlic_bits([(119, 377), (387, 213)], 6, 10)
    out += scallions([(135, 411, 8, 20), (374, 177, 7, -20), (145, 246, 6, 25)], "#7FBE45")
    out += sesame(119, 334, 10, 0.95) + sesame(348, 226, -15, 0.95) + sesame(211, 407, 20, 0.95) + sesame(410, 337, 20, 0.95)
    return out


def _v2_rib_lollipop(i: int) -> str:
    ink = "#4C1B0B"
    s = ""
    # long rib bone with a rounded knuckle at its tip
    s += rect(-15, 40, 30, 129, 15, "url(#gCream)", ink, 6)
    s += circ(0, 181, 24, "url(#gCream)", ink, 7)
    s += path("M -8 91 Q 1 99 8 91 M -12 112 Q 0 120 11 111", "none", "#B79368", 4.2, 'opacity=".6"')
    s += highlight(5, 176, 9, 10, -22, 0.5)
    # sticky glazed rib chop, broader at the top and hugging the bone
    meat = (
        "M -46 -37 C -53 -85 -35 -128 -3 -139 C 29 -131 52 -87 47 -39 L 39 62 "
        "C 36 91 23 105 2 107 C -21 105 -35 92 -38 63 Z"
    )
    s += path(meat, "url(#gRibs)", ink, 8)
    s += path("M -37 -46 C -41 -85 -26 -116 -2 -123 C 21 -117 38 -85 37 -46 L 30 58 C 27 80 17 91 2 92 C -13 90 -25 79 -28 57 Z", "url(#gMeatRed)", None, 0, 'opacity=".46"')
    s += highlight(-13, -74, 18, 39, 12, 0.3)
    s += path("M -31 -67 C -33 -93 -22 -111 -4 -114", "none", "#FFE6AF", 7, 'opacity=".49"')
    s += path("M 26 46 Q 21 79 4 88 Q -13 85 -23 58", "none", "#FFD28B", 5, 'opacity=".38"')
    # caramelized fat edge, glaze ribs & charcoal kisses
    s += path("M -43 -43 C -49 -82 -32 -120 -3 -131", "none", "#7B2B10", 6, 'opacity=".54"')
    s += path("M -31 -29 Q 0 -44 32 -29 M -34 7 Q 0 -9 34 8 M -33 37 Q 0 23 32 38", "none", "#FFBC6C", 5, 'opacity=".48"')
    s += g(rect(-37, -4, 74, 8, 4, "#44140A", None, 0, 'opacity=".43"'), -2, -43, -3)
    s += g(rect(-29, -4, 58, 8, 4, "#44140A", None, 0, 'opacity=".35"'), 3, 20, 4)
    s += g(rect(-22, -4, 44, 8, 4, "#44140A", None, 0, 'opacity=".31"'), 0, 66, -4)
    s += seeds([(-24, -92, 20), (8, -73, -15), (27, -47, 20), (-24, -14, 0), (10, 16, 20), (-23, 37, 10), (18, 66, -20), (0, 94, 10)])
    s += scallions([(-26, -64, 6, 20), (24, 4, 6, -15), (-16, 46, 5, 10), (13, -105, 5, -15)], "#7BBB46")
    s += _v2_glaze_drop(27, 63, 0.48, "gGold")
    return s


def ribs() -> str:
    out = _v2_shadow(172, 24)
    # dark slate serving board so the sticky red ribs glow
    board = rect(-193, -132, 386, 274, 42, "url(#gPlateDark)", "#161115", 8)
    board += rect(-178, -117, 356, 244, 33, "none", "#74666A", 4, 'opacity=".45"')
    board += path("M -165 -107 Q -143 -120 -113 -121 M 112 114 Q 146 107 164 88", "none", "#F5E8DB", 5, 'opacity=".24"')
    out += g(board, 256, 297, -13, 1.0)
    out += g(ell(0, 0, 151, 73, "url(#gSauceDark)", None, 0, 'opacity=".5"'), 256, 302, -20)
    local = ""
    for i, (x, y, rt) in enumerate([(-132, 23, -6), (-45, 4, 3), (44, -2, -2), (132, 12, 7)]):
        local += g(_v2_rib_lollipop(i), x, y, rt, 0.83)
    out += g(local, 256, 268, -20, 0.87)
    out += garlic_bits([(126, 383), (386, 352), (377, 402), (131, 208)], 6, 10)
    out += scallions([(112, 366, 8, 20), (397, 334, 8, -20), (366, 398, 7, 15), (382, 199, 7, 20)], "#7BBB46")
    out += sesame(398, 252, 20, 1.0) + sesame(129, 289, -15, 1.0)
    return out


def drumstick(variant: str) -> str:
    """Final chicken-leg shape: a plump oval meat with a tapered golden neck and a clear double-knuckle bone."""
    grad, ink = ("gDrumChar", "#48200D") if variant == "char" else ("gWingOrleans", "#621B0C")
    out = _v2_shadow(174, 24)
    out += ell(259, 420, 132, 23, "url(#gSauceDark)" if variant == "char" else "url(#gSauceGold)", None, 0, 'opacity=".34"')
    # golden, tapered neck joining meat to bone
    neck = "M -38 -10 C 14 -31 80 7 114 54 C 105 86 72 99 43 79 C 10 56 -20 26 -38 -10 Z"
    content = ""
    # long leg bone with the two-knuckle knuckle end, drawn behind everything
    content += path("M 78 61 L 195 130 L 175 159 L 63 90 Z", "url(#gCream)", ink, 7)
    content += circ(193, 146, 26, "url(#gCream)", ink, 7) + circ(168, 165, 22, "url(#gCream)", ink, 7)
    content += path("M 112 91 L 187 136 M 106 105 L 177 151", "none", "#BC986B", 4.2, 'opacity=".6"')
    content += highlight(191, 136, 10, 6, -20, 0.5) + highlight(167, 155, 8, 5, -20, 0.42)
    # ink underlay so the meat + neck read as one smooth silhouette
    content += ell(-51, -23, 136, 126, ink, "#3D190A", 7)
    content += path(neck, ink, ink, 13)
    # roasted skin fill over both, hiding the inner seam
    content += ell(-51, -23, 128, 118, f"url(#{grad})", None, 0)
    content += path(neck, f"url(#{grad})", None, 0)
    # glazed highlights and underside shade
    content += highlight(-65, -50, 49, 23, -20, 0.35)
    content += highlight(-75, -15, 20, 43, 21, 0.14)
    content += ell(-31, 5, 59, 25, "#FFDD9C", None, 0, 'opacity=".25" transform="rotate(23 -31 5)"')
    content += path("M -18 0 Q 28 8 73 53 M 13 36 Q 48 52 78 69", "none", ink, 4.5, 'opacity=".29"')
    content += path("M -145 -32 C -138 -68 -113 -92 -81 -105", "none", "#FFE8B4", 8, 'opacity=".37"')
    content += path("M -106 66 C -70 94 -24 103 21 94", "none", "#FFDE9A", 6, 'opacity=".27"')
    # crisp dimples / pores on the roasted skin
    for x, y, rr in [(-155, 21, 9), (-119, -47, 8), (-85, 49, 10), (-72, -78, 10), (-24, -62, 8), (5, 29, 9), (-3, -30, 7), (35, 16, 8), (-30, 68, 8), (28, -50, 7)]:
        content += ell(x, y, rr * 1.1, rr * .72, "#FFF1C2" if x % 3 else "#55240E", None, 0, f'opacity=".32" transform="rotate(-24 {x} {y})"')
    # tight grill stripes and caramelized char
    for x, y, ln, rt, op in [(-112, -43, 67, -58, .42), (-64, -4, 66, -54, .42), (-16, -28, 59, -56, .35), (11, 24, 55, -50, .35), (-89, 33, 60, -48, .38), (-33, 56, 49, -43, .31), (39, 9, 40, -40, .3)]:
        content += g(rect(-ln / 2, -4, ln, 8, 4, "#411708", None, 0, f'opacity="{op}"'), x, y, rt)
        content += g(rect(-ln / 2 + 2, -1.6, ln - 4, 3.2, 1.6, "#FFE7B2", None, 0, 'opacity=".28"'), x, y - 1, rt)
    # toasted blisters, pepper, sesame seeds & scallion
    for x, y, rx, ry, col, op in [(-121, 6, 19, 11, "#9B4A18", .34), (-66, 31, 24, 12, "#A85520", .3), (-56, -50, 22, 10, "#FFD08B", .24), (3, -14, 17, 9, "#9A4215", .28), (24, 37, 16, 8, "#FFD08B", .22), (-105, -59, 16, 8, "#FFD08B", .22)]:
        content += ell(x, y, rx, ry, col, None, 0, f'opacity="{op}" transform="rotate(-23 {x} {y})"')
    content += seeds([(-139, -25, 20), (-106, -71, 15), (-77, -39, -20), (-46, -19, 15), (-8, -51, 20), (19, -27, 15), (-101, 38, -10), (-49, 40, 20), (4, 42, 10), (39, 21, 25), (49, 65, 25), (-13, 78, 10), (-73, 77, -15)])
    content += scallions([(-88, -12, 7, 25), (-51, 59, 7, -15), (34, -43, 6, 20), (55, 71, 6, 15), (-126, 35, 6, 20)])
    if variant == "orleans":
        content += specks([(-141, 4, 0), (-107, 13, 0), (-84, -36, 0), (-52, -53, 0), (-19, 12, 0), (17, -38, 0), (28, 1, 0), (45, 41, 0), (-27, 85, 0), (-80, 66, 0)], "#A23413", 5, 3.2, 0.55)
        content += specks([(-111, -23, 0), (-69, -46, 0), (-36, 9, 0), (8, -15, 0), (23, 26, 0), (-122, 46, 0), (-66, 29, 0), (-11, 69, 0)], "#FFE1A4", 3.5, 2.5, 0.86)
        content += chili(28, 88, 43, 16, "#E74721", 0.88) + chili(65, -32, 38, 24, "#E74721", 0.83)
        content += _v2_glaze_drop(25, 58, 0.52, "gGold") + _v2_glaze_drop(-46, 95, 0.48, "gGold")
    else:
        content += specks([(-94, -53, 0), (-49, 12, 0), (12, 10, 0), (-110, 40, 0), (-16, -75, 0), (30, 54, 0), (-71, 86, 0)], "#FFCD6F", 3.8, 2.5, 0.88)
        content += specks([(-132, 12, 0), (-91, -17, 0), (-34, 28, 0), (16, 37, 0), (-57, 63, 0)], "#261008", 4, 2.6, 0.66)
        content += _v2_glaze_drop(22, 56, 0.5, "gGold")
    out += g(content, 248, 226, 23, 0.93)
    out += sesame(118, 382, 20, 1.05) + sesame(401, 375, -20, 1.05) + _v2_glaze_drop(122, 402, 0.5, "gGold")
    if variant == "orleans":
        out += chili(103, 361, 42, -25, "#DE351D", 0.9) + chili(398, 242, 38, 20, "#E23B20", 0.83)
    return out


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
