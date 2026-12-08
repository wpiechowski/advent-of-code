from tools import *


def load_buttons(fn):
    rx = re.compile(r"\[([^]]*)]")
    keys = []
    for line in get_lines(fn):
        for key in rx.finditer(line):
            keys.append(key[1])
    return keys


def compile_button(b: str):
    if b[0] == "*":
        par = int(b[1:])

        def f_mul(val):
            return val * par
        f_mul.__name__ = b
        return f_mul
    elif b[0] == "/":
        par = int(b[1:])

        def f_div(val):
            return val // par

        return f_div
    elif b == "oct":
        def f_oct(val):
            return int(oct(val)[2:])
        return f_oct
    elif b == "bksp":
        def f_bksp(val):
            return val // 10
        return f_bksp
    elif "->" in b:
        x, y = b.split("->")
        def f_repl(val):
            str_val = str(val).replace(x, y)
            return int(str_val)
        return f_repl
    else:
        def f_set(val):
            return val * 10 + int(b)
        return f_set


def compile_buttons(buttons: list[str]):
    return list(map(compile_button, buttons))


def combine(val: int, funcs, results: set, depth: int):
    for func in funcs:
        v2 = func(val)
        results.add(v2)
        if depth > 1:
            combine(v2, funcs, results, depth-1)


def task1():
    fn = "input"
    buttons = load_buttons(fn)
    funcs = compile_buttons(buttons)
    print(buttons)
    # print(funcs)
    results = {0}
    combine(0, funcs, results, 3)
    print(results)
    print(sum(results))


def combine2(val: int, funcs, results: set):
    i = 0
    while True:
        cnt = len(results)
        add = set()
        for func in funcs:
            for val in results:
                v2 = func(val)
                if v2 > 9999:
                    continue
                add.add(v2)
        results |= add
        cnt2 = len(results)
        print(i, cnt, cnt2 - cnt)
        if cnt2 == cnt:
            break
        i += 1


def task2():
    fn = "i1.txt"
    buttons = load_buttons(fn)
    funcs = compile_buttons(buttons)
    print(buttons)
    # print(funcs)
    results = {0}
    combine2(0, funcs, results)
    print(results)
    print(sum(results))
