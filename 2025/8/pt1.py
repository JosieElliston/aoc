from __future__ import annotations
import functools
from math import sqrt
import os
import timeit
# from utils import *
start = timeit.default_timer()

Point = tuple[int, int, int]


def dist2(a: Point, b: Point) -> int:
    return (
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2 +
        (a[2] - b[2]) ** 2
    )


def main() -> None:
    N = 1000
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # N = 10
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        points: list[Point] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]
    pairs = [
        (points[i], points[j])
        for i in range(len(points))
        for j in range(i + 1, len(points))
    ]
    pairs.sort(key=lambda p: dist2(p[0], p[1]))
    components: list[set[Point]] = [{p} for p in points]
    for a, b in pairs[:N]:
        a_comp_i = next(
            i for i, comp in enumerate(components) if a in comp)
        b_comp_i = next(
            i for i, comp in enumerate(components) if b in comp)
        if a_comp_i == b_comp_i:
            continue
        components[a_comp_i] |= components[b_comp_i]
        components.pop(b_comp_i)
    components.sort(key=len, reverse=True)
    print(functools.reduce(
        lambda a, b: a * b,
        (len(c)for c in components[:3])))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
