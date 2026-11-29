from __future__ import annotations
import os


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        lines = f.read().splitlines()
        is_wall: list[list[bool]] = [[c == '#' for c in line]
                                     for line in lines]
        is_here: list[list[bool]] = [[c == 'S' for c in line]
                                     for line in lines]

    for _ in range(64):
        new_here: list[list[bool]] = [[False for _ in line]
                                      for line in is_here]
        for row, line in enumerate(is_here):
            for col, c in enumerate(line):
                if not c:
                    continue
                for (new_row, new_col) in filter(
                    lambda tup: (
                        0 <= tup[0] < len(is_here) and
                        0 <= tup[1] < len(is_here[0])
                    ),
                    [
                        (row-1, col),
                        (row+1, col),
                        (row, col-1),
                        (row, col+1),
                    ]
                ):
                    if is_wall[new_row][new_col]:
                        continue
                    new_here[new_row][new_col] = True
        is_here = new_here

    print(sum(sum(line) for line in is_here))


if __name__ == '__main__':
    main()
