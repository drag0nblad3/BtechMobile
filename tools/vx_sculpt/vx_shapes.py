"""Small helpers that emit voxel recipe shapes (see voxel-model-format.md)."""
from __future__ import annotations

import math


def box(lo, hi, mat):
    return {"box": [_lo(lo, hi), _hi(lo, hi)], "mat": mat}


def shell(lo, hi, mat, core):
    return {"shell": [_lo(lo, hi), _hi(lo, hi)], "mat": mat, "core": core}


def erase(lo, hi):
    return {"erase": [_lo(lo, hi), _hi(lo, hi)]}


def loft(axis, sections, mat):
    return {"loft": {"axis": axis, "sections": [
        {"at": int(at), "polygon": [[round(u, 3), round(v, 3)] for u, v in poly]}
        for at, poly in sections]}, "mat": mat}


def ellipse(half_w, front, rear, beak=0.0, n=16):
    """Outline in (x, z), symmetric about x=0, -z forward. `beak` (0..1)
    narrows the front into a blunt point. Always n vertices."""
    pts = []
    for i in range(n):
        a = 2.0 * math.pi * i / n
        x = half_w * math.sin(a)
        c = math.cos(a)
        z = rear * c if c > 0 else front * c
        if c < 0:
            x *= 1.0 - beak * (-c) ** 2
        pts.append((x, z))
    return pts


def inside(pt, poly):
    x, y = pt
    hit = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def mirror_x(lo_hi):
    (a, b) = lo_hi
    return [[-b[0] - 1, a[1], a[2]], [-a[0] - 1, b[1], b[2]]]


def _lo(a, b):
    return [min(int(a[i]), int(b[i])) for i in range(3)]


def _hi(a, b):
    return [max(int(a[i]), int(b[i])) for i in range(3)]


def surface_band(poly, y, mat, zmax, depth=1.0):
    """Paint the outer rim of a loft layer (cells inside `poly` within `depth`
    of its edge, in front of z=zmax), e.g. a viewport wrapping a beak."""
    out = []
    xs = [p[0] for p in poly]
    zs = [p[1] for p in poly]
    for x in range(math.floor(min(xs)), math.ceil(max(xs))):
        run = []
        for z in range(math.floor(min(zs)), min(math.ceil(max(zs)), zmax + 1)):
            c = (x + 0.5, z + 0.5)
            edge = any(not inside((c[0] + dx, c[1] + dz), poly)
                       for dx, dz in ((depth, 0), (-depth, 0), (0, -depth)))
            if inside(c, poly) and edge:
                run.append(z)
        for z in run:
            out.append(box([x, y, z], [x, y, z], mat))
    return out
