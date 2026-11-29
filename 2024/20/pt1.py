from __future__ import annotations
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
        grid = f.read().splitlines()
    
    for index in Index2.indexes(grid):
        if index.get(grid) == 'S':
            start_index = index
        if index.get(grid) == 'E':
            end_index = index
    
    graph = Graph.from_grid(grid, '#')
    cheats = list()
    for index in Index2.indexes(grid):
        # for new_index in index.neighbors4():
        #     if new_index.in_bounds(grid) and new_index.get(grid) != '#':
        #         graph.insert_directed_edge((False, index), (False, new_index), 1)
        #         graph.insert_directed_edge((True, index), (True, new_index), 1)
        if index.get(grid) == '#':
            continue
        for delta in index2_deltas4:
            new_index = index + 2*delta
            if new_index.in_bounds(grid) and new_index.get(grid) != '#':
                edge = (index, new_index)
                # graph.insert_directed_edge(*edge, 2)
                cheats.append(edge)
    
    
    # uncheated_len = graph.dijkstra(start_index)[end_index]
    # print(uncheated_len)
    distances = graph.dijkstra(start_index)
    s = 0
    for l, r in cheats:
        saved = distances[l] - distances[r] - 2
        if saved >= 100:
            print(l, r, saved)
            s += 1
    print(s)
    
    
    # s = 0
    # for l, r in cheats:
    #     saved = graph.dijkstra(l)[r] - 2
    #     if saved >= 100:
    #         print(l, r, saved)
    #         s += 1
    # print(s // 2)

if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
