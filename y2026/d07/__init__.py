from tools import *
import pylab as plt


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
        print(f'{r} [color="red"];')
    for r in rules:
        if r.mode == "xy":
            print(f'{r.name} [label="{r.name}{"*" if r.mode == "xy" else ""}"]')
        for n in r.nodes:
            print(f'{n} -> {r.name}{' [color="green"]' if r.mode == 'delta' else ''};')
    print("}")


def task2():
    fn = "input"
    xy: dict[str, tuple[int, int]] = {}
    rules = load2(fn)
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
    dump_gv(rules, xy)
    rest = [r for r in rules if not r.processed]
    fig, ax = plt.subplots()
    x = [val[0] for val in xy.values()]
    y = [val[1] for val in xy.values()]
    ax.plot(x, y, 'ro')
    ax.axis("equal")
    plt.show()
