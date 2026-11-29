from __future__ import annotations
import os
import timeit
import itertools
import collections
import functools
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        commands: list[tuple[str, int]] = []
        for line in f.read().splitlines():
            commands.append((line[0], int(line[1:])))
    dial = 50
    ret = 0
    for dir, dist in commands:
        for _ in range(dist):
            if dir == 'R':
                dial += 1
            elif dir == 'L':
                dial -= 1
            else:
                raise ValueError()
            dial %= 100
            if dial == 0:
                ret += 1
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
