import functools
import os
from copy import deepcopy

Rocks = tuple[tuple[str, ...], ...]



def tilt_north(rocks: Rocks):
    new_rocks = [list(line) for line in rocks]
    for row0 in range(len(new_rocks)):
        for col0 in range(len(new_rocks[row0])):
            if new_rocks[row0][col0] != 'O':
                continue
            row = row0
            while row >= 1 and new_rocks[row-1][col0] == '.':
                new_rocks[row][col0] = '.'
                new_rocks[row-1][col0] = 'O'
                row -= 1
    return tuple(tuple(line) for line in new_rocks)


def tilt_south(rocks: Rocks):
    rocks = tuple(reversed(rocks))
    rocks = tilt_north(rocks)
    rocks = tuple(reversed(rocks))
    return rocks


def tilt_west(rocks: Rocks):
    new_rocks = [list(line) for line in rocks]
    for col0 in range(len(new_rocks[0])):
        for row0 in range(len(new_rocks)):
            if new_rocks[row0][col0] != 'O':
                continue
            col = col0
            while col >= 1 and new_rocks[row0][col-1] == '.':
                new_rocks[row0][col] = '.'
                new_rocks[row0][col-1] = 'O'
                col -= 1
    return tuple(tuple(line) for line in new_rocks)


def tilt_east(rocks: tuple[tuple[str, ...], ...]) -> tuple[tuple[str, ...], ...]:
    rocks = tuple(tuple(rocks[row][len(rocks[0])-col-1]
                        for col in range(len(rocks[0]))) for row in range(len(rocks)))
    rocks = tilt_west(rocks)
    rocks = tuple(tuple(rocks[row][len(rocks[0])-col-1]
                        for col in range(len(rocks[0]))) for row in range(len(rocks)))
    return rocks


# @functools.cache
def cycle(rocks: Rocks):
    rocks = tilt_north(rocks)
    rocks = tilt_west(rocks)
    rocks = tilt_south(rocks)
    rocks = tilt_east(rocks)
    return rocks


@functools.cache
def cycle_n(rocks: Rocks, n: int) -> Rocks:
    assert n > 0
    if n == 1:
        rocks = cycle(rocks)
        return rocks
    else:
        m = n//2
        rocks = cycle_n(rocks, m)
        rocks = cycle_n(rocks, n-m)
        return rocks

def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        rocks: Rocks = tuple(tuple(line) for line in f.read().splitlines())

    print()
    print('\n'.join(''.join(line) for line in rocks))
    rocks = cycle_n(rocks, 1000000000)

    print()
    print('\n'.join(''.join(line) for line in rocks))
    print()

    s = 0
    for row0 in range(len(rocks)):
        # print(''.join(rocks[row0]))
        # print(len(rocks)-row0, len(rocks[row0]) - rocks[row0].count('.'))
        # print()
        s += (len(rocks)-row0) * (rocks[row0].count('O'))
    print(s)

main()