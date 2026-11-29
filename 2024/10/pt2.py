from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def score(lines: list[list[int]], row: int, col: int) -> int:
    if lines[row][col] == 9:
        return 1
    ret = 0
    for new_row, new_col in [
        (row-1, col),
        (row+1, col),
        (row, col-1),
        (row, col+1),
    ]:
        if not 0 <= new_row < len(lines):
            continue
        if not 0 <= new_col < len(lines[0]):
            continue
        if lines[new_row][new_col] == lines[row][col]+1:
            ret += score(lines, new_row, new_col)
    return ret


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[list[int]] = [[int(c) for c in line]
                                  for line in f.read().splitlines()]

    print(sum(
        score(lines, row, col)
        for row in range(len(lines))
        for col in range(len(lines[0]))
        if lines[row][col] == 0))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
