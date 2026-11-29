from __future__ import annotations
from collections import defaultdict
import dataclasses
import os
from re import M
from typing import DefaultDict, Optional


@dataclasses.dataclass(frozen=True)
class Pos:
    facing_left_right: bool
    row: int
    col: int

    def __repr__(self) -> str:
        return f"({'T' if self.facing_left_right else 'F'}, {self.row}, {self.col})"

    def in_bounds(self, max_row: int, max_col: int) -> bool:
        return (0 <= self.row < max_row
                and 0 <= self.col < max_col)

    # def next_poses(self, max_row: int, max_col: int) -> list[Pos]:
    #     return [
    #         next_pos
    #         for (delta_row, delta_col) in ([
    #             (0, -3),
    #             (0, -2),
    #             (0, -1),
    #             (0, 1),
    #             (0, 2),
    #             (0, 3),
    #         ] if self.facing_left_right else [
    #             (-3, 0),
    #             (-2, 0),
    #             (-1, 0),
    #             (1, 0),
    #             (2, 0),
    #             (3, 0),
    #         ]) if ((next_pos := Pos(
    #             not self.facing_left_right,
    #             self.row+delta_row,
    #             self.col+delta_col)).in_bounds(max_row, max_col)
    #         )
    #     ]

    def moved(self, delta: int) -> Pos:
        assert -10 <= delta <= 10
        return Pos(
            not self.facing_left_right,
            self.row + (0 if self.facing_left_right else delta),
            self.col + (delta if self.facing_left_right else 0))


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[list[int]] = [[int(c) for c in line]
                                  for line in f.read().splitlines()]

    print_lines(lines)
    move_cost: dict[Pos, int] = {
        Pos(facing_left_right, row, col): lines[row][col]
        for facing_left_right in [False, True]
        for row in range(len(lines))
        for col in range(len(lines[row]))
    }
    total_cost: dict[Pos, int] = {Pos(False, 0, 0): 0, Pos(True, 0, 0): 0}
    old_poses: set[Pos] = {Pos(False, 0, 0), Pos(True, 0, 0)}
    while len(old_poses) != 0:
        print("len(old_poses):", len(old_poses))
        new_poses: set[Pos] = set()
        for cur_pos in old_poses:
            # print()
            for delta in range(-10, 11):
                if abs(delta) < 4:
                    continue
                next_pos = cur_pos.moved(delta)
                if not next_pos.in_bounds(len(lines), len(lines[0])):
                    continue
                new_cost = total_cost[cur_pos] + sum(
                    move_cost[cur_pos.moved(d)]
                    for d in (
                        range(1, delta+1) if delta > 0 else range(delta, 0)))
                # print(next_pos, new_cost)
                # new_cost = move_cost[next_pos] + total_cost[cur_pos]
                if next_pos in total_cost and new_cost >= total_cost[next_pos]:
                    continue
                total_cost[next_pos] = new_cost
                new_poses.add(next_pos)
        old_poses = new_poses

    end_up_down = Pos(False, len(lines)-1, len(lines[0])-1)
    end_left_right = Pos(True, len(lines)-1, len(lines[0])-1)
    print("total_cost[end_up_down]:", total_cost[end_up_down])
    print("total_cost[end_left_right]:", total_cost[end_left_right])
    print("min cost:", min(total_cost[end_up_down], total_cost[end_left_right]))


if __name__ == '__main__':
    import sys
    print(sys.version)

    main()
