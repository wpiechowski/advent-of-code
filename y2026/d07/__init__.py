from contextlib import redirect_stdout

from tools import *
import pylab as plt
import numpy as np


@dataclass
class Node:
    name: str
    mode: str   # "xy", "delta", "mid"
    pos: tuple[int, int] = (0, 0)
    delta: tuple[int, int] = (0, 0)
    nodes: tuple[str, ...]= tuple()
    pos_valid: bool = False
    line_num: int = 0
    processed: bool = False


def load(fn: str) -> dict:
    rx = re.compile(r"([A-Z]+) is ((at (\d+),(\d+))|(between ([A-Z]+) and ([A-Z]+))|(([0-9\-+]+),([0-9\-+]+) from ([A-Z]+)))")
    ret = {}
    for line_num, line in enumerate(get_lines(fn), start=1):
        m = rx.match(line)
        if not m:
            print("mismatch", line)
            continue
        name = m[1]
        # print(m.groups())
        if m[3]:
            n = Node(name=name, mode="xy", pos=(int(m[4]), int(m[5])), pos_valid=True, line_num=line_num)
        elif m[9]:
            n = Node(name=name, mode="delta", delta=(int(m[10]), int(m[11])), nodes=(m[12],), line_num=line_num)
        else:
            n = Node(name=name, mode="mid", nodes=(m[7], m[8]), line_num=line_num)
        ret[name] = n
    return ret


def find(data: dict[str, Node], what: str) -> Node:
    print(what)
    node = data.get(what)
    if node.pos_valid:
        return node
    if node.mode == "delta":
        n2 = find(data, node.nodes[0])
        node.pos = n2.pos[0] + node.delta[0], n2.pos[1] + node.delta[1]
    elif node.mode == "mid":
        n1 = find(data, node.nodes[0])
        n2 = find(data, node.nodes[1])
        node.pos = (n1.pos[0] + n2.pos[0]) // 2, (n1.pos[1] + n2.pos[1]) // 2
    node.pos_valid = True
    return node


def task1():
    fn = "input"
    data = load(fn)
    pos = find(data, "SHOVEL")
    print(pos.pos)


def load2(fn: str) -> list[Node]:
    rx = re.compile(r"([A-Z]+) is ((at (\d+),(\d+))|(between ([A-Z]+) and ([A-Z]+))|(([0-9\-+]+),([0-9\-+]+) from ([A-Z]+)))")
    ret = []
    for line_num, line in enumerate(get_lines(fn), start=1):
        m = rx.match(line)
        if not m:
            print("mismatch", line)
            continue
        name = m[1]
        # print(m.groups())
        if m[3]:
            n = Node(name=name, mode="xy", pos=(int(m[4]), int(m[5])), pos_valid=True, line_num=line_num)
        elif m[9]:
            n = Node(name=name, mode="delta", delta=(int(m[10]), int(m[11])), nodes=(m[12],), line_num=line_num)
        else:
            n = Node(name=name, mode="mid", nodes=(m[7], m[8]), line_num=line_num)
        ret.append(n)
    return ret


def dump_gv(rules: list[Node], xy: dict):
    print("digraph G {")
    f = 2e-2
    o = -300
    for r in xy.keys():
        # print(f'{r} [color="red" pos="{xy[r][0] * f + o},{xy[r][1] * f + o}!"];')
        print(f'{r} [color="{'red' if r == 'X' else 'blue'}"];')
    for r in rules:
        if r.mode == "xy":
            print(f'{r.name} [label="{r.name}{"*" if r.mode == "xy" else ""}"]')
        for n in r.nodes:
            color = "blue" if r.line_num == 0 else "green" if r.mode == "delta" else "black"
            print(f'{n} -> {r.name} [color="{color}"];')
    print("}")


def find_parallel(rules: list[Node]) -> list[Node]:
    ret = []
    pairs: dict[frozenset[str], list[Node]] = {}
    for r in rules:
        if r.mode != "mid":
            continue
        names = (r.name, r.nodes[0], r.nodes[1])
        for n1, n2 in combinations(names, 2):
            key = frozenset((n1, n2))
            if key not in pairs:
                pairs[key] = []
            pairs[key].append(r)
    for key, lst in pairs.items():
        if len(lst) > 1:
            # print(key, lst)
            if lst[0].name in lst[1].nodes or lst[1].name in lst[0].nodes:
                print(lst)
                continue
            names = set(lst[0].nodes) | set(lst[1].nodes) | {lst[0].name, lst[1].name}
            names -= key
            # print(names)
            names = list(names)
            new_node = Node(name=names[0], mode="delta", delta=(0,0), nodes=(names[1],))
            # print(f"parallel found: {lst} -> {new_node}")
            ret.append(new_node)
    return ret


def find_loops(rules: list[Node]) -> list[Node]:
    ret = []
    for r1 in rules:
        if r1.mode != "mid":
            continue
        for r2 in rules:
            if r2.mode != "mid" or r1.name > r2.name:
                continue
            if r1 == r2:
                continue
            if set(r1.nodes) == set(r2.nodes):
                continue
            # print(r1, r2)
            f1 = None
            f2 = None
            for r3 in rules:
                if r3.mode != "delta":
                    continue
                if r3.name in r1.nodes and r3.nodes[0] in r2.nodes:
                    f1 = r3
                elif r3.name in r2.nodes and r3.nodes[0] in r1.nodes:
                    f2 = r3
            if f1 and f2:
                # print(f"loop found: {r1.name} {r2.name} {f1} {f2}")
                n = Node(name=r1.name, mode="delta", delta=f1.delta, nodes=(r2.name,))
                ret.append(n)
    return ret


def optimize(rules: list[Node]):
    while True:
        add = []
        add.extend(find_parallel(rules))
        add.extend(find_loops(rules))
        if not add:
            break
        rules.extend(add)
        break


def task2():
    fn = "input"
    xy: dict[str, tuple[int, int]] = {}
    rules = load2(fn)
    optimize(rules)
    while True:
        still = False
        for rule in rules:
            if rule.processed:
                continue
            # print(rule.name)
            if rule.mode == "xy":
                xy[rule.name] = rule.pos
                rule.processed = True
            elif rule.mode == "delta":
                if rule.nodes[0] in xy:
                    px, py = xy[rule.nodes[0]]
                    xy[rule.name] = px + rule.delta[0], py + rule.delta[1]
                    # rule.pos = xy[rule.name]
                    rule.processed = True
                elif rule.name in xy:
                    px, py = xy[rule.name]
                    xy[rule.nodes[0]] = px - rule.delta[0], py - rule.delta[1]
                    # rules[rule.nodes[0]].pos = xy[rule.nodes[0]]
                    rule.processed = True
            elif rule.mode == "mid":
                if rule.nodes[0] in xy and rule.nodes[1] in xy:
                    p1x, p1y = xy[rule.nodes[0]]
                    p2x, p2y = xy[rule.nodes[1]]
                    xy[rule.name] = (p1x + p2x) // 2, (p1y + p2y) // 2
                    # rule.pos = xy[rule.name]
                    rule.processed = True
                elif rule.nodes[0] in xy and rule.name in xy:
                    pcx, pcy = xy[rule.name]
                    p1x, p1y = xy[rule.nodes[0]]
                    xy[rule.nodes[1]] = (2 * pcx - p1x, 2 * pcy - p1y)
                    # rules[rule.nodes[1]].pos = xy[rule.nodes[1]]
                    rule.processed = True
                elif rule.nodes[1] in xy and rule.name in xy:
                    pcx, pcy = xy[rule.name]
                    p1x, p1y = xy[rule.nodes[1]]
                    xy[rule.nodes[0]] = (2 * pcx - p1x, 2 * pcy - p1y)
                    # rules[rule.nodes[0]].pos = xy[rule.nodes[0]]
                    rule.processed = True
            if rule.processed:
                # print(rule)
                still = True
        if not still:
            break
    with redirect_stdout(open("out.dot", "w")):
        dump_gv(rules, xy)
    rest = [r for r in rules if not r.processed]
    print(f"{len(rest)} rules not processed, {xy['X']}")
    x = [val[0] for val in xy.values()]
    y = [val[1] for val in xy.values()]
    fig, ax = plt.subplots()
    ax.plot(x, y, 'ro')
    ax.axis("equal")
    plt.show()


def solve_matrix(rules: list[Node]) -> np.ndarray:
    ids: dict[str, int] = {}
    def get_id(name: str) -> int:
        if name not in ids:
            ids[name] = len(ids) * 2
        return ids[name]
    for r in rules:
        get_id(r.name)
        for n in r.nodes:
            get_id(n)
    a = np.zeros((len(ids) * 2, len(ids) * 2))
    b = np.zeros((len(ids) * 2,))
    for r in rules:
        i = get_id(r.name)
        if r.mode == "xy":
            a[i, i] = 1
            b[i] = r.pos[0]
            a[i + 1, i + 1] = 1
            b[i + 1] = r.pos[1]
        elif r.mode == "delta":
            j = get_id(r.nodes[0])
            a[i, i] = 1
            a[i, j] = -1
            b[i] = r.delta[0]
            a[i + 1, i + 1] = 1
            a[i + 1, j + 1] = -1
            b[i + 1] = r.delta[1]
        elif r.mode == "mid":
            j = get_id(r.nodes[0])
            k = get_id(r.nodes[1])
            a[i, i] = 1
            a[i, j] = -0.5
            a[i, k] = -0.5
            b[i] = 0
            a[i + 1, i + 1] = 1
            a[i + 1, j + 1] = -0.5
            a[i + 1, k + 1] = -0.5
            b[i + 1] = 0
    ret = np.linalg.lstsq(a, b, rcond=None)
    return ret[0]


def task2_():
    fn = "input"
    rules = load2(fn)
    vals = solve_matrix(rules)
    x = vals[0::2]
    y = vals[1::2]
    fig, ax = plt.subplots()
    ax.plot(x, y, 'ro')
    ax.axis("equal")
    plt.show()
