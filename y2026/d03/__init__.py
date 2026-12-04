from tools import *
import numpy as np


def load(fn: str) -> np.ndarray:
    lines = []
    for line in get_lines(fn):
        lines.append(list(map(lambda ch: ch=="#", line)))
    return np.array(lines, dtype=int)


def task1():
    fn = "input"
    arr = load(fn)
    count = 0
    # print_array(arr)
    for y0 in range(arr.shape[0]-1):
        for x0 in range(arr.shape[1]-1):
            if not arr[y0,x0]:
                continue
            for d in range(1, min(arr.shape[0] - y0, arr.shape[1] - x0)):
                y1 = y0 + d
                x1 = x0 + d
                if arr[y1,x1] and arr[y0,x1] and arr[y1,x0]:
                    count += 1
    return count


def task2():
    fn = "input"
    arr = load(fn)
    count = 0
    # print_array(arr)

    def check(y: int, x: int) -> bool:
        if y < 0 or y >= arr.shape[0] or x < 0 or x >= arr.shape[1]:
            return False
        return arr[y, x]

    for y0 in range(arr.shape[0]-1):
        for x0 in range(arr.shape[1]-1):
            if not arr[y0,x0]:
                continue
            for y1 in range(y0, arr.shape[0]):
                for x1 in range(x0+1, arr.shape[1]):
                    dy = y1 - y0
                    dx = x1 - x0
                    if not check(y0+dy, x0+dx):
                        continue
                    if not check(y0+dx, x0-dy):
                        continue
                    if not check(y0+dy+dx, x0+dx-dy):
                        continue
                    count += 1
    return count
