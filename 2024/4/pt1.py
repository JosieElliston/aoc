from __future__ import annotations
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def in_range(i: int) -> bool:
    return 0 <= i < len(lines)


def in_range_pos(row: int, col: int) -> bool:
    return in_range(row) and in_range(col)


def works(c: str, row: int, col: int) -> bool:
    return in_range_pos(row, col) and lines[row][col] == c


def check_pos(word, row, col) -> int:
    return sum([
        all(works(word[i], row-i, col-i)
            for i in range(len(word))),
        all(works(word[i], row-i, col)
            for i in range(len(word))),
        all(works(word[i], row-i, col+i)
            for i in range(len(word))),

        all(works(word[i], row, col-i)
            for i in range(len(word))),
        # all(works(word[i], row, col)
        #     for i in range(len(word))),
        all(works(word[i], row, col+i)
            for i in range(len(word))),

        all(works(word[i], row+i, col-i)
            for i in range(len(word))),
        all(works(word[i], row+i, col)
            for i in range(len(word))),
        all(works(word[i], row+i, col+i)
            for i in range(len(word))),
    ])


with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    # lines: list[list[int]] = [[int(c) for c in line]
    #                           for line in f.read().splitlines()]
    lines = f.read().splitlines()


def main() -> None:

    assert len(lines) == len(lines[0])
    word = 'XMAS'
    ret = 0
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            ret += check_pos(word, row, col)
            # ret += check_pos(lines, str(reversed(word)), row, col)
    print(ret)
    # print_lines(lines)


if __name__ == '__main__':
    main()
