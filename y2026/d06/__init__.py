from tools import *
import numpy as np


def load(fn: str) -> dict:
    ret = {}
    for line in get_lines(fn):
        key, tail = line.split("-")
        key = int(key)
        them = set(map(int, tail.split(",")))
        if key not in ret:
            ret[key] = set()
        ret[key].update(them)
        for k in them:
            if k not in ret:
                ret[k] = set()
            ret[k].add(key)
    return ret


def find_corner(gr: dict[int, set[int]]) -> int:
    for k, v in gr.items():
        if len(v) == 2:
            return k
    return -1


def assign_pos(gr: dict[int, set[int]]) -> np.ndarray:
    p = find_corner(gr)
    print(p)
    l = int(np.sqrt(len(gr)))
    ret = np.zeros((l, l), dtype=int)
    xy = {p: (0, 0)}
    ret[0, 0] = p
    n = list(gr[p])
    xy[n[0]] = (1, 0)
    xy[n[1]] = (0, 1)
    ret[1, 0] = n[0]
    ret[0, 1] = n[1]
    q = deque(n)
    while q:
        p = q.popleft()
        nears = list(gr[p])
        pos = [xy[i] for i in nears if i in xy]
        if len(pos) == 1:
            x, y = pos[0]
            if x == 0:
                y += 1
            else:
                x += 1
        else:
            x = max(pos[0][0], pos[1][0])
            y = max(pos[0][1], pos[1][1])
        if p not in xy:
            xy[p] = x, y
            ret[x, y] = p
        for node in gr[p]:
            if node not in xy and node not in q:
                q.append(node)
    return ret, xy


def find_center(gr: dict[int, set[int]]) -> int:
    p = find_corner(gr)
    f1 = -1
    f2 = -1
    l = int(np.sqrt(len(gr)))
    for _ in range((l - 1) // 2):
        s = gr[p].copy()
        if f1 != -1:
            s.remove(f1)
            s.remove(f2)
        f1, f2 = list(s)
        n = gr[f1] & gr[f2]
        n.remove(p)
        assert len(n) == 1
        p = list(n)[0]
    return p


def task1():
    fn = "input"
    # fn = "input"
    gr = load(fn)
    # print(gr)
    # print(len(gr))
    p = find_center(gr)
    print(p)


def task2():
    fn = "input"
    gr = load(fn)
    arr, xy = assign_pos(gr)
    print(arr)
    xy = {n: (x+47-27, y-4+30) for n, (x, y) in xy.items()}
    ic(xy[1], xy[2], xy[3], xy[2026])
