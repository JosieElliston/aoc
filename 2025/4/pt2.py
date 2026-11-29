# top 874

from __future__ import annotations
import os
import timeit
import itertools
import collections
import functools
from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = list(map(list, f.read().splitlines()))
    ret = 0
    changed = True
    while changed:
        changed = False
        for i in Index2.indexes(lines):
            if i.get(lines) != '@':
                continue
            count = 0
            for neighbor in i.neighbors8():
                if not neighbor.in_bounds(lines):
                    continue
                count += neighbor.get(lines) == '@'
            if count < 4:
                lines[i.row][i.col] = '#'
                changed = True
                ret += 1
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
