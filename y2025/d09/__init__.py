from itertools import pairwise

from tools import *
# import pylab as plt
# import numpy as np


def iter_areas(pts: list[list[int]]):
    for n1, p1 in enumerate(pts):
        for n2, p2 in enumerate(pts[:n1]):
            area = (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)
            yield area, (n1, n2)


def task1():
    pts = list(get_int_lines("input.txt"))
    a, (n1, n2) = max(iter_areas(pts))
    print(a, pts[n1], pts[n2])


def check_dir(pts: list[tuple[int, int]], x0: int, x1: int, y0: int, y1: int, d: str) -> bool:
    hf = -1000000
    he = -1000000
    if d == "D":
        x0, x1, y0, y1 = -x1, -x0, -y1, -y0
    elif d == "L":
        # * i
        x0, x1, y0, y1 = -y1, -y0, x0, x1
    elif d == "R":
        x0, x1, y0, y1 = y0, y1, -x1, -x0
    for (lx0, ly0), (lx1, ly1) in pairwise(pts + [pts[0]]):
        if d == "D":
            lx0, ly0, lx1, ly1 = -lx0, -ly0, -lx1, -ly1
        elif d == "L":
            lx0, ly0, lx1, ly1 = -ly0, lx0, -ly1, lx1
        elif d == "R":
            lx0, ly0, lx1, ly1 = ly0, -lx0, ly1, -lx1
        if ly0 != ly1:
            continue    # skip vertical
        ly = ly0
        if ly >= y1:
            continue
        if lx0 < lx1:
            # active
            if lx0 >= x1 or lx1 <= x0:
                continue
            hf = max(hf, ly)
        else:
            if lx0 <= x0 or lx1 >= x1:
                continue
            he = max(he, ly)
        if he >= y0:
            # ic("hole in area", lx0, lx1, ly1, d)
            return False
        if hf > y0:
            # ic("full in area", lx0, lx1, ly1, d)
            return False
    if hf <= he:
        # ic("hole was last", lx0, lx1, ly1, d)
        pass
    return hf >= he


def check_rect(pts: list[tuple[int, int]], x0: int, x1: int, y0: int, y1: int) -> bool:
    for d in "UDLR":
        if not check_dir(pts, x0, x1, y0, y1, d):
            return False
    return True


def find_best_area(pts: list[tuple[int, int]]):
    best_area = 0
    for n1, p1 in enumerate(pts):
        for n2, p2 in enumerate(pts[:n1]):
            x0, x1 = min_max((p1[0], p2[0]))
            y0, y1 = min_max((p1[1], p2[1]))
            if x0 == x1 or y0 == y1:
                continue
            area = (abs(x1 - x0) + 1) * (abs(y1 - y0) + 1)
            if area < best_area:
                continue
            # print("check rect", x0, x1, y0, y1, area)
            print(f"check {n1},{n2}")
            if check_rect(pts, x0, x1, y0, y1) and area > best_area:
                best_area = area
    return best_area


def task2():
    pts = list(map(tuple, get_int_lines("input.txt")))
    return find_best_area(pts)


# def draw():
#     pts = list(get_int_lines("input.txt"))
#     pts = np.array(pts)
#     fig, ax = plt.subplots()
#     ax.plot(pts[:, 0], pts[:, 1], '-x')
#     ax.plot(pts[0, 0], pts[0, 1], "o")
#     # ax.plot(pts[1, 0], pts[1, 1], "x")
#     plt.show()
