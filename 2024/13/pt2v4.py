from __future__ import annotations
import itertools
import os
import timeit
from typing import Optional
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def tokens_to_win(
    a_x: int,
    a_y: int,
    b_x: int,
    b_y: int,
    target_x: int,
    target_y: int,
) -> Optional[int]:
    # just solve the system of linear equations
    det = a_x*b_y - b_x*a_y
    if det == 0:
        return None
    #   d -b
    #  -c  a
    a_push = (b_y * target_x - b_x * target_y) / det
    b_push = (-a_y * target_x + a_x * target_y) / det
    if a_push != int(a_push):
        return None
    if b_push != int(b_push):
        return None
    assert a_push == int(a_push)
    assert b_push == int(b_push)
    a_push = int(a_push)
    b_push = int(b_push)
    assert a_push * a_x + b_push * b_x == target_x
    assert a_push * a_y + b_push * b_y == target_y
    return 3 * a_push + b_push


def tokens_to_win_machine(machine: str) -> Optional[int]:
    # print('tokens_to_win_machine')
    a, b, target = machine.splitlines()
    # offset = 0
    offset = 10000000000000
    return tokens_to_win(
        int(a.partition('X+')[2].partition(',')[0]),
        int(a.partition('Y+')[2]),
        int(b.partition('X+')[2].partition(',')[0]),
        int(b.partition('Y+')[2]),
        int(target.partition('X=')[2].partition(',')[0])+offset,
        int(target.partition('Y=')[2])+offset)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        machines = f.read().split('\n\n')

    ret = 0
    for machine in machines:
        tokens = tokens_to_win_machine(machine)
        if tokens is not None:
            ret += tokens
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
