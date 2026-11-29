from __future__ import annotations
import itertools
import os
import timeit
from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        g = Graph()
        for line in f.read().splitlines():
            l, r = line.split('-')
            g.insert_symmetric_edge(l, r, 1)

    tri_ccs = set()
    for t in filter(lambda node: node[0] == 't', g.neighbors):
        for l, r in itertools.combinations(g.neighbors[t].keys(), r=2):
            if r in g.neighbors[l]:
                assert l in g.neighbors[r]
                tri_ccs.add(frozenset((t, l, r)))
    print(len(tri_ccs))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
