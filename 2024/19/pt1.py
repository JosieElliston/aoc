from __future__ import annotations
from collections import defaultdict
import itertools
import os
from re import L
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


Tri = defaultdict[str, 'Tri']


def is_possible(base_tri: Tri, local_tri: Tri, target: str) -> bool:
    if len(target) == 0:
        return True
    # if len(tri) == 0:
    #     return False
    # return any(is_possible(sub_tri, target[1:]) for sub_tri in tri[target[0]])
    if target[0] not in local_tri:
        return False
    if target[0] not in base_tri:
        return False
    return is_possible(base_tri, base_tri | local_tri[target[0]], target[1:])


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        tools, targets = f.read().split('\n\n')
        tools = tools.split(', ')
        targets = targets.splitlines()
    
    tri: Tri = dict() # type: ignore
    for tool in tools:
        d = tri
        for l, r in itertools.pairwise(tool):
            if l not in d:
                d[l] = dict() # type: ignore
            d = d[l]
    print(tri)
    print(sum(is_possible(tri, tri, target) for target in targets))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
