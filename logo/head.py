"""The head of the coypu, turned half towards the viewer. Grid 96 x 96.

Two drawings of one head: `light=False` is a dark head with a light muzzle, for light grounds.
`light=True` is a light head on a dark ground, where a line marks the muzzle. Never invert one to get the other.
"""
from math import cos, pi, radians, sin

from outline import box, common, corners, cut, disc, edge, grow, join, move, shape, shrink

SKULL = [(5.5, 40, 26), (26, 13, 24), (62, 16.5, 14), (84.5, 24.5, 9), (94, 42, 10), (91.5, 66, 6), (86.5, 71.5, 3)]
BADGE = [(-8, 48, 24), (16, 24, 16), (34, 14, 14)] + SKULL[2:]  # in the disc the neck runs behind the ring
EAR = (23, 20.5)  # small and set far back, as a coypu has them


def whisker(x, y, heading, length, turn, root, tip):
    """Drawn like a track that leaves a turnout: straight at the root, then a transition curve."""
    steps, left, right = 24, [], []
    for i in range(steps + 1):
        at = radians(heading) + radians(turn) * (i / steps) ** 2
        half = (root + (tip - root) * i / steps) / 2
        left.append((x - sin(at) * half, y + cos(at) * half))
        right.append((x + sin(at) * half, y - cos(at) * half))
        middle = radians(heading) + radians(turn) * ((i + 0.5) / steps) ** 2
        x, y = x + cos(middle) * length / steps, y + sin(middle) * length / steps
    return shape("M" + "L".join(f"{a:.3f} {b:.3f}" for a, b in left + right[::-1]) + "Z")


def oval(x, y, wide, high, turn):
    a, k = radians(turn), 0.5523
    at = lambda u, v: f"{x + u * wide * cos(a) - v * high * sin(a):.3f} {y + u * wide * sin(a) + v * high * cos(a):.3f}"
    return shape(f"M{at(-1, 0)}C{at(-1, -k)} {at(-k, -1)} {at(0, -1)}C{at(k, -1)} {at(1, -k)} {at(1, 0)}"
                 f"C{at(1, k)} {at(k, 1)} {at(0, 1)}C{at(-k, 1)} {at(-1, k)} {at(-1, 0)}Z")


def ears(x, y, size=1.0):
    """The near ear, its hollow, and the tip of the far ear behind the forehead."""
    near = oval(0, 0, 8.2, 6.8, -32)
    hollow = cut(oval(0.8, 1.3, 5, 3.5, -32), oval(4, 5.7, 5.4, 4, -32))
    return move(near, x, y, size), move(hollow, x, y, size), oval(64, 17.6, 6.2 * size, 4.8 * size, 17)


def tooth(*points, r=1.4):
    return corners(*[(x, y, r) for x, y in points])


def head(light=False, small=False, far=True, whiskers=True, neck=((4, 90, 0.1),), front=((87.5, 90, 9),), ear=EAR, reach=1.0, skull=SKULL):
    """Head and teeth, two outlines. `small` is for 32 px and less, without `whiskers` for 16 px. `far` draws the whiskers on the far side, `reach` is their length."""
    near_ear, hollow, far_ear = ears(*ear, 1.12 if small else 1)
    skull = join(corners(*neck, *skull, *front), near_ear, far_ear)
    root = -1.6 if light else 0  # the whiskers start at the cheek line, or inside the light muzzle
    muzzle = common(corners((55.5, 41, 9), (72, 29, 8), (99, 29, 4), (99, 66, 4), (78, 67.5, 4), (66, 69, 6), (52.5, 60, 8)), shrink(skull, 4.4 if small else 3.2))
    if small:
        eye = disc(43, 36.5, 5.6)
        nose = join(corners((64.5, 31, 5), (77, 27, 5), (91, 31, 5), (89.5, 43.5, 6), (78.5, 51, 4), (66, 44, 6)), shape("M75.8 46H80.8L80 68H76.2Z"))
        teeth = join(tooth((67, 63), (76, 63), (76, 81.5), (69, 80.5), r=1.6), tooth((78.8, 63), (87.4, 63), (85.6, 80.5), (78.8, 81.5), r=1.6))
        near = [whisker(54 + root, 54, 184, 38, -14, 4.4, 2.6), whisker(56 + root, 61, 168, 42, -36, 4.4, 2.6)]
        beyond = [whisker(94, 48, -8, 20, -14, 4.4, 2.6), whisker(93.5, 57, 6, 20, 14, 4.4, 2.6)]
        gap, line = 2.2, 3.4
    else:
        eye = disc(43, 36.5, 4.5)
        nose = join(corners((65.5, 31.5, 4.5), (77, 28, 5), (89.5, 31.5, 4.5), (88, 43, 5), (78, 49.6, 4), (67, 43.5, 5)), shape("M76.4 46H79.8L79.2 68H76.6Z"))
        teeth = join(tooth((69, 64.5), (76.6, 64.5), (77, 80.6), (70.6, 79.6)), tooth((78.4, 64.5), (85, 64.5), (84, 79.2), (78.8, 80.6)))
        near = [whisker(54.5 + root, 52.5, 184, 37, -14, 3.4, 2), whisker(56 + root, 59.5, 169, 41, -38, 3.4, 2)]
        beyond = [whisker(94, 48.5, -8, 23 * reach, -14, 3.4, 2), whisker(93.7, 56, 7, 23 * reach, 14, 3.4, 2)]
        gap, line = 1.6, 2.4
    nose = common(nose, skull)
    near = near if whiskers else []
    nostrils = [] if small else [oval(71.8, 38.3, 2.5, 1.5, -28), oval(83.6, 38.3, 2, 1.5, 28)]
    if light:
        cheek = common(edge(muzzle, line), box(40, 28, 26, 42))
        body = join(cut(skull, hollow, eye, cheek, nose, *near), *nostrils) if nostrils else cut(skull, hollow, eye, cheek, nose, *near)
    else:
        bridge = common(box(66, 26, 26, 8), skull)
        body = cut(join(cut(skull, hollow, eye, muzzle, *near), nose, bridge), *nostrils)
    body = cut(body, grow(teeth, gap))
    return (join(body, *beyond) if far else body), teeth


def badge(light=True, small=False, whiskers=True):
    """The head in a disc: disc, head, teeth. The neck runs behind the ring."""
    k, x, y, r, ring = (0.87, 3, 7.5, 46.5, 5) if small else (0.80, 0.5, 9, 46, 4.5)
    body, teeth = head(light, small, not small, whiskers, neck=((-60, 150, 0.1),), front=((85, 89, 8), (68, 103, 9), (60, 150, 0.1)), ear=(26, 19), reach=0.7, skull=BADGE)
    return disc(48, 48, r), common(move(body, x, y, k), disc(48, 48, r - ring)), move(teeth, x, y, k)


def on_rail(x, k, light=False):
    """The rail from 0 to `x` rises into the neck. Rail from 74 to 82, the ear ends level with the capitals."""
    y = 82 - 92 * k
    start = -x / k
    body, teeth = head(light, neck=((start, (74 - y) / k, 0.1), (1, (74 - y) / k, 9)), front=((87.5, 92, 6), (start, 92, 0.1)))
    return move(body, x, y, k), move(teeth, x, y, k)
