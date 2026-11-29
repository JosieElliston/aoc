from __future__ import annotations
import functools
import itertools
import os
import timeit
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


Joltage = tuple[int, ...]
Button = tuple[int, ...]

INFTY = 100000000000000

@functools.cache
def min_presesses(joltage: Joltage, buttons: tuple[Button, ...]) -> int:
    if joltage == (0,) * len(joltage):
        return 0
    buttons = tuple(b for b in buttons if all(joltage[i] > 0 for i in b))
    if len(buttons) == 0:
        return INFTY
    
    # nonzero check
    for i in range(len(joltage)):
        if joltage[i] == 0:
            continue
        if not any(i in button for button in buttons):
            return INFTY
    
    # exactly one slot check
    for i in range(len(joltage)):
        if joltage[i] == 0:
            continue
        if 1 == sum(1 for button in buttons if i in button):
            button = next(button for button in buttons if i in button)
            n = joltage[i]
            joltage_residual = list(joltage)
            for j in button:
                joltage_residual[j] -= n
                if joltage_residual[j] < 0:
                    return INFTY
            return n + min_presesses(tuple(joltage_residual), tuple(b for b in buttons if b != button))

        
    
    ret = INFTY
    for n in itertools.count():
        joltage_residual = list(joltage)
        for i in buttons[-1]:
            joltage_residual[i] -= n
            if joltage_residual[i] < 0:
                return ret
        ret = min(ret, n+min_presesses(tuple(joltage_residual), buttons[:-1]))
    return ret


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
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
        print(f'{i/len(joltages):.4f}')
        r = min_presesses(joltage, buttons)
        assert r < INFTY
        ret += r
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
