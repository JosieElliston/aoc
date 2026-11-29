from __future__ import annotations
import bisect
import itertools
import os
import timeit
# from utils import *
start = timeit.default_timer()

# 81975887 low
# 1211567220 low


# def print_lines(lines) -> None:
#     print('\n'.join(''.join(str(c) for c in line) for line in lines))

def print_border(border: set[tuple[int, int]]) -> None:
    WIDTH = 100
    MAX = max(max(x, y) for x, y in border)
    ret: list[list[str]] = [['.'] * WIDTH for _ in range(WIDTH)]
    for x, y in border:
        ret[WIDTH * y // (MAX + 1)][WIDTH * x // (MAX + 1)] = '#'
    print('\n'.join(''.join(line) for line in ret))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        points: list[tuple[int, int]] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]

    border: set[tuple[int, int]] = set()
    for (x1, y1), (x2, y2) in zip(points, points[1:] + [points[0]], strict=True):
        if x1 == x2:
            for y in range(min(y1, y2), max(y1, y2) + 1):
                border.add((x1, y))
                # print((x1 , y))
                # grid[y][x1] = True
        elif y1 == y2:
            for x in range(min(x1, x2), max(x1, x2) + 1):
                # grid[y1][x] = True
                border.add((x, y1))
        else:
            raise ValueError

    print_border(border)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
