from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def score(lines: list[list[int]], row: int, col: int) -> int:
    assert lines[row][col] == 0
    border: set[tuple[int, int]] = {(row, col)}
    for height in range(1, 10):
        new_border = set()
        for pos in border:
            for new_pos in [
                (pos[0]-1, pos[1]),
                (pos[0]+1, pos[1]),
                (pos[0], pos[1]-1),
                (pos[0], pos[1]+1),
            ]:
                if not 0 <= new_pos[0] < len(lines):
                    continue
                if not 0 <= new_pos[1] < len(lines[0]):
                    continue
                if lines[new_pos[0]][new_pos[1]] == height:
                    new_border.add(new_pos)
        border = new_border
    return len(border)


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
