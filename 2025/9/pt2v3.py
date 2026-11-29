from __future__ import annotations
import bisect
import itertools
import os
import timeit
# from utils import *
start = timeit.default_timer()

# 81975887 low


# def print_lines(lines) -> None:
#     print('\n'.join(''.join(str(c) for c in line) for line in lines))

def print_grid(grid: set[tuple[int, int]]) -> None:
    min_x = min(x for x, y in grid)
    max_x = max(x for x, y in grid)
    min_y = min(y for x, y in grid)
    max_y = max(y for x, y in grid)
    for y in range(min_y, max_y + 1):
        # line = ''
        line = str(y) + ' '
        for x in range(min_x, max_x + 1):
            if (x, y) in grid:
                line += '#'
            else:
                line += '.'
        print(line)

    print('  ' + ''.join(str(x % 10) for x in range(min_x, max_x + 1)))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        points: list[tuple[int, int]] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]

    # perimeter
    grid: set[tuple[int, int]] = set()
    for (x1, y1), (x2, y2) in zip(points, points[1:] + [points[0]], strict=True):
        if x1 == x2:
            for y in range(min(y1, y2), max(y1, y2) + 1):
                grid.add((x1, y))
                # print((x1 , y))
                # grid[y][x1] = True
        elif y1 == y2:
            for x in range(min(x1, x2), max(x1, x2) + 1):
                # grid[y1][x] = True
                grid.add((x, y1))
        else:
            raise ValueError

    # print_grid(grid)

    # assert interior not in grid

    # # flood fill
    # stack: list[tuple[int, int]] = [interior]
    # while stack:
    #     print(len(stack))
    #     x, y = stack.pop()
    #     if (x, y) in grid:
    #         continue
    #     grid.add((x, y))
    #     if (x + 1, y) not in grid:
    #         stack.append((x + 1, y))
    #     if (x - 1, y) not in grid:
    #         stack.append((x - 1, y))
    #     if (x, y + 1) not in grid:
    #         stack.append((x, y + 1))
    #     if (x, y - 1) not in grid:
    #         stack.append((x, y - 1))

    # maximum valid area

    def contains_loose(x1: int, y1: int, x2: int, y2: int, x: int, y: int) -> bool:
        return min(x1, x2) <= x <= max(x1, x2) and min(y1, y2) <= y <= max(y1, y2)

    def contains_strict(x1: int, y1: int, x2: int, y2: int, x: int, y: int) -> bool:
        return min(x1, x2) == x == max(x1, x2) and min(y1, y2) == y == max(y1, y2)

    # def strict_contains_any_rect(i: int, j: int) -> bool:
    #     for k in range(len(points)):
    #         if k == i or k == j:
    #             continue
    #         if contains_strict(*points[i], *points[j], *points[k]):
    #             return True
    #     return False

    # def any_rect_contains(i: int, j: int, x: int, y: int) -> bool:
    #     for k1 in range(len(points)):
    #         if k1 == i or k1 == j:
    #             continue
    #         for k2 in range(k1 + 1, len(points)):
    #             if k2 == i or k2 == j:
    #                 continue
    #             if contains(*points[k1], *points[k2], x, y):
    #                 return True
    #     return False

    ys = [y1 for x1, y1 in points]
    ys.sort()
    y_midpoints = [(y1+y2)//2 for y1, y2 in itertools.pairwise(ys)]

    xs = [x1 for x1, y1 in points]
    xs.sort()
    x_midpoints = [(x1+x2)//2 for x1, x2 in itertools.pairwise(xs)]

    # def contained_in_polygon(x: int, y: int) -> bool:
    #     if (x, y) in grid:
    #         return True
    #     on_boundary = (x, y) in grid
    #     assert not on_boundary
    #     switches = 0
    #     # switches = int((x, y+1) in grid != (x, y) in grid)
    #     ys_ = ys[bisect.bisect_left(ys, y):]
    #     while ys_ and ys_[0] == y:
    #         ys_.pop(0)
    #     # if not ys:
    #     #     return on_boundary
    #     # ys.append(ys[-1] + 4)
    #     # assert ys[0] == y
    #     # for y1 in range(y+1, ys[0]-1):
    #     #     if (x, y1) in grid != on_boundary:
    #     #         switches += 1
    #     #         on_boundary = not on_boundary
    #     for y1 in ys_:
    #         # switches += (x, y1-1) in grid != (x, y1) in grid
    #         # switches += (x, y1+1) in grid != (x, y1) in grid
    #         # switches += (x, y1-1) not in grid and (x, y1) in grid
    #         # switches += (x, y1+1) not in grid and (x, y1) in grid
    #         # if (x, y1-1) in grid != on_boundary:
    #         #     switches += on_boundary
    #         #     on_boundary = not on_boundary
    #         if (x, y1) in grid != on_boundary:
    #             switches += on_boundary
    #             on_boundary = not on_boundary
    #         if (x, y1+1) in grid != on_boundary:
    #             switches += on_boundary
    #             on_boundary = not on_boundary

    def contained_in_polygon(x: int, y: int) -> bool:
        if (x, y) in grid:
            return True
        on_boundary = (x, y) in grid
        assert not on_boundary
        switches = 0
        # switches = int((x, y+1) in grid != (x, y) in grid)
        ys_ = ys[bisect.bisect_left(ys, y):]
        while ys_ and ys_[0] == y:
            ys_.pop(0)
        # if not ys:
        #     return on_boundary
        # ys.append(ys[-1] + 4)
        # assert ys[0] == y
        # for y1 in range(y+1, ys[0]-1):
        #     if (x, y1) in grid != on_boundary:
        #         switches += 1
        #         on_boundary = not on_boundary
        for y1 in ys_:
            # switches += (x, y1-1) in grid != (x, y1) in grid
            # switches += (x, y1+1) in grid != (x, y1) in grid
            # switches += (x, y1-1) not in grid and (x, y1) in grid
            # switches += (x, y1+1) not in grid and (x, y1) in grid
            # if (x, y1-1) in grid != on_boundary:
            #     switches += on_boundary
            #     on_boundary = not on_boundary
            if (x, y1) in grid != on_boundary:
                switches += on_boundary
                on_boundary = not on_boundary
            if (x, y1+1) in grid != on_boundary:
                switches += on_boundary
                on_boundary = not on_boundary

        # i have no idea how this works
        # for y1 in range(y+1, max(y2 for x, y2 in points)+4):
        #     # print(f'checking {y1} {(x, y1) in grid} {on_boundary}')
        #     if (x, y1) in grid != on_boundary:
        #         switches += 1
        #         on_boundary = not on_boundary
        # print(f'({x}, {y}) switches: {switches}')
        return switches % 2 == 1

    # def perimeter_check(x1: int, y1: int, x2: int, y2: int) -> bool:
    #     for x in range(min(x1, x2), max(x1, x2) + 1):
    #         if (x, y1) not in grid:
    #             return False
    #         if (x, y2) not in grid:
    #             return False
    #     for y in range(min(y1, y2), max(y1, y2) + 1):
    #         if (x1, y) not in grid:
    #             return False
    #         if (x2, y) not in grid:
    #             return False
    #     return True

    def perimeter_check_line(x1: int, y1: int, x2: int, y2: int) -> bool:
        for x in xs + x_midpoints:
            # for x in range(min(x1, x2), max(x1, x2) + 1):
            if not (min(x1, x2) <= x <= max(x1, x2)):
                continue
            if not contained_in_polygon(x, y1):
                return False
            if not contained_in_polygon(x, y2):
                return False
            # assert (x, y1) != (7, 7)
            # assert (x, y2) != (7, 7)
        # for y in range(min(y1, y2), max(y1, y2) + 1):
        for y in ys + y_midpoints:
            if not (min(y1, y2) <= y <= max(y1, y2)):
                continue
            if not contained_in_polygon(x1, y):
                return False
            if not contained_in_polygon(x2, y):
                return False
        return True

    # def any_rect_contains(i: int, j: int, x: int, y: int) -> bool:
    #     if (x, y) in grid:
    #         return True
    #     for k in range(len(points)):
    #         if k == i or k == j:
    #             continue
    #         if contains_loose(*points[k], *points[i], x, y):
    #             return True
    #     return False

    # def perimeter_check_contained(i: int, j: int, x1: int, y1: int, x2: int, y2: int) -> bool:
    #     for x in range(min(x1, x2), max(x1, x2) + 1):
    #         if not any_rect_contains(i, j, x, y1):
    #             return False
    #         if not any_rect_contains(i, j, x, y2):
    #             return False
    #         # assert (x, y1) != (7, 7)
    #         # assert (x, y2) != (7, 7)
    #     for y in range(min(y1, y2), max(y1, y2) + 1):
    #         if not any_rect_contains(i, j, x1, y):
    #             return False
    #         if not any_rect_contains(i, j, x2, y):
    #             return False
    #     return True

    pairs = list(itertools.combinations(range(len(points)), 2))
    # check pairs of the form (i, i+2) early
    pairs.sort(key=lambda pair: pair[1] - pair[0])

    best_area = 0
    for pair_i, (i, j) in enumerate(pairs):
        # for pair_i, (i, j) in enumerate([(0, 2)]):
        # for pair_i, (i, j) in enumerate([(4, 6)]):
        print(f'{pair_i/len(pairs):.2%} {i}, {j}', end=': ')
        x1, y1 = points[i]
        x2, y2 = points[j]
        area = abs(x1 - x2 + 1) * abs(y1 - y2 + 1)
        # print((x1, y1), (x2, y2), area)
        # if area < best_area:
        #     print('area < ret')
        #     continue
        # if strict_contains_any_rect(i, j):
        #     print('strict_contains_any_rect')
        #     continue
        # if not perimeter_check_contained(i, j, x1, y1, x2, y2):
        #     print('perimeter_check_contained')
        #     continue
        if not perimeter_check_line(x1, y1, x2, y2):
            print('perimeter_check_line')
            continue
        if area > best_area:
            print('new best area:', area)
            best_area = area
        else:
            print()
        # print((x1, y1), (x2, y2), area)
    print(best_area)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
