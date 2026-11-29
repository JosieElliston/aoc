from __future__ import annotations
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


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

    visited = [[False for _ in line] for line in lines]
    visited[guard_row][guard_col] = True

    while True:
        print(guard_dir, guard_row, guard_col)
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
    print(sum(sum(line) for line in visited))

if __name__ == '__main__':
    main()
