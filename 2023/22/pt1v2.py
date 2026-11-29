from __future__ import annotations
from dataclasses import dataclass
import os
import timeit


# scalene ./22/pt1v2.py
# 195 low


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@dataclass(frozen=True)
class BrickXY:
    name: int
    x_lo: int
    y_lo: int
    x_hi: int
    y_hi: int

    def __post_init__(self) -> None:
        assert 1 <= sum([
            self.x_lo == self.x_hi,
            self.y_lo == self.y_hi,
        ])
        assert all([
            self.x_lo <= self.x_hi,
            self.y_lo <= self.y_hi,
        ])

    def __repr__(self) -> str:
        return f'({self.x_lo},{self.y_lo}~{self.x_hi},{self.y_hi})'

    def __hash__(self) -> int:
        return self.name

    def overlaps(self, other: BrickXY) -> bool:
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

    # def supported_by_any(self, bricks: list[Brick]) -> bool:
    #     for other in bricks:
    #         if self == other:
    #             continue
    #         # if not brick.z_lo > other.z_hi:
    #         #     continue
    #         if self.supported_by(other):
    #             return False
    #     return True


@dataclass
class BrickZ:
    name: int
    z_lo: int
    z_hi: int

    def __post_init__(self) -> None:
        assert 1 <= self.z_lo <= self.z_hi

    def __repr__(self) -> str:
        return f'({self.z_lo}~{self.z_hi})'


# def ticked(bricks: list[Brick]) -> list[Brick]:
#     new_bricks: list[Brick] = list()
#     for brick in bricks:
#         if brick.z_lo > 1 and brick.supported_by_any(bricks):
#             new_bricks.append(Brick(
#                 brick.x_lo,
#                 brick.y_lo,
#                 brick.z_lo-1,
#                 brick.x_hi,
#                 brick.y_hi,
#                 brick.z_hi-1,
#             ))
#             # TODO: maybe just return early
#         else:
#             new_bricks.append(brick)
#     return new_bricks

# def overlaps(brick_xys: tuple[BrickXY], brick_xy: BrickXY) -> tuple[BrickXY]


def tick(
        possible_supports: dict[BrickXY, tuple[BrickXY, ...]],
        bricks: dict[BrickXY, BrickZ]) -> bool:
    changed = False
    for brick_xy, brick_z in bricks.items():
        if brick_z.z_lo == 1:
            continue
        other_max_z_hi = max([
            bricks[other_xy].z_hi
            for other_xy in possible_supports[brick_xy]],
            default=0)
        assert brick_z.z_lo > other_max_z_hi
        down = brick_z.z_lo - other_max_z_hi - 1
        assert down >= 0
        if down > 0:
            changed = True
            brick_z.z_lo -= down
            brick_z.z_hi -= down
    return changed


# def can_fall(
#         possible_supports: dict[BrickXY, tuple[BrickXY, ...]],
#         bricks: dict[BrickXY, BrickZ]) -> bool:
#     for brick_xy, brick_z in bricks.items():
#         if brick_z.z_lo == 1:
#             continue
#         other_max_z_hi = max([
#             bricks[other_xy].z_hi
#             for other_xy in possible_supports[brick_xy]],
#             default=0)
#         assert brick_z.z_lo > other_max_z_hi
#         down = brick_z.z_lo - other_max_z_hi - 1
#         assert down >= 0
#         if down > 0:
#             return True
#     return False


def can_fall_without(
        possible_supports: dict[BrickXY, tuple[BrickXY, ...]],
        bricks: dict[BrickXY, BrickZ],
        brick_xy: BrickXY) -> bool:
    # possible_supports_without = {
    #     b_xy: tuple(
    #         possible_support
    #         for possible_support in possible_supports
    #         if possible_support != brick_xy)
    #     for b_xy, possible_supports in possible_supports.items()
    #     if b_xy != brick_xy}
    # bricks_without = {
    #     b_xy: b_z
    #     for b_xy, b_z in bricks.items()
    #     if b_xy != brick_xy}
    # # bricks_without_copy = deepcopy(bricks_without)
    # return not can_fall(possible_supports_without, bricks_without)

    # return len(list(filter(
    #     lambda other_xy: bricks[brick_xy].z_lo > bricks[other_xy].z_hi,
    #     possible_supports[brick_xy]))) == 0

    # # look for other that is supported by brick
    # brick_z = bricks[brick_xy]

    for b_xy, b_z in bricks.items():
        if b_xy == brick_xy:
            continue
        if b_z.z_lo == 1:
            continue
        if not b_xy.overlaps(brick_xy):
            continue
        # if brick_xy not in possible_supports[b_xy]:
        #     continue
        other_max_z_hi = max([
            bricks[other_xy].z_hi
            for other_xy in possible_supports[b_xy]
            if other_xy != brick_xy],
            default=0)
        assert b_z.z_lo > other_max_z_hi
        down = b_z.z_lo - other_max_z_hi - 1
        assert down >= 0
        if down > 0:
            return True
    return False


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        bricks: dict[BrickXY, BrickZ] = dict()
        for i, line in enumerate(f.read().splitlines()):
            lo_str, hi_str = line.split('~')
            x_lo, y_lo, z_lo = [int(c) for c in lo_str.split(',')]
            x_hi, y_hi, z_hi = [int(c) for c in hi_str.split(',')]
            # bricks.append((
            #     BrickXY(x_lo, y_lo, x_hi, y_hi),
            #     BrickZ(z_lo, z_hi)))
            assert bricks.get(BrickXY(i, x_lo, y_lo, x_hi, y_hi)) is None
            bricks[BrickXY(i, x_lo, y_lo, x_hi, y_hi)] = BrickZ(i, z_lo, z_hi)
    # print('bricks:', bricks)
    # print(bricks)
    # bricks.sort(key=lambda brick: brick.z_lo)
    # assert max(brick.z_lo for brick in bricks) == bricks[0].z_lo

    # for brick to possibly be supported by other
    # brick_xy must overlap with other_xy
    # and brick_z.z_lo > other_z.z_hi
    possible_supports: dict[BrickXY, tuple[BrickXY, ...]] = {
        brick_xy: tuple(
            b[0] for b in sorted(
                filter(
                    lambda tup: (
                        brick_xy.overlaps(tup[0])
                        and brick_z.z_lo > tup[1].z_hi),
                    bricks.items()),
                key=lambda b: b[1].z_lo))
        for brick_xy, brick_z in bricks.items()}
    # print('possible_supports:', possible_supports)

    start = timeit.default_timer()
    while tick(possible_supports, bricks):
        pass
    end = timeit.default_timer()
    print('tick_until_settled time:', end-start)
    # print('settled:', bricks)

    start = timeit.default_timer()
    s = sum(
        not can_fall_without(possible_supports, bricks, brick_xy)
        for brick_xy in bricks)
    end = timeit.default_timer()
    print('count time:', end-start)

    # print('safe bricks:', list(filter(
    #     lambda tup: safe_to_disintegrate(
    #         possible_supports, bricks, tup[0]),
    #     bricks.items())))

    print('count:', s)


if __name__ == '__main__':
    main()
