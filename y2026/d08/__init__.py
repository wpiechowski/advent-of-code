from tools import *
import math


@dataclass
class Config:
    seed: str
    start: int
    length: int

    def __hash__(self) -> int:
        return hash((self.seed, self.start, self.length))

    def iter_num(self, index: int) -> float:
        index = index - len(self.seed)
        if index <= 0:
            return 0
        return 0.5 * (math.sqrt(1 + 8 * index) - 1)

    def iter_range(self, num: int) -> tuple[int, int]:
        if num == 0:
            return 1, len(self.seed) + 1
        fun = num * (num - 1) // 2
        return fun + len(self.seed) + 1, fun + len(self.seed) + num + 1

    @cache
    def need(self, start: int, end: int) -> str:
        if end <= len(self.seed) + 1:
            return self.seed[start-1:end-1]
        iter_start = int(math.ceil(self.iter_num(start)))
        iter_end = int(math.ceil(self.iter_num(end-1)))
        print(f"need: {start}..{end} => {iter_start}..{iter_end}")
        ret = ""
        for i in range(iter_start, iter_end + 1):
            s1, e1 = self.iter_range(i)
            s = max(s1, start)
            e = min(e1, end)
            assert e > s
            # print(f"  {i}: {s}..{e}")
            if i == 0:
                ret += self.seed[s-1:e-1]
            else:
                sub = self.need(i, i + i)
                sub = sub[::-1]
                sub = sub[s - s1:e - s1]
                ret += sub
        return ret


def load(fn: str) -> Config:
    seed = ""
    start = 0
    length = 0
    for line in get_lines(fn):
        if line.startswith("Seed:"):
            seed = line.split(":")[1].strip()
        elif line.startswith("Password start:"):
            start = int(line.split(":")[1].strip())
        elif line.startswith("Password length:"):
            length = int(line.split(":")[1].strip())
    return Config(seed, start, length)


def step(current: str, n: int) -> str:
    sub = current[n-1:n*2-1]
    return current + sub[::-1]


def task1():
    fn = "i1.txt"
    data = load(fn)
    print(data)
    cur = data.seed
    n = 1
    while len(cur) < data.length + data.start:
        cur = step(cur, n)
        # print(cur)
        n += 1
    print(cur[data.start-1:data.start-1 + data.length])


def task2():
    fn = "input"
    data = load(fn)
    # data.start += 100_000_000_000_000
    data.start += 100_000_000_000_000
    print(data)
    print(data.need(data.start, data.start + data.length))
