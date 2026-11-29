from __future__ import annotations
import os
import timeit
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        points: list[tuple[int, int]] = [
            tuple(map(int, line.split(',')))  # type: ignore
            for line in f.read().splitlines()]

    # maximum valid area

    def contains(x1: int, y1: int, x2: int, y2: int, x: int, y: int) -> bool:
        return min(x1, x2) < x < max(x1, x2) and min(y1, y2) < y < max(y1, y2)

    ret = 0
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            x1, y1 = points[i]
            x2, y2 = points[j]
            for k in range(len(points)):
                if k == i or k == j:
                    continue
                if contains(x1, y1, x2, y2, *points[k]):
                    break
            else:
                area = abs(x1 - x2 + 1) * abs(y1 - y2 + 1)
                ret = max(ret, area)
                print((x1, y1), (x2, y2), area)
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
