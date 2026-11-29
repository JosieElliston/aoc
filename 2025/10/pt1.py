from __future__ import annotations
import itertools
import os
import timeit
start = timeit.default_timer()


Indicator = list[int]
Button = list[int]


def min_presses(indicator: Indicator, buttons: list[Button]) -> int:
    INFTY = 100000000000000
    ret = INFTY
    for presses in itertools.product([False, True], repeat=len(buttons)):
        indicator1 = [False] * len(indicator)
        for press, button in zip(presses, buttons, strict=True):
            if not press:
                continue
            for i in button:
                indicator1[i] = not indicator1[i]
        if indicator1 == indicator:
            ret = min(ret, sum(presses))
    assert ret < INFTY
    return ret


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().splitlines()

    indicators: list[Indicator] = []
    buttonss: list[list[Button]] = []
    for line in lines:
        line_l = line.split(' ')
        indicators.append([c == '#' for c in line_l[0][1:-1]])
        buttons = []
        for button_s in line_l[1:-1]:
            assert button_s[0] == '('
            assert button_s[-1] == ')'
            buttons.append([int(c) for c in button_s[1:-1].split(',')])
        buttonss.append(buttons)

    print(sum(
        min_presses(indicator, buttons)
        for indicator, buttons in
        zip(indicators, buttonss, strict=True)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
