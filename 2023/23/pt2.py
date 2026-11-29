from __future__ import annotations
from dataclasses import dataclass
import os
from typing import Optional
import sys
sys.setrecursionlimit(100000)


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))
    print()


Index = tuple[int, int]


def dfs(
        is_wall: list[list[bool]],
        prev_moves: set[Index],
        pos: Index) -> Optional[int]:
    if pos[0] == len(is_wall) - 1:
        return 0

    ret = max([
        c+1 for move in [
            (pos[0]-1, pos[1]),
            (pos[0]+1, pos[1]),
            (pos[0], pos[1]-1),
            (pos[0], pos[1]+1)]
        if (
            not is_wall[move[0]][move[1]] and
            move not in prev_moves and
            (c := dfs(is_wall, prev_moves | {move}, move)) is not None)], # TODO: shouldn't it be prev_moves | {move}? why is this correct?
        default=None)

    return ret


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        is_wall: list[list[bool]] = [
            [c == '#' for c in line]
            for line in f.read().splitlines()]

    # print_lines(lines)

    # dead end culling (which is already accounted for by the problem)
    # while True:
    #     changed = False
    #     for row in range(1, len(lines)-1):
    #         for col in range(1, len(lines[0])-1):
    #             s: int = (
    #                 (lines[row-1][col] == '#') +
    #                 (lines[row+1][col] == '#') +
    #                 (lines[row][col-1] == '#') +
    #                 (lines[row][col+1] == '#')
    #             )
    #             assert lines[row][col] == '#' or s != 4
    #             if lines[row][col] != '#' and s == 3:
    #                 changed = True
    #                 lines[row][col] = '#'
    #     if not changed:
    #         break
    # print_lines(lines)

    # print(sum(sum(not c for c in line) for line in is_wall))
    print(dfs(is_wall, {(-1, 1)}, (0, 1)))


if __name__ == '__main__':
    main()
