from __future__ import annotations
import itertools
import os
import timeit
from typing import Generator, Optional
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def pushes_to_win(
    a_delta: int,
    b_delta: int,
    target: int,
) -> Generator[tuple[int, int]]:
    # for a_push in range(101):
    #     for b_push in range(101):
    #         if a_push * a_delta + b_push * b_delta == target:
    #             yield (a_push, b_push)

    a_push = 0
    while a_push * a_delta < target:
        remaining = target - a_push * a_delta
        assert remaining > 0
        b_push = remaining // b_delta
        if b_push * b_delta == remaining:
            assert a_push * a_delta + b_push * b_delta == target
            yield (a_push, b_push)
        a_push += 1


def tokens_for_pushes(pushes: tuple[int, int]) -> int:
    return 3*pushes[0] + pushes[1]


def tokens_to_win(
    a_x: int,
    a_y: int,
    b_x: int,
    b_y: int,
    target_x: int,
    target_y: int,
) -> Optional[int]:
    return min(
        (tokens_for_pushes(pushes)
         for pushes in
         set(pushes_to_win(a_x, b_x, target_x)) &
         set(pushes_to_win(a_y, b_y, target_y))),
        default=None)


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
