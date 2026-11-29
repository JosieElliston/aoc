from __future__ import annotations
import os
import timeit
from typing import Any, Callable, Optional
start = timeit.default_timer()


def get_region(lines: list[str], row0: int, col0: int) -> set[tuple[int, int]]:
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


def index_predicate(l: list[Any], f: Callable) -> Optional[int]:
    for i, v in enumerate(l):
        if f(v):
            return i
    return None


def score_region(region: set[tuple[int, int]]) -> int:
    perimeter: set[tuple[float, float]] = set()
    for row, col in region:
        for new_row, new_col in [
            (row-1, col),
            (row+1, col),
            (row, col-1),
            (row, col+1),
        ]:
            if (new_row, new_col) not in region:
                perimeter.add(((new_row+row+row+row)/4,
                               (new_col+col+col+col)/4))
    connected_components: list[set[tuple[float, float]]] = [
        {pos} for pos in perimeter]
    for row, col in perimeter:
        if int(row) == row:
            assert int(col) != col
            if (row+1, col) in perimeter:
                cc_0_index = index_predicate(
                    connected_components,
                    lambda cc: (row, col) in cc)
                assert cc_0_index is not None
                cc_1_index = index_predicate(
                    connected_components,
                    lambda cc: (row+1, col) in cc)
                assert cc_1_index is not None
                if cc_0_index != cc_1_index:
                    connected_components[cc_0_index].update(
                        connected_components[cc_1_index])
                    del connected_components[cc_1_index]
        elif int(col) == col:
            assert int(row) != row
            if (row, col+1) in perimeter:
                cc_0_index = index_predicate(
                    connected_components,
                    lambda cc: (row, col) in cc)
                assert cc_0_index is not None
                cc_1_index = index_predicate(
                    connected_components,
                    lambda cc: (row, col+1) in cc)
                assert cc_1_index is not None
                if cc_0_index != cc_1_index:
                    connected_components[cc_0_index].update(
                        connected_components[cc_1_index])
                    del connected_components[cc_1_index]
        else:
            raise ValueError

    # print()
    # print()
    # print('perimeter:')
    # for row, col in perimeter:
    #     print(f'{row}, {col}')

    # print()
    # print('connected_components:')
    # for cc in connected_components:
    #     for row, col in cc:
    #         print(f'{row}, {col}')
    #     print()
    return len(connected_components) * len(region)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().splitlines()

    regions: list[set[tuple[int, int]]] = list()
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if not any((row, col) in region for region in regions):
                regions.append(get_region(lines, row, col))
    assert (sum(len(region) for region in regions) ==
            sum(len(line) for line in lines))
    print(sum(score_region(region) for region in regions))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
