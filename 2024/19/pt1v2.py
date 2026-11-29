from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def is_possible(target: str) -> bool:
    if len(target) == 0:
        return True
    return any(
        is_possible(target[len(tool):])
        for tool in tools
        if target[:len(tool)] == tool)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        global tools
        tools, targets = f.read().split('\n\n')
        tools = tools.split(', ')
        targets = targets.splitlines()

    s = 0
    for target in targets:
        print(target)
        if is_possible(target):
            s += 1
    print(s)
    # print(sum(map(is_possible, targets)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
