from __future__ import annotations
from collections import defaultdict
import functools
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@functools.cache
def ways_to_make(target: str) -> int:
    if len(target) == 0:
        return 1
    if target[0] not in char_tools:
        return 0
    return sum(
        ways_to_make(target[len(tool):])
        for tool in char_tools[target[0]]
        if target[:len(tool)] == tool)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        global char_tools
        tools, targets = f.read().split('\n\n')
        tools = tools.split(', ')
        char_tools = defaultdict(list)
        for tool in tools:
            char_tools[tool[0]].append(tool)
        targets = targets.splitlines()
    # print(char_tools)
    # print(sum(map(ways_to_make, targets)))
    s = 0
    for target in targets:
        # print()
        # print(target)
        s += ways_to_make(target)
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
