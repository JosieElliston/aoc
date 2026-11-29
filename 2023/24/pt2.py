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
        return f'({self.x}, {self.y}, {self.z} @ {self.x_vel}, {self.y_vel}, {self.z_vel})'

    def at(self, t: int) -> Stone:
        assert t >= 0
        return Stone(
            self.x + self.x_vel*t,
            self.y + self.y_vel*t,
            self.z + self.z_vel*t,
            self.x_vel,
            self.y_vel,
            self.z_vel)

    def collide_time(self, other: Stone) -> Optional[int]:
        # assert self.x_vel != other.x_vel
        # assert self.y_vel != other.y_vel
        # assert self.z_vel != other.z_vel
        # this isn't correct for collides, but
        if self.x_vel == other.x_vel:
            t_x = None
        else:
            t_xf = -(self.x - other.x) / (self.x_vel - other.x_vel)
            if t_xf < 0:
                return None
            t_x = int(t_xf)
            if t_x != t_xf:
                return None

        if self.y_vel == other.y_vel:
            t_y = None
        else:
            t_yf = -(self.y - other.y) // (self.y_vel - other.y_vel)
            if t_yf < 0:
                return None
            t_y = int(t_yf)
            if t_y != t_yf:
                return None

        if self.z_vel == other.z_vel:
            t_z = None
        else:
            t_zf = -(self.z - other.z) // (self.z_vel - other.z_vel)
            if t_zf < 0:
                return None
            t_z = int(t_zf)
            if t_z != t_zf:
                return None

        s = {t_x, t_y, t_z, None} - {None}
        if len(s) == 1:
            ret = s.pop()
            print('set contents:', ret)
            return ret
        else:
            return None

    def collides(self, other: Stone) -> bool:
        ret = self.collide_time(other)
        return ret is not None

    def collides_all(self, stones: list[Stone]) -> bool:
        return all(
            self.collides(stone)
            for stone in stones)


# def intersection(p1: Stone, p2: Stone) -> Optional[tuple[float, tuple[float, float]]]:
# def intersection(p1: Stone, p2: Stone) -> Optional[tuple[float, float]]:
#     # ax+c = bx+d
#     a = p1.y_vel / p1.x_vel
#     b = p2.y_vel / p2.x_vel
#     if a == b:
#         return None
#     c = p1.y - p1.x * p1.y_vel / p1.x_vel
#     d = p2.y - p2.x * p2.y_vel / p2.x_vel
#     pos = (d-c)/(a-b), a * (d-c)/(a-b) + c
#     t1 = ((d-c)/(a-b) - p1.x) / p1.x_vel
#     t2 = ((d-c)/(a-b) - p2.x) / p2.x_vel
#     if t1 < 0 or t2 < 0:
#         return None

#     # print(p1, p2, pos, t1, t2, in_bounds(7, 27, pos))
#     return pos


# def in_bounds(lo: float, hi: float, p: Optional[tuple[float, float]]) -> bool:
#     if p is None:
#         return False
#     x, y = p
#     return (
#         lo <= x <= hi and
#         lo <= y <= hi
#     )


def main():
    # lo = 200000000000000
    # pos_hi = 400000000000000
    # lo = 7
    # pos_hi = 25
    # vel_hi = 4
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

    # assert Stone(24, 13, 10, -3, 1, 2).collides_all(stones)
    stones = stones[:3]
    # almost correct starting values from v2
    almost_stone = Stone(
        172543224455681, 348373777394784, 148125938782240,
        214, -168, 249)
    pos_delta = 100
    for x in range(almost_stone.x-pos_delta, almost_stone.x+pos_delta):
        print(x)
        for y in range(almost_stone.y-pos_delta, almost_stone.y+pos_delta):
            # print(x, y)
            for z in range(almost_stone.z-pos_delta, almost_stone.z+pos_delta):
                # print('here')
                # for x_vel in range(-vel_hi, vel_hi):
                #     for y_vel in range(-vel_hi, vel_hi):
                #         for z_vel in range(-vel_hi, vel_hi):
                x_vel = almost_stone.x_vel
                y_vel = almost_stone.y_vel
                z_vel = almost_stone.z_vel
                rock = Stone(x, y, z, x_vel, y_vel, z_vel)
                if rock in stones:
                    continue
                if rock.collides_all(stones):
                    print(rock)
                    print('rock sum:', rock.x+rock.y+rock.z)


if __name__ == '__main__':
    main()
