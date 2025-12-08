from itertools import pairwise

from tools import *


def combine(nums: list[int], op: str) -> int:
    if op == "+":
        v = 0
    else:
        v = 1
    for n in nums:
        if op == "+":
            v += n
        else:
            v *= n
    return v


def task1():
    vals = []
    opers = []
    ret = 0
    for line in get_lines("input.txt"):
        items = re.findall(r"(\d+|\+|\*)", line)
        if items[0][0] not in "*+":
            vals.append(items)
        else:
            opers = items
    for n, op in enumerate(opers):
        nums = [int(line[n]) for line in vals]
        ret += combine(nums, op)
    return ret


def task2():
    lines = list(get_lines("input.txt", strip=False))
    oper_line = lines[-1]
    lines = lines[:-1]
    opers = []
    ret = 0
    for n, ch in enumerate(oper_line):
        if ch in "*+":
            opers.append((n, ch))
    opers.append((len(lines[0]) + 0, "."))
    for o1, o2 in pairwise(opers):
        pos1 = o1[0]
        pos2 = o2[0] - 1
        nums = []
        for n in range(pos1, pos2):
            txt = ""
            for y in range(len(lines)):
                txt += lines[y][n]
            nums.append(int(txt.strip()))
        print(nums, o1[1])
        ret += combine(nums, o1[1])
    return ret
