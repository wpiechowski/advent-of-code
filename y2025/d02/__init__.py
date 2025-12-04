from tools import *


def values(a: str, b: str, div: int):
    while True:
        if int(a) > int(b):
            return
        if len(a) % div != 0:
            a = "1" + len(a) * "0"
            continue
        h = len(a) // div
        x = a[:h]
        if int(a) <= int(x * div) <= int(b):
            yield int(x * div)
        a = str(int(x) + 1) + (div - 1) * h * "0"


def task1():
    ret = 0
    for line in get_lines("input.txt"):
        fields = line.split(",")
        for field in fields:
            a, b = field.split("-")
            ret += sum(values(a, b, 2))
    print(ret)


def task2():
    ret = 0
    for line in get_lines("input.txt"):
        fields = line.split(",")
        for field in fields:
            a, b = field.split("-")
            print(field)
            temp = set()
            for div in range(2, len(b) + 1):
                vals = values(a, b, div)
                # print(list(vals))
                temp |= set(vals)
            ret += sum(temp)
    print(ret)
