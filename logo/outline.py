"""Shapes joined and cut as real outlines. No clip paths and no masks: Qt SVG does not draw clip paths, so an icon that needs one breaks in the desktop apps."""
import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.svgLib.path import parse_path

from curves import path as alignment


def shape(d):
    p = pathops.Path()
    parse_path(d, p.getPen(glyphSet=None))
    return p


def corners(*points):
    """Closed shape through corners (x, y, smallest radius), joined by transition curves."""
    return shape(alignment(list(points), True))


def disc(x, y, r):
    return shape(f"M{x - r} {y}A{r} {r} 0 1 1 {x + r} {y}A{r} {r} 0 1 1 {x - r} {y}Z")


def box(x, y, w, h, r=0):
    """`r` rounds the two lower corners, as on a tooth."""
    if not r:
        return shape(f"M{x} {y}H{x + w}V{y + h}H{x}Z")
    return shape(f"M{x} {y}H{x + w}V{y + h - r}A{r} {r} 0 0 1 {x + w - r} {y + h}H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}Z")


def line(d, width):
    p = shape(d)
    p.stroke(width, pathops.LineCap.BUTT_CAP, pathops.LineJoin.MITER_JOIN, 4)
    p.convertConicsToQuads()
    p.simplify()
    return p


def join(first, *others):
    for other in others:
        first = pathops.op(first, other, pathops.PathOp.UNION)
    return first


def cut(first, *others):
    for other in others:
        first = pathops.op(first, other, pathops.PathOp.DIFFERENCE)
    return first


def common(a, b):
    return pathops.op(a, b, pathops.PathOp.INTERSECTION)


def move(p, x=0.0, y=0.0, k=1.0):
    out = pathops.Path()
    p.draw(TransformPen(out.getPen(glyphSet=None), (k, 0, 0, k, x, y)))
    return out


def edge(p, width):
    """A line along the outline, half of it on each side."""
    out = pathops.Path(p)
    out.stroke(width, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    out.convertConicsToQuads()
    out.simplify()
    return out


def grow(p, by):
    return join(p, edge(p, 2 * by))


def shrink(p, by):
    return cut(p, edge(p, 2 * by))


def data(p):
    pen = SVGPathPen(None, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    p.draw(pen)
    return pen.getCommands()
