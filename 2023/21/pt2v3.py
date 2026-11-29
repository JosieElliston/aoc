from __future__ import annotations
import functools
from math import log2
import timeit
import os
from typing import Final
from bidict import bidict

# python3 -m scalene 21/pt2v3.py

GREEN = '\033[32m'
RED = '\033[31m'
RESET = '\033[39m'


Grid = tuple[tuple[bool, ...], ...]
Grid_Id = int
Grid_Id_Grid = tuple[tuple[Grid_Id, ...], ...]


def print_lines(lines):
    print('\n'.join(' '.join(str(c).zfill(3) for c in line) for line in lines))


def split(grid_ids: Grid_Id_Grid) -> tuple[Grid_Id_Grid, Grid_Id_Grid, Grid_Id_Grid, Grid_Id_Grid]:
    # top_left, top_right, bot_left, bot_right
    assert 2 <= len(grid_ids)
    assert len(grid_ids) == len(grid_ids[0])
    assert len(grid_ids) & (len(grid_ids)-1) == 0  # assert len is power of 2
    split_row = len(grid_ids) // 2
    split_col = len(grid_ids[0]) // 2
    top_left = tuple(grid_ids[row][:split_col]
                     for row in range(split_row))
    top_right = tuple(grid_ids[row][split_col:]
                      for row in range(split_row))
    bot_left = tuple(grid_ids[row][:split_col]
                     for row in range(split_row, len(grid_ids)))
    bot_right = tuple(grid_ids[row][split_col:]
                      for row in range(split_row, len(grid_ids)))
    assert len(top_left) == len(top_right)
    assert len(top_left) == len(bot_left)
    assert len(top_left) == len(bot_right)
    assert len(top_left[0]) == len(top_right[0])
    assert len(top_left[0]) == len(bot_left[0])
    assert len(top_left[0]) == len(bot_right[0])
    return top_left, top_right, bot_left, bot_right


def join(
        top_left: Grid_Id_Grid,
        top_right: Grid_Id_Grid,
        bot_left: Grid_Id_Grid,
        bot_right: Grid_Id_Grid) -> Grid_Id_Grid:
    assert len(top_left) == len(top_right)
    assert len(top_left) == len(bot_left)
    assert len(top_left) == len(bot_right)
    assert len(top_left[0]) == len(top_right[0])
    assert len(top_left[0]) == len(bot_left[0])
    assert len(top_left[0]) == len(bot_right[0])
    len_row = len(top_left)
    # len_col = len(top_left[0])
    # ret = tuple((
    #     tuple(
    #         (top_left[row][col]
    #             if col < len_col else
    #          top_right[row][col-len_col])
    #         for col in range(2*len_col))
    #     if row < len(bot_left) else
    #     tuple(
    #         (bot_left[row-len_row][col]
    #             if col < len_col else
    #          bot_right[row-len_row][col-len_col])
    #         for col in range(2*len_col)))
    #     for row in range(2*len_row))
    ret = tuple(
        (top_left[row] + top_right[row]
         if row < len(bot_left) else
         bot_left[row-len_row] + bot_right[row-len_row])
        for row in range(2*len_row))
    # assert split(ret) == (top_left, top_right, bot_left, bot_right)
    return ret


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


grid_lookup: bidict[Grid, Grid_Id] = bidict({
    tuple(tuple(False for _ in line) for line in initial_grid): 0,
    initial_grid: 1,
})


# @functools.cache
def stepped_once_base(
        grid_id: Grid_Id,
        up_id: Grid_Id,
        down_id: Grid_Id,
        left_id: Grid_Id,
        right_id: Grid_Id) -> Grid_Id:

    grid = grid_lookup.inv[grid_id]
    up = grid_lookup.inv[up_id]
    down = grid_lookup.inv[down_id]
    left = grid_lookup.inv[left_id]
    right = grid_lookup.inv[right_id]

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

    new_grid_tup: Grid = tuple(tuple(line) for line in new_grid)
    if new_grid_tup not in grid_lookup:
        grid_lookup[new_grid_tup] = len(grid_lookup)
    return grid_lookup[new_grid_tup]


@functools.cache
def stepped_once(
        grid_ids: Grid_Id_Grid,
        up_ids: tuple[Grid_Id, ...],
        down_ids: tuple[Grid_Id, ...],
        left_ids: tuple[Grid_Id, ...],
        right_ids: tuple[Grid_Id, ...]) -> Grid_Id_Grid:
    assert 1 <= len(grid_ids)
    assert len(grid_ids) == len(grid_ids[0])
    assert len(grid_ids) & (len(grid_ids)-1) == 0  # assert len is power of 2
    assert len(grid_ids[0]) == len(up_ids)
    assert len(grid_ids[0]) == len(down_ids)
    assert len(grid_ids) == len(left_ids)
    assert len(grid_ids) == len(right_ids)
    if len(grid_ids) == 1:
        return ((stepped_once_base(grid_ids[0][0], up_ids[0], down_ids[0], left_ids[0], right_ids[0]),),)
    else:
        split_row = len(grid_ids) // 2
        split_col = len(grid_ids[0]) // 2
        assert split_row == split_col
        top_left, top_right, bot_left, bot_right = split(grid_ids)
        return join(
            stepped_once(
                top_left,
                up_ids[:split_col],
                grid_ids[split_row][:split_col],
                left_ids[:split_row],
                tuple(grid_ids[row][split_col]
                      for row in range(split_row))),
            stepped_once(
                top_right,
                up_ids[split_col:],
                grid_ids[split_row][split_col:],
                tuple(grid_ids[row][split_col-1]
                      for row in range(split_row)),
                right_ids[:split_row]),
            stepped_once(
                bot_left,
                grid_ids[split_row-1][:split_col],
                down_ids[:split_col],
                left_ids[split_row:],
                tuple(grid_ids[row][split_col]
                      for row in range(split_row, len(grid_ids)))),
            stepped_once(
                bot_right,
                grid_ids[split_row-1][split_col:],
                down_ids[split_col:],
                tuple(grid_ids[row][split_col-1]
                      for row in range(split_row, len(grid_ids))),
                right_ids[split_row:]))
        # raise NotImplemented


@functools.cache
def stepped_pow(
        grid_ids: Grid_Id_Grid,
        up_ids: tuple[Grid_Id, ...],
        down_ids: tuple[Grid_Id, ...],
        left_ids: tuple[Grid_Id, ...],
        right_ids: tuple[Grid_Id, ...],
        pow: int) -> Grid_Id_Grid:
    assert len(grid_ids) == len(grid_ids[0])
    assert len(grid_ids[0]) == len(up_ids)
    assert len(grid_ids[0]) == len(down_ids)
    assert len(grid_ids) == len(left_ids)
    assert len(grid_ids) == len(right_ids)
    assert 0 <= pow
    # assert log2(len(grid_ids))+2 <= pow
    # if pow == 0:
    #     return stepped_once(
    #         grid_ids,
    #         up_ids,
    #         down_ids,
    #         left_ids,
    #         right_ids)
    # else:
    raise NotImplemented


def stepped_n(
        grid_ids: Grid_Id_Grid,
        up_ids: tuple[Grid_Id, ...],
        down_ids: tuple[Grid_Id, ...],
        left_ids: tuple[Grid_Id, ...],
        right_ids: tuple[Grid_Id, ...],
        n: int) -> Grid_Id_Grid:
    for _ in range(n):
        grid_ids = stepped_once(
            grid_ids,
            up_ids,
            down_ids,
            left_ids,
            right_ids)
    return grid_ids
    # if n == 0:
    #     return grid_ids
    # bits = []
    # # get the binary expansion, and pad sufficiently
    # while n > 0:
    #     bits.append(n & 1)
    #     n = n >> 1
    #     node = new_centered(node)

    # # apply the successor rule
    # for k, bit in enumerate(reversed(bits)):
    #     j = len(bits) - k - 1
    #     if bit:
    #         node = stepped_pow(node, j)
    #         # node = crop(pad(stepped_pow(node, j)))
    #         print(node)

    # return crop(node)


@functools.cache
def count_plots(grid_ids: Grid_Id_Grid) -> int:
    assert 1 <= len(grid_ids)
    assert len(grid_ids) == len(grid_ids[0])
    if len(grid_ids) == 1:
        return sum(sum(line) for line in grid_lookup.inv[grid_ids[0][0]])
    else:
        return sum(map(count_plots, split(grid_ids)))


# def count_plots_after(step_count: int) -> int:
#     node = Node(0,
#                 initial_grid,
#                 None, None, None, None)
#     node = pad(node)
#     # print(node)
#     # print(count_plots(node))
#     node = stepped_n(node, step_count)
#     # for _ in range(step_count):
#     #     # print(node)
#     #     # print(count_plots(node))
#     #     # print()
#     #     node = crop(pad(stepped_once(node)))
#     print(node)
#     return count_plots(node)


def default_grid_ids_grid(step_count: int) -> Grid_Id_Grid:
    grid_ids_len = 4 + 2 * step_count // len(initial_grid[0])
    grid_ids_len = 1 << (grid_ids_len-1).bit_length()  # next power of 2
    grid_ids: list[list[int]] = [
        [0 for _ in range(grid_ids_len)]
        for _ in range(grid_ids_len)]
    grid_ids[len(grid_ids)//2][len(grid_ids[0])//2] = 1
    return tuple(tuple(line) for line in grid_ids)


def main():
    test_cases = {
        1: 2,
        2: 4,
        3: 6,
        4: 9,
        5: 13,
        6: 16,
        7: 22,
        8: 30,
        9: 41,
        10: 50,
        50: 1594,
        100: 6536,
        500: 167004,
        1000: 668697,
        # 5000: 16733044
    }
    # step_count = 1000 takes 6.75s in pt2.py
    # step_count = 1000 takes 3.22s in pt2v3.py
    for step_count, oracle in test_cases.items():
        start = timeit.default_timer()
        grid_ids = default_grid_ids_grid(step_count)
        empty = tuple(0 for _ in range(len(grid_ids)))
        grid_ids = stepped_n(
            grid_ids,
            empty,
            empty,
            empty,
            empty,
            step_count)
        actual = count_plots(grid_ids)
        end = timeit.default_timer()
        if actual == oracle:
            print(GREEN + 'test passed' + RESET)
        else:
            print(RED + 'test failed' + RESET)
        print(f'step_count: {step_count}')
        print(f'oracle: {oracle}')
        print(f'actual: {actual}')
        print(f'time: {end-start}')
        print(f'time per step: {(end-start) / step_count}')
        # print_lines(grid_ids)
        print()
    # print(count_plots_after(26501365))


if __name__ == "__main__":
    main()
