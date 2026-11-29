from __future__ import annotations
from copy import deepcopy
import copy
import itertools
from optparse import Option
import os
import random
import timeit
from typing import Optional
start = timeit.default_timer()


def print_lines(lines) -> None:
    print()
    print('\n'.join(' '.join(str(c) for c in line) for line in lines))


def run(gates: set[tuple[str, str, str, str]], wires: dict[str, bool]) -> Optional[dict[str, bool]]:
    gates = deepcopy(gates)
    wires = deepcopy(wires)
    while len(gates) != 0:
        new_gates = copy.copy(gates)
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
        if gates == new_gates:
            return None
        # if gates == new_gates:
        #     # no change
        #     print('no change, kinda broken maybe')
        #     return None
        gates = new_gates

    return wires


def f_x_y(gates: set[tuple[str, str, str, str]], x: int, y: int) -> Optional[int]:
    global x_bits, y_bits
    wires: dict[str, bool] = dict()
    for i in range(x_bits):
        wires[f'x{i:02}'] = (x >> i) & 1 == 1
    for i in range(y_bits):
        wires[f'y{i:02}'] = (y >> i) & 1 == 1
    wires = run(gates, wires)  # type: ignore
    if wires is None:
        return None
    return int(
        ''.join(
            map(
                lambda wire: '1' if wires[wire] else '0',
                sorted(
                    filter(
                        lambda wire: wire[0] == 'z',
                        wires.keys()),
                    reverse=True))),
        base=2)


def index_of_first_wrong_output(gates: set[tuple[str, str, str, str]]) -> int:
    global x_bits, y_bits
    x_max = 2**x_bits
    y_max = 2**y_bits
    assert x_max == y_max
    i = x_max
    TEST_N = 100
    for _ in range(TEST_N):
        x = random.randrange(x_max)
        y = random.randrange(y_max)
        # if f_x_y(gates, x, y) != x+y:
        out = f_x_y(gates, x, y)
        # print(out)
        # print('only for testing: remove')
        # if out != x & y:
        if out is None:
            i = 0
        elif out != x + y:
            mask = out ^ (x + y)
            first_one = list(reversed(bin(mask)[2:])).index('1')
            assert mask >> first_one & 1 == 1
            # if first_one == 19:
            # print(f'\nx: {bin(x)}\ny: {bin(y)}\no: {bin(out)}\ne: {bin(x+y)}')
            i = min(i, first_one)
    return i


def swap(gates: set[tuple[str, str, str, str]], l_out: str, r_out: str) -> set[tuple[str, str, str, str]]:
    gates = deepcopy(gates)
    l = None
    r = None
    for gate in gates:
        if gate[-1] == l_out:
            l = gate
        if gate[-1] == r_out:
            r = gate
    assert l is not None
    assert r is not None
    gates.remove(l)
    gates.remove(r)
    l_left, l_op, l_right, l_out = l
    r_left, r_op, r_right, r_out = r
    gates.add((l_left, l_op, l_right, r_out))
    gates.add((r_left, r_op, r_right, l_out))
    return gates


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

    init_gates = swap(init_gates, 'z13', 'vcv')
    init_gates = swap(init_gates, 'z19', 'vwp')
    init_gates = swap(init_gates, 'z25', 'mps')
    init_gates = swap(init_gates, 'cqm', 'vjv')

    print(index_of_first_wrong_output(init_gates))

    print(','.join(sorted(['z13', 'vcv',
                           'z19', 'vwp',
                           'z25', 'mps',
                           'cqm', 'vjv',])))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
