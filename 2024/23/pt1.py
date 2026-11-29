from __future__ import annotations
import itertools
import os
import timeit
from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        g = Graph()
        for line in f.read().splitlines():
            l, r = line.split('-')
            g.insert_symmetric_edge(l, r, 1)
    print(g.connected_components())
    tri_ccs = set()
    for cc in g.connected_components():
        if len(cc) < 3:
            continue
        if not any('t' in v for v in cc):
            continue
        tri_ccs.update(frozenset(itertools.combinations(cc, r=3)))
    tri_ccs = set(filter(lambda cc: any('t' in v for v in cc), tri_ccs))
    print(len(tri_ccs))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
