from __future__ import annotations
from collections import namedtuple
import os
import timeit
start = timeit.default_timer()

# Index = namedtuple('Index', ['row: int', 'col: int'])
Index = tuple[int, int]


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def get_region(lines: list[str], row0: int, col0: int) -> set[Index]:
    region: set[tuple[int, int]] = {(row0, col0)}
    border: set[tuple[int, int]] = {(row0, col0)}
    while len(border) != 0:
        new_border: set[tuple[int, int]] = set()
        for row, col in border:
            for new_row, new_col in [
                (row-1, col),
                (row+1, col),
                (row, col-1),
                (row, col+1),
            ]:
                # assert len(set(lines[row][col] for row, col in region)) == 1
                if not 0 <= new_row < len(lines):
                    continue
                if not 0 <= new_col < len(lines[0]):
                    continue
                if (new_row, new_col) in region:
                    continue
                if lines[new_row][new_col] != lines[row0][col0]:
                    continue
                assert lines[new_row][new_col] == lines[row][col]
                new_border.add((new_row, new_col))
                region.add((new_row, new_col))
        border = new_border
    assert len(set(lines[row][col] for row, col in region)) == 1
    return region

def score_region(region: set[Index]) -> int:
    perimeter = 0
    for row, col in region:
        for new_row, new_col in [
            (row-1, col),
            (row+1, col),
            (row, col-1),
            (row, col+1),
        ]:
            if (new_row, new_col) not in region:
                perimeter += 1
    return perimeter * len(region)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().splitlines()

    # print_lines(lines)
    regions: list[set[Index]] = list()
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if not any((row, col) in region for region in regions):
                regions.append(get_region(lines, row, col))
    assert sum(len(region) for region in regions) == sum(len(line) for line in lines)
    print(sum(score_region(region) for region in regions))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
