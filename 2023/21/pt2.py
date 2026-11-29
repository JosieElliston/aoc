from __future__ import annotations
import functools
import os
import timeit
from typing import Final
from bidict import bidict
from scoping import scoping


def print_lines(lines):
    print('\n'.join(' '.join(str(c).zfill(3) for c in line) for line in lines))


Grid = tuple[tuple[bool, ...], ...]


def ticked(
        grid: Grid,
        up: Grid,
        down: Grid,
        left: Grid,
        right: Grid) -> Grid:
    # inside
    new_grid: list[list[bool]] = [[False for _ in line]
                                  for line in grid]
    for row, line in enumerate(grid):
        for col, c in enumerate(line):
            if not c:
                continue
            for (new_row, new_col) in filter(
                lambda tup: (
                    0 <= tup[0] < len(grid) and
                    0 <= tup[1] < len(grid[0])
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
                new_grid[new_row][new_col] = True
    # border
    # don't need to check for walls because they're guaranteed not to be on the edges
    for col1 in range(len(initial_grid[0])):
        if up[-1][col1]:
            new_grid[0][col1] = True
        if down[0][col1]:
            new_grid[-1][col1] = True
    for row1 in range(len(initial_grid)):
        if left[row1][-1]:
            new_grid[row1][0] = True
        if right[row1][0]:
            new_grid[row1][-1] = True

    return tuple(tuple(line) for line in new_grid)


# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    # lines: list[list[int]] = [[int(c) for c in line]
    #                           for line in f.read().splitlines()]
    # lines = f.read().splitlines()
    f_lines_str = f.read().splitlines()
    global is_wall
    global initial_grid
    is_wall: Final[Grid] = tuple(tuple(c == '#' for c in line)
                                 for line in f_lines_str)
    initial_grid: Final[Grid] = tuple(tuple(c == 'S' for c in line)
                                      for line in f_lines_str)


grid_ids: bidict[Grid, int] = bidict({
    tuple(tuple(False for _ in line) for line in initial_grid): 0,
    initial_grid: 1,
})
id_count = 2


@functools.cache
def ticked_id(
        grid_id: int,
        up_id: int,
        down_id: int,
        left_id: int,
        right_id: int) -> int:
    # TODO: remove this call and replace it with ticked_inside_id

    new_grid = ticked(
        grid_ids.inv[grid_id],
        grid_ids.inv[up_id],
        grid_ids.inv[down_id],
        grid_ids.inv[left_id],
        grid_ids.inv[right_id],
    )
    if new_grid not in grid_ids:
        global id_count
        grid_ids[new_grid] = id_count
        id_count += 1
    return grid_ids[new_grid]


def count_reachable(
        step_count: int) -> int:
    grids: list[list[int]] = [
        [0 for _ in range(4+2*step_count//len(initial_grid[0]))]
        for _ in range(4+2*step_count//len(initial_grid))]
    grids[len(grids)//2][len(grids[0])//2] = 1
    for _ in range(step_count):
        # print('len(grid_ids):', len(grid_ids))
        # print('ticked_id.cache_info():', ticked_id.cache_info())
        # print_lines(new_grids)
        # print()
        new_grids = [[-1 for _ in line] for line in grids]
        for row, line in enumerate(grids):
            for col, id in enumerate(line):
                if not (
                    1 <= row < len(grids) - 1 and
                    1 <= col < len(grids[0]) - 1
                ):
                    new_grids[row][col] = 0
                    continue
                new_grids[row][col] = ticked_id(
                    id,
                    grids[row-1][col],
                    grids[row+1][col],
                    grids[row][col-1],
                    grids[row][col+1])
        grids = new_grids
    return sum(sum(
        sum(sum(line) for line in grid_ids.inverse[grid_id])
        for grid_id in grids_line) for grids_line in grids)


def main():
    
    # for step_count in range(10):
    #     print(f'{step_count}: {count_reachable(step_count)},')

    test_cases = {
        6: 16,
        10: 50,
        50: 1594,
        100: 6536,
        500: 167004,
        1000: 668697,  # this one took 6.75s
        5000: 16733044
    }
    for step_count, oracle in test_cases.items():
        start = timeit.default_timer()
        actual = count_reachable(step_count)
        if actual == oracle:
            print('test passed', step_count, oracle)
        else:
            print('test failed', step_count, oracle, actual)
        end = timeit.default_timer()
        print('time:', end-start)
        print()
    # print(count_reachable(is_wall, grid, 26501365))


if __name__ == '__main__':
    main()
