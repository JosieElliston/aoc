from __future__ import annotations
from calendar import c
from collections import Counter
import os
import timeit

from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    filter_time = 100
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # filter_time = 50
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        grid = f.read().splitlines()

    for index in Index2.indexes(grid):
        if index.get(grid) == 'S':
            start_index = index
        if index.get(grid) == 'E':
            end_index = index

    graph = Graph.from_grid(grid, '#')
    cheats = set()
    for index in Index2.indexes(grid):
        if index.get(grid) == '#':
            continue
        for delta_row in range(-20, 21):
            for delta_col in range(-20, 21):
                new_index = index + Index2(delta_row, delta_col)
                if not new_index.in_bounds(grid):
                    continue
                if new_index.get(grid) == '#':
                    continue
                if new_index == index:
                    continue
                if (new_index-index).manhattan_len() > 20:
                    continue
                cheats.add((index, new_index))
    print('len(cheats):', len(cheats))
    for l, r in cheats:
        assert (r, l) in cheats
    counter = Counter()
    distances = graph.dijkstra(start_index)
    for l, r in cheats:
        saved = distances[l] - distances[r] - (l-r).manhattan_len()
        if saved >= filter_time:
            counter[saved] += 1
    print(counter)
    print(sum(counter.values()))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
