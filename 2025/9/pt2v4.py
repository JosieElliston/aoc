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

def print_points(points: set[tuple[int, int]]) -> None:
    min_x = min(x for x, y in points)
    max_x = max(x for x, y in points)
    min_y = min(y for x, y in points)
    max_y = max(y for x, y in points)
    for y in range(min_y, max_y + 1):
        # line = ''
        line = str(y) + ' '
        for x in range(min_x, max_x + 1):
            if (x, y) in points:
                line += '#'
            else:
                line += '.'
        print(line)

    print('  ' + ''.join(str(x % 10) for x in range(min_x, max_x + 1)))


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        points: list[tuple[int, int]] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]

    horizontal_edges: set[tuple[int, int, int, int]] = set()
    vertical_edges: set[tuple[int, int, int, int]] = set()

    for (x1, y1), (x2, y2) in zip(points, points[1:] + [points[0]], strict=True):
        if x1 == x2:
            vertical_edges.add((x1, min(y1, y2), x2, max(y1, y2)))
        elif y1 == y2:
            horizontal_edges.add((min(x1, x2), y1, max(x1, x2), y2))
        else:
            raise ValueError

    # def contains_loose(x1: int, y1: int, x2: int, y2: int, x: int, y: int) -> bool:
    #     return min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2)

    # def contains_strict(x1: int, y1: int, x2: int, y2: int, x: int, y: int) -> bool:
    #     return min(x1, x2) == x == max(x1, x2) and min(y1, y2) == y == max(y1, y2)

    # two edges, one horizontal, one vertical
    def intersects(
            h_x1: int, h_y1: int, h_x2: int, h_y2: int,
            v_x1: int, v_y1: int, v_x2: int, v_y2: int) -> bool:
        assert h_y1 == h_y2
        assert v_x1 == v_x2
        if (h_x1, h_y1) == (v_x1, v_y1) or (h_x2, h_y2) == (v_x2, v_y2) or (h_x1, h_y1) == (v_x2, v_y2) or (h_x2, h_y2) == (v_x1, v_y1):
            return False
        if not min(h_x1, h_x2) <= v_x1 <= max(h_x1, h_x2):
            return False
        if not min(v_y1, v_y2) <= h_y1 <= max(v_y1, v_y2):
            return False
        return True

    def valid(x1: int, y1: int, x2: int, y2: int) -> bool:
        for h in horizontal_edges:
            if intersects(*h, x1, y1, x1, y2):
                return False
            if intersects(*h, x1, y1, x1, y2):
                return False
        for v in vertical_edges:
            if intersects(x1, y1, x2, y1, *v):
                return False
            if intersects(x1, y2, x2, y2, *v):
                return False
        return True

    pairs = list(itertools.combinations(range(len(points)), 2))
    # check pairs of the form (i, i+2) early
    pairs.sort(key=lambda pair: pair[1] - pair[0])

    best_area = 0
    for pair_i, (i, j) in enumerate(pairs):
        # for pair_i, (i, j) in enumerate([(0, 2)]):
        # for pair_i, (i, j) in enumerate([(4, 6)]):
        print(f'{pair_i/len(pairs):.4f} {i}, {j}', end=': ')
        x1, y1 = points[i]
        x2, y2 = points[j]
        area = abs(x1 - x2 + 1) * abs(y1 - y2 + 1)
        print((x1, y1), (x2, y2), area, end=' ')
        # if area <= best_area:
        #     print('area <= best_area')
        #     continue
        if not valid(x1, y1, x2, y2):
            print('not valid')
            continue
        # assert area > best_area
        if area > best_area:
            print('new best area:', area)
            best_area = area
        else:
            print()
    print(best_area)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
