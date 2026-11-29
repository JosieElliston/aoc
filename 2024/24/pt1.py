from __future__ import annotations
from copy import deepcopy
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        init_str, gates_str = f.read().split('\n\n')
        wires: dict[str, bool] = dict()
        for line in init_str.splitlines():
            wire, value_str = line.split(': ')
            assert value_str == '0' or value_str == '1'
            wires[wire] = value_str == '1'
        gates: set[tuple[str, str, str, str]] = set()
        for line in gates_str.splitlines():
            left, op, right, _, out = line.split(' ')
            assert op in ['AND', 'OR', 'XOR']
            gates.add((left, op, right, out))

    while len(gates) != 0:
        new_gates = deepcopy(gates)
        for gate in gates:
            left, op, right, out = gate
            assert out not in wires
            if left not in wires:
                continue
            if right not in wires:
                continue
            match op:
                case 'AND':
                    wires[out] = wires[left] and wires[right]
                case 'OR':
                    wires[out] = wires[left] or wires[right]
                case 'XOR':
                    wires[out] = wires[left] != wires[right]
                case _:
                    raise ValueError
            new_gates.remove(gate)
        gates = new_gates

    print(
        int(
            ''.join(
                map(
                    lambda wire: '1' if wires[wire] else '0',
                    sorted(
                        filter(
                            lambda wire: wire[0] == 'z',
                            wires.keys()),
                        reverse=True))),
            base=2))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
