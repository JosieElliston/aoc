from __future__ import annotations
import functools
import itertools
import os
import timeit
import scipy.optimize
# from utils import *
start = timeit.default_timer()

# 17188 wrong


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


Joltage = tuple[int, ...]
Button = tuple[int, ...]

INFTY = 100000000000000


def min_presesses(joltage: Joltage, buttons: tuple[Button, ...]) -> int:
    # bound = list(map(float, joltage))
    bound = joltage
    constraint = scipy.optimize.LinearConstraint([[
        1 if i in button else 0
        for button in buttons]
        for i in range(len(joltage))],
        lb=bound,
        ub=bound)
    ret = scipy.optimize.milp(
        [1] * len(buttons),
        constraints=constraint,
        integrality=1)
    assert ret.status == 0
    assert ret.success
    assert int(ret.fun) == ret.fun
    return int(ret.fun)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().splitlines()

    buttonss: list[tuple[Button]] = []
    joltages: list[Joltage] = []
    for line in lines:
        line_l = line.split(' ')
        joltages.append(tuple(int(c) for c in line_l[-1][1:-1].split(',')))
        buttons = []
        for button_s in line_l[1:-1]:
            assert button_s[0] == '('
            assert button_s[-1] == ')'
            buttons.append(tuple(int(c) for c in button_s[1:-1].split(',')))
        buttons.sort(key=len, reverse=True)
        buttonss.append(tuple(buttons))

    # print(indicators)
    # print(buttonss)
    ret = 0
    for i, (joltage, buttons) in enumerate(zip(joltages, buttonss, strict=True)):
        r = min_presesses(joltage, buttons)
        assert r < INFTY
        ret += r
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
