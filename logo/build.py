#!/usr/bin/env python3
"""Writes every logo file. Needs: pip install fonttools skia-pathops"""
import shutil
from pathlib import Path

import pathops
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from head import badge, head, on_rail
from letters import name
from outline import cut, data, move

HERE = Path(__file__).resolve().parent
FONT = TTFont(HERE.parent / "fonts" / "IBMPlexSans-Regular.ttf")
BLUE, WHITE, BLACK, INK, PALE, ORANGE = "#1A4F9C", "#FFFFFF", "#000000", "#17212B", "#E1E6EB", "#F39A1E"

# key: name, disc on light grounds, disc on dark grounds. The head is always white.
APPS = {
    "coypu": ("", BLUE, "#3A7BD5"),
    "speed": ("Speed", BLUE, "#3A7BD5"),
    "feeder": ("Feeder", "#1B98C9", "#1B98C9"),
    "karto": ("Karto", "#3C8C4A", "#388E4A"),
    "builder": ("Builder", "#0F6067", "#207E88"),
    "designer": ("Designer", "#7B3F14", "#B56930"),
    "cadastre": ("Cadastre", "#C94A93", "#C94A93"),
    "launcher": ("Launcher", INK, "#54606B"),
}


def text(words, x, base, size):
    glyphs, names, k = FONT.getGlyphSet(), FONT.getBestCmap(), size / FONT["head"].unitsPerEm
    out = pathops.Path()
    for letter in words:
        glyph = glyphs[names[ord(letter)]]
        glyph.draw(TransformPen(out.getPen(glyphSet=glyphs), (k, 0, 0, -k, x, base)))
        x += glyph.width * k
    out.simplify()
    return out, x


def ink(p, colour):
    return f'<path fill="{colour}" d="{data(p)}"/>'


def save(file, body, width=96.0, height=96):
    path = HERE / file
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}" height="{height}" viewBox="0 0 {width:g} {height}">{body}</svg>\n', encoding="utf-8")


def icon(disc, teeth, small=False, whiskers=True):
    round_, animal, bite = badge(True, small, whiskers)
    return ink(round_, disc) + ink(animal, WHITE) + ink(bite, teeth)


def mark(light, colour, teeth, small=False):
    body, bite = head(light, small)
    k, x, y = 0.755, 1.5, 9
    return ink(move(body, x, y, k), colour) + ink(move(bite, x, y, k), teeth)


def beside(words, disc, teeth, colour):
    """Icon, COYPU, name of the app. The icon is twice as high as the capitals."""
    letters, width = name()
    x, end = 116, 116 + width * 0.6
    body = icon(disc, teeth) + ink(move(letters, x, 48 - 48 * 0.6, 0.6), colour)
    if words:
        more, end = text(words, end + 18, 72, 68.8)
        body += ink(more, colour)
    return body, round(end + 2, 1)


def wide(colour, line, teeth, light=False):
    """COYPU stands on the rail. Capitals 49.6 high, rail 8 like the stems, gap 8. Only for the family, never with the name of an app."""
    letters, width = name()
    letters, end = move(letters, 0, 66 - 88 * 0.62, 0.62), width * 0.62
    animal, bite = on_rail(end + 6, 0.827, light)
    return ink(animal, line) + ink(bite, teeth) + ink(letters, colour), round(end + 6 + 118 * 0.827, 1)


if __name__ == "__main__":
    for folder in ("mark", "icon", "icon-small", "icon-16", "icon-window", "icon-window-on-dark", "name", "name-on-dark", "wide"):
        shutil.rmtree(HERE / folder, ignore_errors=True)
    for size, small in (("", False), ("-small", True)):
        save(f"mark/head{size}.svg", mark(False, BLUE, ORANGE, small))
        save(f"mark/head{size}-one-colour.svg", mark(False, BLUE, BLUE, small))
        save(f"mark/head{size}-black.svg", mark(False, BLACK, BLACK, small))
        save(f"mark/head{size}-on-dark.svg", mark(True, PALE, ORANGE, small))
        save(f"mark/head{size}-on-dark-one-colour.svg", mark(True, PALE, PALE, small))
        round_, animal, bite = badge(small=small)
        save(f"mark/badge{size}-black.svg", ink(cut(round_, animal, bite), BLACK))
    for key, (words, light, dark) in APPS.items():
        if key != "coypu":
            save(f"icon/{key}.svg", icon(light, ORANGE))
            save(f"icon-small/{key}.svg", icon(light, ORANGE, small=True))
            save(f"icon-16/{key}.svg", icon(light, ORANGE, small=True, whiskers=False))
            save(f"icon-window/{key}.svg", icon(light, WHITE, small=True))
            save(f"icon-window-on-dark/{key}.svg", icon(dark, WHITE, small=True))
        save(f"name/{key}.svg", *beside(words, light, ORANGE, INK))
        save(f"name-on-dark/{key}.svg", *beside(words, dark, ORANGE, PALE))
    save("wide/coypu.svg", *wide(INK, BLUE, ORANGE))
    save("wide/coypu-on-dark.svg", *wide(PALE, PALE, ORANGE, light=True))
    save("wide/coypu-black.svg", *wide(BLACK, BLACK, BLACK))
    for path in HERE.rglob("*.svg"):
        source = path.read_text(encoding="utf-8")
        assert not any(tag in source for tag in ("clipPath", "<mask", "stroke=", " id=")), f"{path.name} needs more than outlines"
