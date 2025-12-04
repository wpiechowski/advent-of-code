from tools import *
import numpy as np


def rolls(data: np.ndarray) -> list:
    pos = []
    for y in range(1, data.shape[0] - 1):
        for x in range(1, data.shape[1] - 1):
            if data[y, x] == 1:
                sub = data[y-1:y+2, x-1:x+2]
                if np.sum(sub) < 5:
                    pos.append((y, x))
    return pos


def load(fn: str) -> np.ndarray:
    lines = list(get_lines(fn))
    data = np.zeros((len(lines) + 2, len(lines[0]) + 2), dtype=int)
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == "@":
                data[y + 1, x + 1] = 1
    return data


def task1():
    data = load("i1.txt")
    pos = rolls(data)
    ic(len(pos))


def task2():
    data = load("input.txt")
    ret = 0
    while True:
        pos = rolls(data)
        if len(pos) == 0:
            break
        ic(len(pos))
        ret += len(pos)
        for p in pos:
            data[p] = 0
    ic(ret)
