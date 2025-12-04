from tools import *


def process(line: str, count: int) -> int:
    cur = ""
    pos = 0
    l = len(line)
    for i in range(count):
        n, v = max_with_index(line[pos: l - count + i + 1])
        pos += n + 1
        cur += v
    return int(cur)


def task1():
    ret = 0
    for line in get_lines("input.txt"):
        r = process(line, 12)
        ic(r, line)
        ret += r
    ic(ret)
