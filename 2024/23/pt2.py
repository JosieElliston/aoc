from __future__ import annotations
import functools
import os
import timeit
from utils import *
start = timeit.default_timer()

def intersection(l: Sequence[set[T]]) -> set[T]:
    return functools.reduce(
            lambda l, r: l & r,
            (set(graph.neighbors[node].keys()) for node in must_use),
            nodes)


@functools.cache
def largest_complete_subgraph(must_use: frozenset[str]) -> frozenset[str]:
    global graph, nodes
    best = must_use
    for new_node in functools.reduce(
            lambda l, r: l & r,
            (set(graph.neighbors[node].keys()) for node in must_use),
            nodes):
        new_subgraph = largest_complete_subgraph(
            must_use | {new_node})
        if len(new_subgraph) > len(best):
            best = new_subgraph
    return best
# @functools.cache
# def largest_complete_subgraph(must_use: frozenset[str]) -> frozenset[str]:
#     global graph, nodes
#     return max(
#         [largest_complete_subgraph(
#             must_use | {new_node})
#         for new_node in
#         functools.reduce(
#             lambda l, r: l & r,
#             (set(graph.neighbors[node].keys()) for node in must_use),
#             nodes)]
#         key=len,
#         default=must_use)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        global graph
        graph = Graph()
        for line in f.read().splitlines():
            l, r = line.split('-')
            graph.insert_symmetric_edge(l, r, 1)
        global nodes
        nodes = set(graph.neighbors.keys())
    print(','.join(sorted(largest_complete_subgraph(frozenset()))))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
