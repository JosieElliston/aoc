from __future__ import annotations
from dataclasses import dataclass
import itertools
import os
from typing import Optional


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@dataclass(frozen=True)
class Stone:
    x: int
    y: int
    z: int
    x_vel: int
    y_vel: int
    z_vel: int

    def __repr__(self) -> str:
        # return f'({self.x}, {self.y}, {self.z} @ {self.x_vel}, {self.y_vel}, {self.z_vel})'
        return f'({self.x}, {self.y} @ {self.x_vel}, {self.y_vel})'


# def intersection(p1: Stone, p2: Stone) -> Optional[tuple[float, tuple[float, float]]]:
def intersection(p1: Stone, p2: Stone) -> Optional[tuple[float, float]]:
    # ax+c = bx+d
    a = p1.y_vel / p1.x_vel
    b = p2.y_vel / p2.x_vel
    if a == b:
        return None
    c = p1.y - p1.x * p1.y_vel / p1.x_vel
    d = p2.y - p2.x * p2.y_vel / p2.x_vel
    pos = (d-c)/(a-b), a * (d-c)/(a-b) + c
    t1 = ((d-c)/(a-b) - p1.x) / p1.x_vel
    t2 = ((d-c)/(a-b) - p2.x) / p2.x_vel
    if t1 < 0 or t2 < 0:
        return None

    # print(p1, p2, pos, t1, t2, in_bounds(7, 27, pos))
    return pos


def in_bounds(lo: float, hi: float, p: Optional[tuple[float, float]]) -> bool:
    if p is None:
        return False
    x, y = p
    return (
        lo <= x <= hi and
        lo <= y <= hi
    )


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        stones: list[Stone] = list()
        for line in f.read().splitlines():
            pos_str, vel_str = line.split(' @ ')
            pos_l = [
                int(c)
                for c in pos_str.split(', ')]
            vel_l = [
                int(c)
                for c in vel_str.split(', ')
                if c != '']
            assert len(pos_l) == 3
            assert len(vel_l) == 3
            stones.append(Stone(*pos_l, *vel_l))

    lo = 200000000000000
    hi = 400000000000000
    # lo = 7
    # hi = 27

    # event_times: list[tuple[Stone, Stone, float]] = list()
    # for stone1, stone2 in itertools.combinations(stones, r=2):
    #     inter = intersection(stone1, stone2)
    #     if inter is None:
    #         continue
    #     t, pos = inter
    #     if not in_bounds(lo, hi, pos):
    #         continue
    #     event_times.append((stone1, stone2, t))

    # crossed: set[Stone] = set()
    s = 0
    for stone1, stone2 in itertools.combinations(stones, r=2):
        # if stone1 in crossed:
        #     continue
        # if stone2 in crossed:
        #     continue
        if in_bounds(lo, hi, intersection(stone1, stone2)):
            # crossed.add(stone1)
            # crossed.add(stone2)
            s += 1

    print(s)


if __name__ == '__main__':
    main()
