from tools import *


def calc_min_code(txt: str) -> int:
    for step in range(1, len(txt)):
        for off in range(step):
            sub = txt[off::step]
            codes = set(sub)
            codes -= {"?"}
            if len(codes) > 1:
                break
        else:
            return step
    return len(txt)


def task1():
    fn = "input"
    score = 0
    for line in get_lines(fn):
        score += calc_min_code(line)
    return score


def task2():
    fn = "input"
    text = "".join(get_lines(fn))
    return calc_min_code(text)
