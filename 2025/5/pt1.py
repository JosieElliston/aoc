from __future__ import annotations
import os
import timeit
import itertools
import collections
import functools

from matplotlib.style import available
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        ranges_str, available_str = f.read().split('\n\n')
    ranges = list()
    for line in ranges_str.splitlines():
        l, r = line.split('-')
        ranges.append((int(l), int(r)))
    available = list(map(int, available_str.splitlines()))
    ret = 0
    for id in available:
        for r in ranges:
            if r[0] <= id <= r[1]:
                break
        else:
            continue
        ret += 1
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
