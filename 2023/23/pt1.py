from __future__ import annotations
from dataclasses import dataclass
import os
from typing import Optional
import sys
sys.setrecursionlimit(10000)



def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))
    print()


@dataclass(frozen=True)
class Index:
    row: int
    col: int


def dfs(lines: list[list[str]], prev_moves: set[Index], pos: Index) -> Optional[int]:
    if pos.row == len(lines) - 1:
        return 0
    if lines[pos.row][pos.col] == '.':
        moves = [
            Index(row, col)
            for row, col in [
                (pos.row-1, pos.col),
                (pos.row+1, pos.col),
                (pos.row, pos.col-1),
                (pos.row, pos.col+1)]
            if lines[row][col] != '#']
    elif lines[pos.row][pos.col] == '^':
        moves = [Index(pos.row-1, pos.col)]
    elif lines[pos.row][pos.col] == 'v':
        moves = [Index(pos.row+1, pos.col)]
    elif lines[pos.row][pos.col] == '<':
        moves = [Index(pos.row, pos.col-1)]
    elif lines[pos.row][pos.col] == '>':
        moves = [Index(pos.row, pos.col+1)]
    else:
        assert False
    ret = max([
        c+1 for move in moves
        if (
            move not in prev_moves and
            (c := dfs(lines, prev_moves | {move}, move)) is not None)],
        default=None)
    # print(ret)
    return ret


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines: list[list[str]] = [list(line_str)
                                  for line_str in f.read().splitlines()]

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

    print(dfs(lines, set(), Index(0, 1)))


if __name__ == '__main__':
    main()
