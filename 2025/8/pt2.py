from __future__ import annotations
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
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        points: list[Point] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]
    pairs = sorted(
        ((points[i], points[j])
         for i in range(len(points))
         for j in range(i + 1, len(points))),
        key=lambda tup: dist2(tup[0], tup[1])
    )
    components: list[set[Point]] = [{p} for p in points]
    for a, b in pairs:
        a_comp_i = next(
            i for i, comp in enumerate(components) if a in comp)
        b_comp_i = next(
            i for i, comp in enumerate(components) if b in comp)
        if a_comp_i == b_comp_i:
            continue
        components[a_comp_i] |= components[b_comp_i]
        components.pop(b_comp_i)
        if len(components) == 1:
            print(a[0]*b[0])
            break
    else:
        raise ValueError


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
