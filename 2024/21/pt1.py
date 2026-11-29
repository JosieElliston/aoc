from __future__ import annotations
import os
import timeit

from utils import *
start = timeit.default_timer()


@dataclass
class Keypad:
    graph: Graph

    def ways_to_enter_code(self, code: str) -> list[str]:
        # returns strings of ^V<>A
        ret = list()
        node = 'A'
        for c in target:
            for path in graph.dijkstra_paths(node, c):
                ret += path
            node = c
        return ret


# def min_moves_to_enter(graph: Graph, targets: list[str]) -> list[str]:
#     ret = list()
#     node = 'A'
#     for c in target:
#         for path in graph.dijkstra_paths(node, c):
#             ret += path
#         node = c
#     return ret


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().splitlines()

    # +---+---+---+
    # | 7 | 8 | 9 |
    # +---+---+---+
    # | 4 | 5 | 6 |
    # +---+---+---+
    # | 1 | 2 | 3 |
    # +---+---+---+
    #     | 0 | A |
    #     +---+---+
    numeric_keypad_graph = Graph()
    numeric_keypad_graph.insert_symmetric_edge('8', '7', 1)
    numeric_keypad_graph.insert_symmetric_edge('8', '9', 1)
    numeric_keypad_graph.insert_symmetric_edge('5', '4', 1)
    numeric_keypad_graph.insert_symmetric_edge('5', '6', 1)
    numeric_keypad_graph.insert_symmetric_edge('2', '1', 1)
    numeric_keypad_graph.insert_symmetric_edge('2', '3', 1)
    numeric_keypad_graph.insert_symmetric_edge('0', 'A', 1)

    numeric_keypad_graph.insert_symmetric_edge('4', '7', 1)
    numeric_keypad_graph.insert_symmetric_edge('4', '1', 1)
    numeric_keypad_graph.insert_symmetric_edge('5', '8', 1)
    numeric_keypad_graph.insert_symmetric_edge('5', '2', 1)
    numeric_keypad_graph.insert_symmetric_edge('6', '9', 1)
    numeric_keypad_graph.insert_symmetric_edge('6', '3', 1)

    numeric_keypad_graph.insert_symmetric_edge('0', '2', 1)
    numeric_keypad_graph.insert_symmetric_edge('A', '3', 1)

    #     +---+---+
    #     | ^ | A |
    # +---+---+---+
    # | < | v | > |
    # +---+---+---+
    directional_keypad_graph = Graph()
    directional_keypad_graph.insert_symmetric_edge('^', 'A', 1)
    directional_keypad_graph.insert_symmetric_edge('v', '<', 1)
    directional_keypad_graph.insert_symmetric_edge('v', '>', 1)

    directional_keypad_graph.insert_symmetric_edge('v', '^', 1)
    directional_keypad_graph.insert_symmetric_edge('>', 'A', 1)

    s = 0
    for line in lines:
        m = min_moves_to_enter(numeric_keypad_graph, line)
        print(m)
        s += len(m)
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
