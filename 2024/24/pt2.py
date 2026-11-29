from __future__ import annotations
from copy import deepcopy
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


def run(gates: set[tuple[str, str, str, str]], wires: dict[str, bool]) -> dict[str, bool]:
    gates = deepcopy(gates)
    wires = deepcopy(wires)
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
        # if gates == new_gates:
        #     # no change
        #     print('no change, kinda broken maybe')
        #     return None
        gates = new_gates

    return wires


def f_x_y(gates: set[tuple[str, str, str, str]], x: int, y: int) -> int:
    global x_bits, y_bits
    wires: dict[str, bool] = dict()
    for i in range(x_bits):
        wires[f'x{i:02}'] = (x >> i) & 1 == 1
    for i in range(y_bits):
        wires[f'y{i:02}'] = (y >> i) & 1 == 1
    wires = run(gates, wires)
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


def test_gates(gates: set[tuple[str, str, str, str]]) -> bool:
    global x_bits, y_bits
    x_max = 2**x_bits
    y_max = 2**y_bits
    TEST_N = 100
    for _ in range(TEST_N):
        x = random.randrange(x_max)
        y = random.randrange(y_max)
        # if f_x_y(gates, x, y) != x+y:
        out = f_x_y(gates, x, y)
        # print(out)
        # print('only for testing: remove')
        # if out != x & y:
        if out != x + y:
            return False
    return True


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

    test_gates(init_gates)

    for swap_left in itertools.combinations(
            init_gates, r=SWAP_COUNT):
        for swap_right in itertools.permutations(
                init_gates - set(swap_left), r=SWAP_COUNT):
            # TODO: this has redundant iterations
            swaps = list()
            for i in range(SWAP_COUNT):
                swaps.append(swap_left[i])
                swaps.append(swap_right[i])
            # swaps: list[tuple[str, str, str, str]] = list(itertools.chain(zip(swap_left, swap_right, strict=True)))

    # for swaps in itertools.combinations(
    #         init_gates, r=SWAP_COUNT*2):
            # print()
            # print(swaps)
            # print(','.join(gate[-1] for gate in swaps))
            gates = deepcopy(init_gates)
            for i in range(SWAP_COUNT):
                l = swaps[2*i]
                r = swaps[2*i+1]
                # print_lines(gates)
                gates.remove(l)
                gates.remove(r)
                l_left, l_op, l_right, l_out = l
                r_left, r_op, r_right, r_out = r
                gates.add((l_left, l_op, l_right, r_out))
                gates.add((r_left, r_op, r_right, l_out))
            if test_gates(gates):
                print('FOUND!!!!!!')
                print(','.join(sorted(gate[-1] for gate in swaps)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
