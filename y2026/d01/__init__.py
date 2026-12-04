from tools import *
from collections import Counter


def task1():
    fn = "input"
    c = Counter()
    for val in get_int_lines(fn):
        c.update(val)
    d = c.most_common(3)
    print(d[0][0] * d[1][0] * d[2][0])


def task2():
    fn = "input"
    c = Counter()
    for val in get_int_lines(fn):
        c.update(val)
    d = c.most_common()[-3:]
    print(d[0][0] * d[1][0] * d[2][0])
