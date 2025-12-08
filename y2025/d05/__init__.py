from tools import *


def check_ranges(ranges: list[tuple[int, int]], val: int) -> bool:
    for a, b in ranges:
        if a <= val <= b:
            return True
    return False


def task1():
    state = 0
    ret = 0
    ranges = []
    for line in get_lines("input.txt"):
        if not line:
            state = 1
        elif state == 0:
            a, b = map(int, line.split("-"))
            ranges.append((a, b))
        else:
            r = check_ranges(ranges, int(line))
            if r:
                ret += 1
    ic(ret)


def add_range(ranges: list[tuple[int, int]], na: int, nb: int) -> int:
    for a, b in ranges:
        if b < na or a > nb:
            continue
        if na >= a and nb <= b:
            return 0
        ret = 0
        if na < a:
            ret += add_range(ranges, na, a - 1)
        if nb > b:
            ret += add_range(ranges, b + 1, nb)
        return ret
    ranges.append((na, nb))
    return nb - na + 1


def task2():
    ranges = []
    ret = 0
    for line in get_lines("input.txt"):
        if not line:
           return ret
        a, b = map(int, line.split("-"))
        ret += add_range(ranges, a, b)

