from tools import *
from scipy.optimize import linprog
import numpy as np


re_line = re.compile(r"\[([.#]+)] (.+) {(.*)}")


def parse_line(line: str) -> tuple[int, list[int], list[int]]:
    m = re_line.match(line)
    if not m:
        raise ValueError(f"Invalid line format: {line}")
    target = 0
    for n, b in enumerate(m.group(1)):
        if b == "#":
            target |= 1 << n
    switches = []
    for item in m.group(2).split(" "):
        val = 0
        for v in item[1:-1].split(","):
            val |= 1 << int(v)
        switches.append(val)
    jolts = list(map(int, m.group(3).split(",")))
    return target, switches, jolts


def process_line1(line: str) -> int:
    target, switches, jolts = parse_line(line)
    best_n_bits = len(switches)
    best_sw = 0
    for n in range(2 ** len(switches)):
        n_bits = 0
        val = 0
        for b in range(len(switches)):
            if n & (1 << b):
                val ^= switches[b]
                n_bits += 1
        if val == target and n_bits < best_n_bits:
            best_n_bits = n_bits
            best_sw = n
    # ic(target, switches, jolts)
    # ic(best_n_bits, bin(best_sw)[2:][::-1])
    return best_n_bits


def task1():
    ret = 0
    for line in get_lines("input.txt"):
        r = process_line1(line)
        ret += r
    ic(ret)

"""
x0*0 + x1*1 + x2*0 + ... = j0    -vert  bits from switches def
x0*1 + x1*1 + x2*1 + ... = j1
"""
def process_line2(line: str) -> int:
    _, switches, jolts = parse_line(line)
    ns = len(switches)
    nj = len(jolts)  # = num of bits
    c = [1] * ns
    A_eq = np.zeros((nj, ns), dtype=int)
    for y in range(nj):
        for x in range(ns):
            if switches[x] & (1 << y):
                A_eq[y][x] = 1
    b_eq = jolts
    ret = linprog(c=c, A_eq=A_eq, b_eq=b_eq, integrality=1)
    ic(ret.x)
    return sum(ret.x)


def task2():
    ret = 0
    for line in get_lines("input.txt"):
        r = process_line2(line)
        ret += r
    ic(ret)
