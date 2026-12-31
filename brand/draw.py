# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools==4.69.1", "skia-pathops==0.9.0", "resvg-py==0.6.0"]
# ///
"""Draws Billfold Labs' brand files beside this script; --check names the files that are stale.

    uv run brand/draw.py
    uv run brand/draw.py --check
"""
import math
import random
import re
import sys
from functools import lru_cache
from pathlib import Path

import pathops
import resvg_py
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).resolve().parent
AMBER, SLATE, MIST = "#E0A03F", "#24323F", "#E8EDF0"
TAGLINE = ["Know what you pay.", "Stop what you don’t use."]
NAME = "Billfold Labs"
BANNER_LABEL = f"Billfold Labs, with the word bill highlighted. {' '.join(TAGLINE)}"


@lru_cache(None)
def font(weight, optical_size):
    face = TTFont(HERE / "fonts" / "Bricolage.ttf")
    axes = {"wght": weight, "opsz": optical_size, "wdth": 100}
    return instantiateVariableFont(face, axes)


def heavy():
    return font(800, 96)


def plain(weight=500):
    return font(weight, 24)


def num(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def width(face, string, size, track=0):
    glyphs, cmap = face.getGlyphSet(), face.getBestCmap()
    scale = size / face["head"].unitsPerEm
    return sum(glyphs[cmap[ord(c)]].width * scale + track for c in string) - track


def text(face, string, x, y, size, color, track=0):
    """The string as one path with its baseline at y, so no viewer needs the typeface. Returns (svg, end x)."""
    glyphs, cmap = face.getGlyphSet(), face.getBestCmap()
    scale = size / face["head"].unitsPerEm
    commands = []
    for char in string:
        glyph = glyphs[cmap[ord(char)]]
        outline = pathops.Path()
        glyph.draw(TransformPen(outline.getPen(glyphSet=glyphs), (scale, 0, 0, -scale, x, y)))
        # Variable-font contours overlap; without this the overlaps draw as holes.
        outline.simplify(fix_winding=True, keep_starting_points=False)
        pen = SVGPathPen(None, ntos=num)
        outline.draw(pen)
        commands.append(pen.getCommands())
        x += glyph.width * scale + track
    return f'<path d="{"".join(commands)}" fill="{color}"/>', x - track


def svg(body, w, h, label, view=None):
    view = view or f"0 0 {w} {h}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{view}" '
            f'role="img" aria-label="{label}">{body}</svg>\n')


def swipe(x, y, w, h, seed):
    """One pull of a highlighter: flat pen, slightly uneven ends, a little tilt. The seed fixes its shape."""
    rng = random.Random(seed)

    def jitter(a):
        return rng.uniform(-a, a)

    t = h * .035
    points = [
        (x + h*.03 + jitter(3), y + t + jitter(2)), (x + w*.35, y + jitter(2)), (x + w*.7, y - t*.4 + jitter(2)),
        (x + w + jitter(3), y - t + jitter(2)), (x + w + h*.05 + jitter(3), y + h*.5),
        (x + w - h*.02 + jitter(3), y + h - t + jitter(2)), (x + w*.6, y + h + jitter(2)),
        (x + w*.25, y + h + t*.5 + jitter(2)), (x - h*.02 + jitter(3), y + h + t + jitter(2)),
        (x - h*.05 + jitter(3), y + h*.5),
    ]
    path = f"M{num(points[0][0])} {num(points[0][1])}"
    n = len(points)
    for i in range(n):  # Catmull-Rom, tight at the corners
        p0, p1, p2, p3 = points[i-1], points[i], points[(i+1) % n], points[(i+2) % n]
        c1 = (p1[0] + (p2[0]-p0[0]) * .10, p1[1] + (p2[1]-p0[1]) * .10)
        c2 = (p2[0] - (p3[0]-p1[0]) * .10, p2[1] - (p3[1]-p1[1]) * .10)
        path += f"C{num(c1[0])} {num(c1[1])} {num(c2[0])} {num(c2[1])} {num(p2[0])} {num(p2[1])}"
    return f'<path d="{path}Z" fill="{AMBER}"/>'


def wordmark(canvas, baseline, size, ink):
    """The name on one line, centred on the canvas, with "bill" highlighted."""
    face = heavy()
    track = -size * .019
    bill = width(face, "bill", size, track) + track
    air = size * .045
    # The highlighter overhangs the letters on the left, so centring the letters alone looks off.
    x = (canvas - bill - air - width(face, "fold labs", size, track)) / 2 + size*.05
    out = swipe(x - size*.045, baseline - size*.79, bill + size*.05, size*.90, 17)
    # "bill" sits on amber, so it stays slate on dark pages too.
    out += text(face, "bill", x, baseline, size, SLATE, track)[0]
    return out + text(face, "fold labs", x + bill + air, baseline, size, ink, track)[0]


def centred(string, canvas, baseline, size, ink):
    face = plain()
    return text(face, string, (canvas - width(face, string, size)) / 2, baseline, size, ink)[0]


def banner(dark=False):
    ink = MIST if dark else SLATE
    out = wordmark(1280, 208, 240, ink) + centred(" ".join(TAGLINE), 1280, 318, 54, ink)
    return svg(out, 1280, 350, BANNER_LABEL)


def phone(dark=False):
    ink = MIST if dark else SLATE
    out = wordmark(640, 108, 120, ink)
    for i, line in enumerate(TAGLINE):
        out += centred(line, 640, 186 + i * 54, 44, ink)
    return svg(out, 640, 260, BANNER_LABEL)


def mark(corner, word="bill", below=0):
    """The square mark; the single "b" is for sizes under 24 pixels. `below` adds clear space under it."""
    face = heavy()
    size = 176 if word == "bill" else 300
    track = -size * .02
    start = 128 - width(face, word, size, track) / 2
    out = f'<rect width="256" height="256" rx="{corner}" fill="{AMBER}"/>'
    out += text(face, word, start, 128 + size * .36, size, SLATE, track)[0]
    return svg(out, 256, num(256 + below), NAME)


def lockup(lines, ink):
    """The name with "bill" highlighted, on one line or two."""
    face = heavy()
    size, x = 190, 14
    track = -size * .024
    bill = width(face, "bill", size, track) + track
    one_line = len(lines) == 1
    y = 128 + size * .345 if one_line else size * .84
    step = size * .80
    out = swipe(x - size*.045, y - size*.79, bill + size*.05, size*.90, 17)
    out += text(face, "bill", x, y, size, SLATE, track)[0]
    end = 0
    for i, line in enumerate(lines):
        path, right = text(face, line, x + bill + size*.05, y + i * step, size, ink, track)
        out, end = out + path, max(end, right)
    w = math.ceil(end + 12)
    h = 256 if one_line else math.ceil(y + step + size * .1)
    # Room for the highlighter's uneven left edge.
    return svg(out, w + 12, h + 8, NAME, view=f"-12 -4 {w + 12} {h + 8}")


def badge(icon, label, value):
    face = plain(700)
    x, drawing = 8, ""
    source = HERE / "icons" / f"{icon}.svg"
    if source.exists():
        shape = re.search(r'<path d="([^"]+)"', source.read_text())[1]
        drawing, x = f'<path transform="translate(7 4) scale(.5)" d="{shape}" fill="{AMBER}"/>', 24
    left, end = text(face, label, x, 14.2, 12, "#FFFFFF")
    split = round(end + 7)
    right, end = text(face, value, split + 7, 14.2, 12, SLATE)
    w = round(end + 8)
    body = (f'<rect width="{split}" height="20" fill="{SLATE}"/>'
            f'<rect x="{split}" width="{w - split}" height="20" fill="{AMBER}"/>{drawing}{left}{right}')
    return svg(body, w, 20, f"{label}: {value}")


def private(color):
    path, end = text(plain(600), "Private for now", 20, 13.6, 11, color)
    w = round(end + 8)
    body = (f'<rect x=".5" y=".5" width="{w - 1}" height="19" rx="9.5" fill="none" stroke="{color}"/>'
            f'<rect x="8" y="8.5" width="7" height="6" rx="1" fill="{color}"/>'
            f'<path d="M9.5 9V7.2a2 2 0 0 1 4 0V9" fill="none" stroke="{color}" stroke-width="1.2"/>{path}')
    return svg(body, w, 20, "Private for now")


def social():
    """The shared-link picture: the banner on white at GitHub's 1280 by 640.

    At nine tenths its letters survive a site that crops to 1200 by 630.
    """
    inner = re.sub(r"^<svg[^>]*>|</svg>\s*$", "", banner())
    body = f'<rect width="1280" height="640" fill="#FFFFFF"/><g transform="translate(64 162.5) scale(.9)">{inner}</g>'
    return svg(body, 1280, 640, BANNER_LABEL)


def png(source, w, h):
    return bytes(resvg_py.svg_to_bytes(svg_string=source, width=w, height=h))


def files():
    out = {
        "banner.svg": banner(), "banner-dark.svg": banner(dark=True),
        "phone.svg": phone(), "phone-dark.svg": phone(dark=True),
        "mark.svg": mark(58), "icon.svg": mark(58), "small.svg": mark(58, "b"), "avatar.svg": mark(0),
        # The profile heading centres this picture; the space under the mark, 6 of its 46 pixels, lifts the mark
        # onto the middle of the heading's letters. GitHub drops styles, so the picture carries the offset.
        "heading-mark.svg": mark(58, below=38.4),
        "horizontal-on-light.svg": lockup(["fold labs"], SLATE), "horizontal-on-dark.svg": lockup(["fold labs"], MIST),
        "stacked-on-light.svg": lockup(["fold", "labs"], SLATE), "stacked-on-dark.svg": lockup(["fold", "labs"], MIST),
        "private-light.svg": private("#59636E"), "private-dark.svg": private("#9198A1"),
    }
    for icon, label, value in [("swift", "Swift", "iPhone app"), ("astro", "Astro", "website"),
                               ("typescript", "TypeScript", "code"), ("bun", "Bun", "checks"), ("flox", "Flox", "dev env")]:
        out[f"badges/{icon}.svg"] = badge(icon, label, value)
    out = {name: source.encode() for name, source in out.items()}
    out["avatar.png"] = png(out["avatar.svg"].decode(), 1024, 1024)
    out["social-preview.png"] = png(social(), 1280, 640)
    return out


def main():
    drawn = files()
    if "--check" in sys.argv[1:]:
        stale = [name for name, data in drawn.items()
                 if not (HERE / name).is_file() or (HERE / name).read_bytes() != data]
        if stale:
            sys.exit("Stale, run `uv run brand/draw.py`: " + ", ".join(stale))
        print(f"{len(drawn)} brand files are current")
        return
    (HERE / "badges").mkdir(exist_ok=True)
    for name, data in drawn.items():
        (HERE / name).write_bytes(data)
    print(f"drew {len(drawn)} brand files")


if __name__ == "__main__":
    main()
