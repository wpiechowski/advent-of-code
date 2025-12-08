from tools import *
# import numpy as np


def dist_list(pts: list) -> list:
    dists = []
    for n1, pt1 in enumerate(pts):
        for n2, pt2 in enumerate(pts[:n1]):
            d = sum([(a - b) ** 2 for a, b in zip(pt1, pt2)])
            dists.append((d, n1, n2))
    return dists


def task1():
    # n_conns, fn = 10, "i1.txt"
    n_conns, fn = 1000, "input.txt"
    pts = list(get_int_lines(fn))
    # pts = np.array(pts)
    clusters = list(range(len(pts)))
    dists = dist_list(pts)
    dists.sort()
    pos = 0
    for _ in range(n_conns):
        while True:
            _, n1, n2 = dists[pos]
            pos += 1
            if n1 != n2:
                break
        c1 = clusters[n1]
        c2 = clusters[n2]
        for cn in range(len(clusters)):
            if clusters[cn] == c2:
                clusters[cn] = c1
    cl_sum = Counter(clusters)
    mc = cl_sum.most_common(3)
    print(mc)
    ret = 1
    for _, v in mc:
        ret *= v
    return ret


def merge_clusters(clusters: list[int], c1: int, c2: int) -> int:
    cnt = 0
    for cn in range(len(clusters)):
        if clusters[cn] == c2:
            clusters[cn] = c1
        if clusters[cn] == c1:
            cnt += 1
    return cnt


def task2():
    # n_conns, fn = 10, "i1.txt"
    n_conns, fn = 1000, "input.txt"
    pts = list(get_int_lines(fn))
    # pts = np.array(pts)
    clusters = list(range(len(pts)))
    dists = dist_list(pts)
    dists.sort()
    pos = 0
    for _ in range(len(pts)):
        while True:
            _, n1, n2 = dists[pos]
            pos += 1
            c1 = clusters[n1]
            c2 = clusters[n2]
            if c1 != c2:
                break
        cnt = merge_clusters(clusters, c1, c2)
        if cnt == len(clusters):
            p1 = pts[n1]
            p2 = pts[n2]
            return p1[0] * p2[0]
