from __future__ import annotations
from copy import deepcopy
import os
import timeit
start = timeit.default_timer()


def print_lines(lines: list[list[str]], robot_row: int, robot_col: int) -> None:
    lines = deepcopy(lines)
    lines[robot_row][robot_col] = '@'
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def try_push(lines: list[list[str]], row: int, col: int, move: str) -> bool:
    # returns whether the push was successful

    assert lines[row][col] == 'O'

    if move == '>':
        new_row, new_col = (row+0, col+1)
    elif move == 'v':
        new_row, new_col = (row+1, col+0)
    elif move == '<':
        new_row, new_col = (row+0, col-1)
    elif move == '^':
        new_row, new_col = (row-1, col+0)
    else:
        raise ValueError

    if lines[new_row][new_col] == '#':
        return False

    if lines[new_row][new_col] == '.':
        lines[new_row][new_col] = 'O'
        lines[row][col] = '.'
        return True

    assert lines[new_row][new_col] == 'O'

    if try_push(lines, new_row, new_col, move):
        assert lines[new_row][new_col] == '.'
        lines[new_row][new_col] = 'O'
        lines[row][col] = '.'
        return True

    return False


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines, moves = f.read().split('\n\n')
        lines = [list(line) for line in lines.splitlines()]
        moves = ''.join(moves.splitlines())

    for row, line in enumerate(lines):
        for col, c in enumerate(line):
            if c == '@':
                lines[row][col] = '.'
                robot_row = row
                robot_col = col
    del row
    del line
    del col
    del c

    print_lines(lines, robot_row, robot_col)
    for move in moves:
        assert lines[robot_row][robot_col] == '.'
        
        if move == '>':
            new_row, new_col = (robot_row+0, robot_col+1)
        elif move == 'v':
            new_row, new_col = (robot_row+1, robot_col+0)
        elif move == '<':
            new_row, new_col = (robot_row+0, robot_col-1)
        elif move == '^':
            new_row, new_col = (robot_row-1, robot_col+0)
        else:
            raise ValueError
        
        if lines[new_row][new_col] != '#':
            if lines[new_row][new_col] == 'O':
                _ = try_push(lines, new_row, new_col, move)

            if lines[new_row][new_col] == '.':
                robot_row = new_row
                robot_col = new_col
        # print()
        # print('move:', move)
        # print_lines(lines, robot_row, robot_col)
    del move
    
    ret = 0
    for row, line in enumerate(lines):
        for col, c in enumerate(line):
            if c == 'O':
                ret += row*100 + col
    del row
    del line
    del col
    del c
    print(ret)

if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
