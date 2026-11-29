from __future__ import annotations
from copy import deepcopy
import os


def print_lines(lines) -> None:
    print()
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def get_visited(lines: list[list[str]], guard_dir: str, guard_row: int, guard_col: int) -> list[list[bool]]:
    lines = deepcopy(lines)

    visited: list[list[bool]] = [[False for _ in line] for line in lines]
    visited[guard_row][guard_col] = True

    while True:
        # print(guard_dir, guard_row, guard_col)
        if not 0 <= guard_row < len(lines) or not 0 <= guard_col < len(lines[0]):
            break
        if guard_dir == '^':
            if guard_row-1 < 0:
                break
            if lines[guard_row-1][guard_col] == '#':
                guard_dir = '>'
            else:
                guard_row = guard_row-1
        elif guard_dir == '>':
            if guard_col+1 >= len(lines):
                break
            if lines[guard_row][guard_col+1] == '#':
                guard_dir = 'v'
            else:
                guard_col = guard_col+1
        elif guard_dir == 'v':
            if guard_row+1 >= len(lines):
                break
            if lines[guard_row+1][guard_col] == '#':
                guard_dir = '<'
            else:
                guard_row = guard_row+1
        elif guard_dir == '<':
            if guard_col-1 < 0:
                break
            if lines[guard_row][guard_col-1] == '#':
                guard_dir = '^'
            else:
                guard_col = guard_col-1
        else:
            raise ValueError
        visited[guard_row][guard_col] = True
    return visited


def is_cycle(lines: list[list[str]], guard_dir: str, guard_row: int, guard_col: int) -> bool:
    visited: set[tuple[str, int, int]] = {(guard_dir, guard_row, guard_col)}

    while True:
        # print(guard_dir, guard_row, guard_col)
        if not 0 <= guard_row < len(lines) or not 0 <= guard_col < len(lines[0]):
            break
        if guard_dir == '^':
            if guard_row-1 < 0:
                break
            if lines[guard_row-1][guard_col] == '#':
                guard_dir = '>'
            else:
                guard_row = guard_row-1
        elif guard_dir == '>':
            if guard_col+1 >= len(lines):
                break
            if lines[guard_row][guard_col+1] == '#':
                guard_dir = 'v'
            else:
                guard_col = guard_col+1
        elif guard_dir == 'v':
            if guard_row+1 >= len(lines):
                break
            if lines[guard_row+1][guard_col] == '#':
                guard_dir = '<'
            else:
                guard_row = guard_row+1
        elif guard_dir == '<':
            if guard_col-1 < 0:
                break
            if lines[guard_row][guard_col-1] == '#':
                guard_dir = '^'
            else:
                guard_col = guard_col-1
        else:
            raise ValueError
        if (guard_dir, guard_row, guard_col) in visited:
            return True
        visited.add((guard_dir, guard_row, guard_col))
    return False


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = [list(line) for line in f.read().splitlines()]

    print_lines(lines)
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if lines[row][col] == '^':
                guard_row, guard_col = row, col
                lines[row][col] = '.'
    guard_dir = '^'

    visited = get_visited(lines, guard_dir, guard_row, guard_col)
    print('\n'.join(''.join('X' if c else '.' for c in line)
          for line in visited))

    # print(sum(sum(line) for line in visited))
    ret = 0
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if row == guard_row and col == guard_col:
                continue
            if visited[row][col]:
                lines_prime = deepcopy(lines)
                lines_prime[row][col] = '#'
                if is_cycle(lines_prime, guard_dir, guard_row, guard_col):
                    ret += 1
                    # print_lines(lines_prime)
    print(ret)


if __name__ == '__main__':
    main()
