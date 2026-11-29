from __future__ import annotations
import pyvis
import os
import timeit
start = timeit.default_timer()


PATH = os.path.dirname(__file__) + '/graphs/graph'


def color_of_node(node: str) -> str:
    match node[0]:
        case 'x':
            return 'red'
        case 'y':
            return 'blue'
        case 'z':
            return 'green'
        case _:
            return 'grey'


def main() -> None:
    SWAP_COUNT = 4
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # SWAP_COUNT = 2
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        init_str, gates_str = f.read().split('\n\n')

    wires: dict[str, bool] = dict()
    for line in init_str.splitlines():
        wire, value_str = line.split(': ')
        assert value_str == '0' or value_str == '1'
        wires[wire] = value_str == '1'
    del init_str

    global x_bits, y_bits
    x_bits = 1+max(map(lambda wire: int(wire[1:]), filter(
        lambda wire: wire[0] == 'x', wires)))
    y_bits = 1+max(map(lambda wire: int(wire[1:]), filter(
        lambda wire: wire[0] == 'y', wires)))
    del wires

    init_gates: set[tuple[str, str, str, str]] = set()
    for line in gates_str.splitlines():
        left, op, right, _, out = line.split(' ')
        assert op in ['AND', 'OR', 'XOR']
        init_gates.add((left, op, right, out))
    del gates_str

    # graph = networkx.Graph()
    # graph.to_directed()
    # for left, op, right, out in init_gates:
    #     graph.add_edge(left, out)
    #     graph.add_edge(right, out)

    graph = pyvis.network.Network(directed=True)
    for left, op, right, out in init_gates:
        graph.add_node(left, color=color_of_node(left))
        graph.add_node(right, color=color_of_node(right))
        graph.add_node(out, color=color_of_node(out))
    for left, op, right, out in init_gates:
        graph.add_edge(left, out, title=op + ' L')
        graph.add_edge(right, out, title=op + ' R')
    graph.toggle_physics(True)
    graph.show_buttons(filter_=['physics'])
    graph.show(PATH+'.html', notebook=False)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
