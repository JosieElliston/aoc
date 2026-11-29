from __future__ import annotations
from hmac import new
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
        lines = f.read().splitlines()
    # beams = [False] * len(lines[0])
    # beams[lines[0].index('S')] = True
    beams = {lines[0].index('S')}
    ret = 0
    for line in lines[1:]:
        # new_beams = [False] * len(line)
        # new_beams = set()
        new_beams = beams.copy()
        for i, c in enumerate(line):
            assert c in '.^'
            if c == '.':
                continue
            if i not in beams:
                continue
            new_beams.remove(i)
            new_beams.add(i-1)
            new_beams.add(i+1)
            ret += 1
            
        beams = new_beams
        
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
