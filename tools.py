import inspect
import re
from icecream import ic
import time
from itertools import cycle, product, combinations, permutations
from collections import Counter, deque
from dataclasses import dataclass
from functools import cache
import operator


# dy, dx, code_letter, code_mark
directions = (
    (0, 1, "R", ">"),
    (1, 0, "D", "v"),
    (0, -1, "L", "<"),
    (-1, 0, "U", "^"),
)


def get_path():
    re_path = re.compile(r"y(\d{4})[\\/]d(\d{2})[\\/]")
    stack = inspect.stack()
    for entry in stack:
        f = entry.filename
        for m in re_path.finditer(f):
            return m[0]
    return ""


def get_lines(fn: str, strip=True):
    for line in open(get_path() + fn):
        if strip:
            yield line.strip()
        else:
            yield line


def get_re_lines(fn: str, rx: str):
    re_line = re.compile(rx)
    for line in get_lines(fn):
        m = re_line.match(line)
        if m:
            yield m.groups()


def row_of_ints(line: str) -> list[int]:
    return list(map(lambda x: int(x[0]), re.finditer(r"[+\-]?\d+", line)))


def get_int_lines(fn: str):
    for line in get_lines(fn):
        yield row_of_ints(line)


def min_max(a) -> tuple:
    return min(a), max(a)


def max_with_index(my_list) -> tuple:
    index, value = max(enumerate(my_list), key=operator.itemgetter(1))
    return index, value

def find_all(a_str, sub):
    start = 0
    while True:
        start = a_str.find(sub, start)
        if start == -1: return
        yield start
        start += len(sub) # use start += 1 to find overlapping matches


def print_array(arr, chars=".#"):
    for row in arr:
        vals = map(lambda x: chars[x], row)
        print("".join(vals))


def io_wrapper(func):
    def wrapper(*args, **kwargs):
        text = f"[{args}{kwargs}]"
        ret = func(*args, **kwargs)
        text += f" -> {ret}"
        ic(text)
        return ret
    return wrapper
