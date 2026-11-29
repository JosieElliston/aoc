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


def fits(lock: list[str], key: list[str]) -> bool:
    for row in range(len(lock)):
        for col in range(len(lock[0])):
            if lock[row][col] == '#' and key[row][col] == '#':
                return False
    return True


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        locks: list[list[str]] = list()
        keys: list[list[str]] = list()
        for group_str in f.read().split('\n\n'):
            group = group_str.splitlines()
            if group[0] == '#####':
                locks.append(group)
            elif group[0] == '.....':
                keys.append(group)
            else:
                raise ValueError

    print(len(list(filter(
        lambda tup: fits(*tup),
        itertools.product(locks, keys)))))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
