from tools import *
import numpy as np


def task1():
    size_x, size_y = 25, 6
    text = list(get_lines("i.txt"))[0]
    p = size_x * size_y
    best = Counter()
    best["0"] = p
    for n in range(0, len(text), p):
        sub = text[n: n+p]
        c = Counter(sub)
        if c["0"] < best["0"]:
            best = c
    print(best["1"] * best["2"])


def task2():
    size_x, size_y = 25, 6
    text = list(get_lines("i.txt"))[0]
    p = size_x * size_y
    img = 2 * np.ones((size_y, size_x), dtype=int)
    for n in range(0, len(text), p):
        sub = text[n: n+p]
        for y in range(size_y):
            for x in range(size_x):
                ch = sub[y * size_x + x]
                if img[y, x] != 2:
                    continue
                if ch == "2":
                    continue
                img[y, x] = ch == "1"
    for line in img:
        print("".join(map(lambda x: "#" if x else " ", line)))
