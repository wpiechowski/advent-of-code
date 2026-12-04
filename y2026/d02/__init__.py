from tools import *


colors = {c: n for n, c in enumerate("roygbv")}


def task1():
    fn = "input"
    for line in get_lines(fn):
        pos = 0
        dist = 0
        for ch in line:
            if ch not in colors:
                break
            next = colors[ch]
            d = ((next - pos) % 6) or 6
            # ic(d)
            dist += d
            pos = next
        ic(dist)


def task2():
    fn = "input"
    for line in get_lines(fn):
        pos = 0
        dist = 0
        c = Counter(line)
        ic(c)
        pos = 0
        dist = 0
        for ch in "rvbgyo":
            if ch in c:
                cnt = c[ch]
                next = colors[ch]
                d = ((next - pos) % 6) or 6
                dist += d + (cnt - 1) * 6
                pos = next
        ic(dist)
