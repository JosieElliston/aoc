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


def fits(lock: set[Index2], key: set[Index2]) -> bool:
    return len(lock & key) == 0


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        locks = list()
        keys = list()
        for group_str in f.read().split('\n\n'):
            group = group_str.splitlines()
            if group[0] == '#####':
                locks.append(set(filter(
                    lambda i: i.get(group) == '#',
                    Index2.indexes(group))))
            elif group[0] == '.....':
                keys.append(set(filter(
                    lambda i: i.get(group) == '#',
                    Index2.indexes(group))))
            else:
                raise ValueError

    print(len(list(filter(
        lambda tup: fits(*tup),
        itertools.product(locks, keys)))))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
