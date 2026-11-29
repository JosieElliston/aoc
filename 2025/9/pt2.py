from __future__ import annotations
import os
import timeit
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    # interior = (87483, 80890)
    # interior = (87485, 80890)
    # interior = (75267, 9697)
    # interior = (75269, 9697)
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    interior = (10, 2)
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        points: list[tuple[int, int]] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]

    # grid = [
    #     [False] * max(x for x, y in points)
    #     for _ in range(max(y for x, y in points))]
    # grid = [
    #     [False] * 100000
    #     for _ in range(100000)]
    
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
        
    assert interior not in grid
    
    # flood fill
    stack: list[tuple[int, int]] = [interior]
    while stack:
        print(len(stack))
        x, y = stack.pop()
        if (x, y) in grid:
            continue
        grid.add((x, y))
        if (x + 1, y) not in grid:
            stack.append((x + 1, y))
        if (x - 1, y) not in grid:
            stack.append((x - 1, y))
        if (x, y + 1) not in grid:
            stack.append((x, y + 1))
        if (x, y - 1) not in grid:
            stack.append((x, y - 1))

    
    # maximum valid area
    def valid(x1: int, y1: int, x2: int, y2: int) -> bool:
        for x in range(min(x1, x2), max(x1, x2) + 1):
            for y in range(min(y1, y2), max(y1, y2) + 1):
                if (x, y) not in grid:
                    # if grid[y][x]:
                    return False
        return True

    ret = 0
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            x1, y1 = points[i]
            x2, y2 = points[j]
            if not valid(x1, y1, x2, y2):
                continue
            area = abs(x1 - x2+1) * abs(y1 - y2+1)
            ret = max(ret, area)
            # print((x1, y1), (x2, y2), area)
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
