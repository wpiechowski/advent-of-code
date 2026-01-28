from collections import defaultdict

from tools import *


def load(fn: str) -> dict[str, list[str]]:
    ret = {}
    for line in get_lines(fn):
        key, tail = line.split(": ")
        ret[key] = tail.split(" ")
    return ret


def count_paths(g: dict[str, list[str]], src: str, dest: str) -> int:
    counts: dict[str, int] = {"out": 0, dest: 1}
    while src not in counts:
        any_done = False
        for node, conns in g.items():
            if node in counts:
                continue
            s = 0
            for c in conns:
                if c in counts:
                    s += counts[c]
                else:
                    break
            else:
                counts[node] = s
                any_done = True
        if not any_done:
            raise ValueError(f"path not found {src}->{dest}")
    return counts[src]


def task1():
    g = load("input.txt")
    return count_paths(g, "you", "out")


def task2():
    g = load("input.txt")
    ret = count_paths(g, "svr", "fft")
    ret *= count_paths(g, "fft", "dac")
    ret *= count_paths(g, "dac", "out")
    return ret
