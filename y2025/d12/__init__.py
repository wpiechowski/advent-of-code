from tools import *
import numpy as np


class Shape:
    def __init__(self, data: list, shape_id: int) -> None:
        self.data = np.array(data, dtype=int)
        self.shape_id = shape_id
        self.area = np.sum(self.data)
        self.views = []
        self.init_views()

    def add_view(self, view: np.ndarray) -> None:
        for v in self.views:
            if np.array_equal(v, view):
                return
        self.views.append(view)

    def init_views(self):
        for r in range(4):
            v = np.rot90(self.data, r)
            self.add_view(v)
        for r in range(4):
            self.add_view(np.rot90(np.fliplr(self.data), r))

    def iter_places(self, area: np.ndarray):
        for nv, view in enumerate(self.views):
            for y in range(area.shape[0] - view.shape[0] + 1):
                for x in range(area.shape[1] - view.shape[1] + 1):
                    sub = area[y:y + view.shape[0], x:x + view.shape[1]]
                    if np.sum(sub * view) > 0:
                        continue
                    area[y:y + view.shape[0], x:x + view.shape[1]] += view
                    yield area, (self.shape_id, nv, y, x)
                    area[y:y + view.shape[0], x:x + view.shape[1]] -= view


def load(fn: str):
    shape_id = -1
    shape_lines = []
    boards: list[tuple[tuple[int, int], list[int]]] = []
    shapes: list = []
    re_id = re.compile(r'(\d+):')
    re_line = re.compile(r'[.#]+')
    re_board = re.compile(r'(\d+)x(\d+): (.*)')
    for line in get_lines(fn):
        if re_line.match(line):
            l = [int(x == "#") for x in line]
            shape_lines.append(l)
        else:
            if shape_id != -1:
                shapes.append(Shape(shape_lines, shape_id))
                shape_id = -1
                shape_lines = []
        if m := re_id.match(line):
            shape_id =int(m[1])
        elif m := re_board.match(line):
            x = int(m[1])
            y = int(m[2])
            items = [int(x) for x in m[3].split(" ")]
            boards.append(((x, y), items))
    return shapes, boards


cache: dict = {}


def step_board(shapes: list[Shape], area: np.ndarray, counts: list[int], chain: list, spare_area: int) -> bool:
    global cache
    key = hash(area.data.tobytes()), tuple(counts)
    if key in cache:
        return cache[key]
    if sum(counts) == 0:
        cache[key] = True
        return True
    if spare_area < 0:
        # print("area exceeded")
        cache[key] = False
        return False
    if len(chain) <= 8:
        print(len(cache), chain)
    for n, (shape, count) in enumerate(zip(shapes, counts)):
        if not count:
            continue
        for temp_area, hint in shape.iter_places(area):
            temp_counts = counts.copy()
            temp_counts[n] -= 1
            ret = step_board(shapes, temp_area, temp_counts, chain + [hint], spare_area - shape.area)
            if ret:
                cache[key] = True
                return True
        break
    cache[key] = False
    return False


def check_board(board: list, shapes: list) -> bool:
    bx, by = board[0]
    counts = board[1]
    a = sum([s.area * cnt for (s, cnt) in zip(shapes, counts)])
    if a > bx * by:
        return False
    area = np.zeros((by, bx), dtype=int)
    global cache
    cache = {}
    spare = (bx + 1) * (by + 1)
    for shape, cnt in zip(shapes, counts):
        spare -= cnt * shape.area
    if spare >= 0:
        return True
    return step_board(shapes, area, counts, [], spare)


def task1():
    good = 0
    shapes, boards = load("input.txt")
    for b in boards:
        r = check_board(b, shapes)
        print(b, r)
        good += r
    return good
