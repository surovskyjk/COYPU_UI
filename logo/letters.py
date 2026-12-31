"""The word COYPU. The letters are drawn here, they are not a font. Capitals from 8 to 88, stem 13, flat strokes 12.

Round letters stand out by 1 unit above and below, so that they look as tall as the straight ones.
The space between two letters is set by its area, not by a fixed distance, and no two letters come closer than NEAR.
"""
from math import cos, radians, sin

from outline import alignment, box, common, cut, grow, join, line, move, shape

STEM, FLAT, TOP, BASE, OVER = 13, 12, 8, 88, 1
AREA, DEPTH, NEAR = 20.5, 26, 11


def ellipse(x, y, rx, ry):
    k = 0.5522847
    return shape(f"M{x - rx} {y}C{x - rx} {y - k * ry} {x - k * rx} {y - ry} {x} {y - ry}C{x + k * rx} {y - ry} {x + rx} {y - k * ry} {x + rx} {y}"
                 f"C{x + rx} {y + k * ry} {x + k * rx} {y + ry} {x} {y + ry}C{x - k * rx} {y + ry} {x - rx} {y + k * ry} {x - rx} {y}Z")


def letters():
    r = 40 + OVER
    o = cut(ellipse(r, 48, r, r), ellipse(r, 48, r - STEM, r - FLAT))
    a = radians(40)
    c = cut(o, shape(f"M{r} 48L{r + 90 * cos(a)} {48 - 90 * sin(a)}V{48 + 90 * sin(a)}Z"))
    arms = [line(alignment([(35 + side * 28.6, 4, 0), (35, 54, 20), (35, 92, 0)]), STEM) for side in (-1, 1)]
    y = common(join(*arms), box(-6, TOP, 90, 80))
    bowl = cut(shape(f"M0 {TOP}H30.5A24 24 0 0 1 30.5 {TOP + 48}H0Z"),
               shape(f"M{STEM} {TOP + FLAT}H30.5A{24 - STEM} {24 - FLAT} 0 0 1 30.5 {TOP + 48 - FLAT}H{STEM}Z"))
    p = join(box(0, TOP, STEM, 80), bowl)
    turn = BASE + OVER - 31
    u = cut(shape(f"M0 {TOP}V{turn}A31 31 0 0 0 62 {turn}V{TOP}Z"), shape(f"M{STEM} 0V{turn}A{31 - STEM} {31 - FLAT} 0 0 0 {62 - STEM} {turn}V0Z"))
    return {"C": c, "O": o, "Y": y, "P": p, "U": u}


def sides(p):
    """How far the letter stays behind its own left and right edge, in 40 rows."""
    left, _, right, _ = p.bounds
    out = []
    for i in range(40):
        row = common(p, box(-50, TOP + 2 * i + 0.95, 400, 0.1))
        a, _, b, _ = row.bounds
        out.append((a - left, right - b))
    return out


def space(before, after):
    """The distance between two letters that gives the same area as every other pair."""
    low, high = -60.0, 60.0
    for _ in range(40):
        middle = (low + high) / 2
        area = sum(min(max(middle + b[1] + a[0], 0), DEPTH) for b, a in zip(before, after)) / len(before)
        low, high = (middle, high) if area < AREA else (low, middle)
    return low


def name(word="COYPU"):
    """The word as one outline, and its width."""
    shapes = letters()
    edges = {key: sides(p) for key, p in shapes.items()}
    x, placed = 0.0, []
    for i, key in enumerate(word):
        left, _, right, _ = shapes[key].bounds
        if i:
            x += space(edges[word[i - 1]], edges[key])
            while list(common(grow(placed[-1], NEAR), move(shapes[key], x - left)).segments):
                x += 0.25
        placed.append(move(shapes[key], x - left))
        x += right - left
    return join(*placed), x
