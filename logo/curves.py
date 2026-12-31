"""Paths made like a railway alignment: straight, transition curve (clothoid), arc, transition curve, straight."""
from math import atan2, cos, hypot, pi, sin, tan

STEPS = 24


def corner(angle, share):
    """A corner that turns by `angle` with smallest radius 1. `share` is the part turned in the transitions."""
    transition, arc = share * angle, (1 - share) * angle
    length = 2 * transition + arc
    x = y = heading = 0.0
    step = length / (8 * STEPS)
    points = [(0.0, 0.0, 0.0, 0.0)]
    for i in range(8 * STEPS):
        s = (i + 0.5) * step
        bend = min(1.0, s / transition, (length - s) / transition) if transition else 1.0
        middle = heading + bend * step / 2
        x, y, heading = x + cos(middle) * step, y + sin(middle) * step, heading + bend * step
        if (i + 1) % STEPS == 0:
            points.append((x, y, heading, (i + 1) * step))
    return points, x - y / tan(angle)


def path(points, closed=False, share=0.6):
    """SVG path through corners (x, y, smallest radius)."""
    n, out = len(points), "" if closed else f"M{points[0][0]:.2f} {points[0][1]:.2f}"
    for i in range(n) if closed else range(1, n - 1):
        (ax, ay, _), (bx, by, radius), (cx, cy, _) = points[i - 1], points[i], points[(i + 1) % n]
        start = atan2(by - ay, bx - ax)
        turn = (atan2(cy - by, cx - bx) - start + pi) % (2 * pi) - pi
        side = 1 if turn > 0 else -1
        shape, tangent = corner(abs(turn), share)
        reach = tangent * radius
        if reach > min(hypot(bx - ax, by - ay), hypot(cx - bx, cy - by)) + 0.05:
            raise ValueError(f"radius {radius} does not fit at {bx}, {by}")
        ox, oy = bx - cos(start) * reach, by - sin(start) * reach
        run = [(ox + radius * (x * cos(start) - side * y * sin(start)), oy + radius * (x * sin(start) + side * y * cos(start)),
                start + side * h, s * radius) for x, y, h, s in shape]
        out += f'{"L" if out else "M"}{run[0][0]:.2f} {run[0][1]:.2f}'
        for (px, py, ph, ps), (qx, qy, qh, qs) in zip(run, run[1:]):
            k = (qs - ps) / 3
            out += f"C{px + cos(ph) * k:.2f} {py + sin(ph) * k:.2f} {qx - cos(qh) * k:.2f} {qy - sin(qh) * k:.2f} {qx:.2f} {qy:.2f}"
    return out + ("Z" if closed else f"L{points[-1][0]:.2f} {points[-1][1]:.2f}")
