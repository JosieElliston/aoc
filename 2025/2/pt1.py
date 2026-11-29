from __future__ import annotations
import os
from re import I
import timeit
import itertools
import collections
import functools
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))

def is_invalid(id_i: int) -> bool:
    id = str(id_i)
    return id[len(id)//2:] == id[:len(id)//2]

def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().split(',')
    ret = 0
    for line in lines:
        l_str, r_str = line.split('-')
        l = int(l_str)
        r = int(r_str)
        for id in range(int(l), int(r)+1): 
            if is_invalid(id):
                ret += id
    print(ret)  




if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
