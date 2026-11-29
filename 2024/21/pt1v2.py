from __future__ import annotations
import itertools
import os
import timeit

from utils import *
start = timeit.default_timer()


@dataclass
class Keypad:
    graph: Graph

    def ways_to_enter_code(self, code: str) -> list[str]:
        # returns strings of ^V<>A
        ret: list[str] = ['']
        node = 'A'
        for c in code:
            for path in self.graph.dijkstra_paths(node, c):
                ret = [r + p for r, p in itertools.product(ret, path)]
            node = c
        m = min(ret, key=len)
        ret = list(filter(lambda p: len(p) == m, ret))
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
    numeric_keypad_graph.insert_directed_edge('7', '8', '>')
    numeric_keypad_graph.insert_directed_edge('8', '9', '>')
    numeric_keypad_graph.insert_directed_edge('4', '5', '>')
    numeric_keypad_graph.insert_directed_edge('5', '6', '>')
    numeric_keypad_graph.insert_directed_edge('1', '2', '>')
    numeric_keypad_graph.insert_directed_edge('2', '3', '>')
    numeric_keypad_graph.insert_directed_edge('0', 'A', '>')

    numeric_keypad_graph.insert_directed_edge('8', '7', '<')
    numeric_keypad_graph.insert_directed_edge('9', '8', '<')
    numeric_keypad_graph.insert_directed_edge('5', '4', '<')
    numeric_keypad_graph.insert_directed_edge('6', '5', '<')
    numeric_keypad_graph.insert_directed_edge('2', '1', '<')
    numeric_keypad_graph.insert_directed_edge('3', '2', '<')
    numeric_keypad_graph.insert_directed_edge('A', '0', '<')

    numeric_keypad_graph.insert_directed_edge('7', '4', 'v')
    numeric_keypad_graph.insert_directed_edge('8', '5', 'v')
    numeric_keypad_graph.insert_directed_edge('9', '6', 'v')
    numeric_keypad_graph.insert_directed_edge('4', '1', 'v')
    numeric_keypad_graph.insert_directed_edge('5', '2', 'v')
    numeric_keypad_graph.insert_directed_edge('6', '3', 'v')
    numeric_keypad_graph.insert_directed_edge('2', '0', 'v')
    numeric_keypad_graph.insert_directed_edge('3', 'A', 'v')

    numeric_keypad_graph.insert_directed_edge('4', '7', '^')
    numeric_keypad_graph.insert_directed_edge('5', '8', '^')
    numeric_keypad_graph.insert_directed_edge('6', '9', '^')
    numeric_keypad_graph.insert_directed_edge('1', '4', '^')
    numeric_keypad_graph.insert_directed_edge('2', '5', '^')
    numeric_keypad_graph.insert_directed_edge('3', '6', '^')
    numeric_keypad_graph.insert_directed_edge('0', '2', '^')
    numeric_keypad_graph.insert_directed_edge('A', '3', '^')
    
    numeric_keypad = Keypad(numeric_keypad_graph)

    #     +---+---+
    #     | ^ | A |
    # +---+---+---+
    # | < | v | > |
    # +---+---+---+
    directional_keypad_graph = Graph()
    directional_keypad_graph.insert_directed_edge('^', 'A', '>')
    directional_keypad_graph.insert_directed_edge('<', 'v', '>')
    directional_keypad_graph.insert_directed_edge('v', '>', '>')

    directional_keypad_graph.insert_directed_edge('A', '^', '<')
    directional_keypad_graph.insert_directed_edge('v', '<', '<')
    directional_keypad_graph.insert_directed_edge('>', 'v', '<')

    directional_keypad_graph.insert_directed_edge('^', 'v', 'v')
    directional_keypad_graph.insert_directed_edge('A', '>', 'v')

    directional_keypad_graph.insert_directed_edge('v', '^', '^')
    directional_keypad_graph.insert_directed_edge('>', 'A', '^')
    
    directional_keypad = Keypad(directional_keypad_graph)

    s = 0
    for line in lines:
        m = numeric_keypad.ways_to_enter_code(line)
        print(m)
        s += len(m)
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
