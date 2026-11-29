from __future__ import annotations
import os
from pickle import NONE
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
    ret = None
    for a_push in range(101):
        for b_push in range(101):
            if (a_push * a_x + b_push * b_x == target_x and
                a_push * a_y + b_push * b_y == target_y):
                tokens = 3 * a_push + b_push
                if ret is None:
                    ret = tokens
                else:
                    ret = min(ret, tokens)
    return ret


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        machines = f.read().split('\n\n')

    ret = 0
    for machine in machines:
        a, b, target = machine.splitlines()
        tokens = tokens_to_win(
            int(a.partition('X+')[2].partition(',')[0]),
            int(a.partition('Y+')[2]),
            int(b.partition('X+')[2].partition(',')[0]),
            int(b.partition('Y+')[2]),
            int(target.partition('X=')[2].partition(',')[0]),
            int(target.partition('Y=')[2]))
        if tokens is not None:
            ret += tokens
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
