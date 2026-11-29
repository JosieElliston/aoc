from __future__ import annotations
from collections import defaultdict
import functools
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@functools.cache
def is_possible(target: str) -> bool:
    if len(target) == 0:
        return True
    if target[0] not in char_tools:
        return False
    return any(
        is_possible(target[len(tool):]) 
        for tool in char_tools[target[0]]
        if target[:len(tool)] == tool)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        global char_tools
        tools, targets = f.read().split('\n\n')
        tools = tools.split(', ')
        char_tools = defaultdict(list)
        for tool in tools:
            char_tools[tool[0]].append(tool)
        targets = targets.splitlines()
    # print(char_tools)
    s = 0
    for target in targets:
        print()
        print(target)
        if is_possible(target):
            s += 1
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
