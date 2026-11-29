from __future__ import annotations
from collections import Counter
import functools
import os
import timeit
# from utils import *
start = timeit.default_timer()

Present = tuple[tuple[bool, ...], ...]
PresentCounter = tuple[int, ...]


def present_str(present: Present) -> str:
    return '\n'.join(''.join(
        '#' if c else '.' for c in line)
        for line in present)


def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        presents: list[Present] = []
        lines = f.read().split('\n\n')
        for present_s in lines[:-1]:
            presents.append(tuple(tuple(
                c == '#' for c in line)
                for line in present_s.splitlines()[1:]))
        trees: list[tuple[int, int, PresentCounter]] = []
        for present_s in lines[-1].splitlines():
            width_height, counts_s = present_s.split(': ')
            width, height = map(int, width_height.split('x'))
            trees.append((width, height, tuple(map(int, counts_s.split(' ')))))

    for present in presents:
        assert len(present) == 3
        assert all(len(line) == 3 for line in present)

    rot_flips: list[list[Present]] = []
    for present in presents:
        ret: set[Present] = set()
        for _ in range(4):
            present = [list(row) for row in zip(*present[::-1])]
            ret.add(tuple(tuple(row) for row in present))
            flipped = [row[::-1] for row in present]
            ret.add(tuple(tuple(row) for row in flipped))
        rot_flips.append(list(ret))

    print('\n\n'.join(map(present_str, presents)))
    print(trees)

    print('\n\n\n\n'.join('\n\n'.join(
        map(present_str, rf))
        for rf in rot_flips))
    
    def blit(tree_: tuple[tuple[bool, ...], ...], present: Present, x: int, y: int) -> Present | None:
        tree = [list(line) for line in tree_]
        for py, line in enumerate(present):
            for px, c in enumerate(line):
                if not c:
                    continue
                if tree[y + py][x + px]:
                    return None
                tree[y + py][x + px] = True
        return tuple(tuple(row) for row in tree)

    # entered: set[tuple[tuple[tuple[bool, ...], ...], PresentCounter]] = set()
    @functools.cache
    def can_fit(tree: tuple[tuple[bool, ...], ...], counter: PresentCounter) -> bool:
        # if (tree, counter) in entered:
        #     return False
        # entered.add((tree, counter))
        assert all(c >= 0 for c in counter)
        print()
        print(present_str(tree))
        print(counter)
        print()
        if all(c == 0 for c in counter):
            return True
        for present_i, present in enumerate(presents):
            if counter[present_i] == 0:
                continue
            for rf_present in rot_flips[present_i]:
                for y in range(len(tree) - len(rf_present) + 1):
                    for x in range(len(tree[0]) - len(rf_present[0]) + 1):
                        new_tree = blit(tree, rf_present, x, y)
                        if new_tree is None:
                            continue
                        new_counter = list(counter)
                        new_counter[present_i] -= 1
                        if can_fit(new_tree, tuple(new_counter)):
                            print('fit')
                            return True
        print('bottom')
        return False

    total = 0
    for tree_i, (width, height, counter) in enumerate(trees):
        print(tree_i / len(trees))
        total += can_fit(tuple(
            (False,) * width
            for _ in range(height)),
            counter)
    print(total)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
