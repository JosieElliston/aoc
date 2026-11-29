from __future__ import annotations
from operator import le
import os
import timeit
import itertools
import collections
import functools
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def max_bank(bank: list[int]) -> int:
    ret = 0
    for lo in range(len(bank)):
        for hi in range(lo+1, len(bank)):
            ret = max(ret, int(str(bank[lo]) + str(bank[hi])))
    return ret


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        banks: list[list[int]] = [[int(c) for c in line]
                                  for line in f.read().splitlines()]

    ret = 0
    for bank in banks:
        ret += max_bank(bank)
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
