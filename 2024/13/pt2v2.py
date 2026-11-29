from __future__ import annotations
import itertools
import os
import timeit
from typing import Optional
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def b_pushes_to_win(
    b_x: int,
    b_y: int,
    target_x: int,
    target_y: int,
) -> Optional[int]:
    x_push = target_x // b_x
    if x_push * b_x != target_x:
        return None
    y_push = target_y // b_y
    if y_push * b_y != target_y:
        return None
    if x_push != y_push:
        return None
    return x_push


def tokens_to_win(
    a_x: int,
    a_y: int,
    b_x: int,
    b_y: int,
    target_x: int,
    target_y: int,
) -> Optional[int]:
    ret = None
    for a_push in itertools.count():
        if a_push * a_x > target_x or a_push * a_y > target_y:
            break
        b_push = b_pushes_to_win(
            b_x,
            b_y,
            target_x - a_push * a_x,
            target_y - a_push * a_y)
        if b_push is not None:
            assert a_push * a_x + b_push * b_x == target_x
            assert a_push * a_y + b_push * b_y == target_y
            tokens = 3 * a_push + b_push
            if ret is None:
                ret = tokens
            else:
                ret = min(ret, tokens)
    return ret


def tokens_to_win_machine(machine: str) -> Optional[int]:
    print('tokens_to_win_machine')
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
