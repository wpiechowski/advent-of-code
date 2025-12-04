from tools import *


def task1():
    pos = 50
    ret = 0
    for line in get_lines("input.txt"):
        val = int(line[1:])
        if line[0] == "L":
            val = -val
        pos += val
        pos %= 100
        if pos == 0:
            ret += 1
    print(ret)


def task2():
    pos = 50
    ret = 0
    for line in get_lines("input.txt"):
        val = int(line[1:])
        if line[0] == "L":
            val = -val
        pos2 = pos + val
        if val > 0:
            c = pos2//100 - pos//100
        else:
            c = (-pos2)//100 - (-pos)//100
        ret += c
        pos += val
        pos %= 100
    print(ret)
