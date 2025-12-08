from tools import *


def task1():
    beams = set()
    ret = 0
    for line in get_lines("input.txt"):
        if not beams:
            beams.add(line.find("S"))
            continue
        new_beams = set()
        for b in beams:
            if line[b] == "^":
                new_beams |= {b + 1, b - 1}
                ret += 1
            else:
                new_beams.add(b)
        beams = new_beams
    return ret


def calc_paths(splits, paths, y, x, max_y: int) -> int:
    if y >= max_y:
        return 1
    yx = y, x
    if yx in paths:
        return paths[yx]
    if yx in splits:
        r1 = calc_paths(splits, paths, y, x - 1, max_y)
        r2 = calc_paths(splits, paths, y, x + 1, max_y)
        paths[yx] = r1 + r2
        return r1 + r2
    else:
        r = calc_paths(splits, paths, y + 1, x, max_y)
        paths[yx] = r
        return r


def task2():
    splits: dict[tuple[int, int], int] = {}
    paths: dict[tuple[int, int], int] = {}
    start = -1
    max_y = 0
    for y, line in enumerate(get_lines("input.txt")):
        if start == -1:
            start = line.find("S")
            continue
        for x in find_all(line, "^"):
            splits[y, x] = 0
            max_y = y + 1
    calc_paths(splits, paths, 0, start, max_y)
    return paths[0, start]
