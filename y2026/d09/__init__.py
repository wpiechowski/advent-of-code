from tools import *
import numpy as np
import pylab as plt


"""
   D04
D37   D15
   D26
"""

dir_yx_bit = [(-1, 0, 0x01), (0, 1, 0x02), (1, 0, 0x04), (0, -1, 0x08)]
bit_count = [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4]
opposite_bit = {0x01: 0x04, 0x02: 0x08, 0x04: 0x01, 0x08: 0x02}
code_tab = {
    ".": 0,
    "#": 0xf0,
    "|": 0xf5,
    "-": 0xfa,
    "F": 0xf6,
    "7": 0xfc,
    "L": 0xf3,
    "J": 0xf9,
}
score_table = {
    0: 0,
    5: 2,
    10: 3,
    6: 5,
    12: 7,
    3: 11,
    9: 13,
}

def load(fn: str) -> np.ndarray:
    lines = list(get_lines(fn))
    arr = np.zeros((len(lines), len(lines[0])), dtype=int)
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            arr[y, x] = code_tab[c]
    return arr


def plot(arr: np.ndarray, ax) -> None:
    lim_x = [-0.5, arr.shape[1] - 0.5, arr.shape[1] - 0.5, -0.5, -0.5]
    lim_y = [-arr.shape[0] + 0.5, -arr.shape[0] + 0.5, 0.5, 0.5, -arr.shape[0] + 0.5]
    ax.plot(lim_x, lim_y)
    for y, line in enumerate(arr):
        for x, c in enumerate(line):
            # ax.text(x, -y, f"{c:02x}", ha="center", va="center", fontsize=8)
            for dy, dx, bit in dir_yx_bit:
                if c & bit:
                    ax.plot([x + dx * 0.5, x], [-y - dy * 0.5, -y], color="k", lw=2)
                elif c & (bit << 4):
                    ax.plot([x + dx * 0.5, x], [-y - dy * 0.5, -y], color="r", lw=2)
    ax.axis("equal")
    # ax.grid(True)


def step(arr: np.ndarray, y: int, x: int) -> bool:
    c = arr[y, x]
    if c & 0xf0 == 0xf0:
        return False
    for dy, dx, bit in dir_yx_bit:
        obit = opposite_bit[bit]
        py = y + dy
        px = x + dx
        if 0 <= py < arr.shape[0] and 0 <= px < arr.shape[1]:
            if arr[py, px] & (obit << 4):
                if arr[y, x] & (bit << 4) == 0:
                    arr[y, x] |= (bit << 4) | (bit * bool(arr[py, px] & obit))
        else:
            arr[y, x] |= bit << 4
    val = arr[y, x]
    possible = set()
    for variant in "|-FJ7L":
        code = code_tab[variant]
        diff = (val ^ code) & (val >> 4)
        if diff:
            continue
        possible.add(variant)
    assert len(possible) > 0, f"no possible variants for {val:02x} at {y},{x}"
    if len(possible) == 1:
        variant = possible.pop()
        arr[y, x] = code_tab[variant]
    return c != arr[y, x]


def full_step(arr: np.ndarray) -> bool:
    changed = False
    for y in range(arr.shape[0]):
        for x in range(arr.shape[1]):
            changed |= step(arr, y, x)
    return changed


def calc_score(arr: np.ndarray) -> int:
    score = 0
    for y in range(arr.shape[0]):
        for x in range(arr.shape[1]):
            c = arr[y, x]
            if c & 0xf0 != 0xf0:
                continue
            score += score_table[c & 0x0f] * (1 + y + 1000 * x)
    return score


def task1():
    arr = load("input")
    while True:
        if not full_step(arr):
            break
    print(calc_score(arr))
    fig, ax = plt.subplots()
    plot(arr, ax)
    plt.show()
