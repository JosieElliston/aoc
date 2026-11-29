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
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = [line.split() for line in f.read().splitlines()]
    lines_t = list(zip(*lines))
    del lines
    # print(lines_t)
    ret = 0
    for line in lines_t:
        line, op = line[:-1], line[-1]
        line = list(map(int, line))
        if op == '+':
            ret += sum(line)
        elif op == '*':
            ret += functools.reduce(lambda x, y: x * y, line)
        else:
            raise ValueError
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
