from __future__ import annotations
from dataclasses import dataclass
import os
import timeit

# scalene ./22/pt1.py


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@dataclass
class Brick:
    x_lo: int
    y_lo: int
    z_lo: int
    x_hi: int
    y_hi: int
    z_hi: int

    def __post_init__(self) -> None:
        assert 2 <= sum([
            self.x_lo == self.x_hi,
            self.y_lo == self.y_hi,
            self.z_lo == self.z_hi,
        ])
        assert all([
            self.x_lo <= self.x_hi,
            self.y_lo <= self.y_hi,
            self.z_lo <= self.z_hi,
        ])
        assert self.z_lo >= 1

    def __repr__(self) -> str:
        return f'{self.x_lo},{self.y_lo},{self.z_lo}~{self.x_hi},{self.y_hi},{self.z_hi}'

    def supported_by(self, other: Brick) -> bool:
        if self.z_lo != other.z_hi+1:
            return False
        return (
            other.x_lo <= self.x_lo <= other.x_hi or
            other.x_lo <= self.x_hi <= other.x_hi or
            self.x_lo <= other.x_lo <= self.x_hi or
            self.x_lo <= other.x_hi <= self.x_hi
        ) and (
            other.y_lo <= self.y_lo <= other.y_hi or
            other.y_lo <= self.y_hi <= other.y_hi or
            self.y_lo <= other.y_lo <= self.y_hi or
            self.y_lo <= other.y_hi <= self.y_hi
        )

    def supported_by_any(self, bricks: list[Brick]) -> bool:
        for other in bricks:
            if self == other:
                continue
            # if not brick.z_lo > other.z_hi:
            #     continue
            if self.supported_by(other):
                return False
        return True


def ticked(bricks: list[Brick]) -> list[Brick]:
    new_bricks: list[Brick] = list()
    for brick in bricks:
        if brick.z_lo > 1 and brick.supported_by_any(bricks):
            new_bricks.append(Brick(
                brick.x_lo,
                brick.y_lo,
                brick.z_lo-1,
                brick.x_hi,
                brick.y_hi,
                brick.z_hi-1,
            ))
            # TODO: maybe just return early
        else:
            new_bricks.append(brick)
    return new_bricks


def tick_until_settled(bricks: list[Brick]) -> None:
    while True:
        changed = False
        for brick in bricks:
            if brick.z_lo > 1 and brick.supported_by_any(bricks):
                changed = True
                brick.z_lo -= 1
                brick.z_hi -= 1
        if not changed:
            return


def safe_to_disintegrate(bricks: list[Brick], brick: Brick) -> bool:
    without = [b for b in bricks if b != brick]
    return without == ticked(without)


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        bricks: list[Brick] = list()
        for line in f.read().splitlines()[:200]:
            lo_str, hi_str = line.split('~')
            lo_l = [int(c) for c in lo_str.split(',')]
            hi_l = [int(c) for c in hi_str.split(',')]
            bricks.append(Brick(*(lo_l+hi_l)))

    # print(bricks)
    bricks.sort(key=lambda brick: brick.z_lo)
    # assert max(brick.z_lo for brick in bricks) == bricks[0].z_lo

    start = timeit.default_timer()
    # while True:
    #     new_bricks = ticked(bricks)
    #     assert len(new_bricks) == len(bricks)
    #     if new_bricks == bricks:
    #         assert ticked(new_bricks) == bricks
    #         break
    #     bricks = new_bricks
    tick_until_settled(bricks)
    end = timeit.default_timer()
    print('time:', end-start)
    print(sum(safe_to_disintegrate(bricks, brick) for brick in bricks))


if __name__ == '__main__':
    main()
