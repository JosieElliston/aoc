from __future__ import annotations
from collections import deque
from dataclasses import dataclass
import os
from tabnanny import check
import timeit


# scalene ./22/pt2.py
# count time: 56.85525433300063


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
    z_lo: int
    z_hi: int

    def __post_init__(self) -> None:
        assert 1 <= self.z_lo <= self.z_hi

    def __repr__(self) -> str:
        return f'({self.z_lo}~{self.z_hi})'

    def copy(self) -> BrickZ:
        return BrickZ(self.z_lo, self.z_hi)


def tick(
        possible_supports_of: dict[BrickXY, tuple[BrickXY, ...]],
        bricks: dict[BrickXY, BrickZ]) -> bool:
    changed = False
    for brick_xy, brick_z in bricks.items():
        if brick_z.z_lo == 1:
            continue
        other_max_z_hi = max([
            bricks[other_xy].z_hi
            for other_xy in possible_supports_of[brick_xy]],
            default=0)
        assert brick_z.z_lo > other_max_z_hi
        down = brick_z.z_lo - other_max_z_hi - 1
        assert down >= 0
        if down > 0:
            changed = True
            brick_z.z_lo -= down
            brick_z.z_hi -= down
    return changed


# a_count = 0
# b_count = 0


def tick_until_stable(
        possible_supports_of: dict[BrickXY, tuple[BrickXY, ...]],
        possibly_supported_by: dict[BrickXY, tuple[BrickXY, ...]],
        bricks: dict[BrickXY, BrickZ],
        check_first: tuple[BrickXY, ...]) -> None:
    # check_next: list[BrickXY] = list(bricks.keys())
    check_next = list(check_first)
    while True:
        changed = False
        new_check_next: list[BrickXY] = list()
        for brick_xy in check_next:
            brick_z = bricks[brick_xy]
            if brick_z.z_lo == 1:
                continue

            # other_max_xy = max(
            #     possible_supports_of[brick_xy],
            #     key=lambda other_xy: bricks[other_xy].z_hi,
            #     default=None)
            # if other_max_xy is None:
            #     other_max_z_hi = 0
            # else:
            #     other_max_z_hi = bricks[other_max_xy].z_hi
            other_max_z_hi = max([
                bricks[other_xy].z_hi
                for other_xy in possible_supports_of[brick_xy]],
                default=0)

            assert brick_z.z_lo > other_max_z_hi
            down = brick_z.z_lo - other_max_z_hi - 1
            assert down >= 0
            if down > 0:
                # global a_count
                # a_count += 1
                changed = True
                brick_z.z_lo -= down
                brick_z.z_hi -= down
                new_check_next.extend(possibly_supported_by[brick_xy])
            # else:
            #     # print('2')
            #     global b_count
            #     b_count += 1

        if not changed:
            return

        if len(new_check_next) == 0:
            # global a_count
            # a_count += 1
            check_next = list(bricks.keys())
            # check_next.extend(bricks.keys())
        else:
            # global b_count
            # b_count += 1
            check_next = new_check_next

# def tick_without(
#         possible_supports_of: dict[BrickXY, tuple[BrickXY, ...]],
#         bricks: dict[BrickXY, BrickZ],
#         without_xy: BrickXY) -> bool:
#     assert without_xy not in bricks
#     changed = False
#     for brick_xy, brick_z in bricks.items():
#         if brick_z.z_lo == 1:
#             continue
#         # if brick_xy == without_xy:
#         #     continue
#         other_max_z_hi = max([
#             bricks[other_xy].z_hi
#             for other_xy in possible_supports_of[brick_xy]
#             if other_xy != without_xy],
#             default=0)
#         assert brick_z.z_lo > other_max_z_hi
#         down = brick_z.z_lo - other_max_z_hi - 1
#         assert down >= 0
#         if down > 0:
#             changed = True
#             brick_z.z_lo -= down
#             brick_z.z_hi -= down
#     return changed


def count_fall_without(
        possible_supports_of: dict[BrickXY, tuple[BrickXY, ...]],
        possibly_supported_by: dict[BrickXY, tuple[BrickXY, ...]],
        bricks: dict[BrickXY, BrickZ],
        without_xy: BrickXY) -> int:
    possible_supports_of_without = {
        brick_xy: tuple(
            possible_support
            for possible_support in possible_supports_of
            if possible_support != without_xy)
        for brick_xy, possible_supports_of in possible_supports_of.items()
        if brick_xy != without_xy}
    bricks_without = {
        brick_xy: brick_z.copy()
        for brick_xy, brick_z in bricks.items()
        if brick_xy != without_xy}
    # bricks_without_copy = deepcopy(bricks_without)
    # return not can_fall(possible_supports_of_without, bricks_without)

    # while tick_without(possible_supports_of, bricks_without, without_xy):
    #     pass
    # while tick(possible_supports_of_without, bricks_without):
    #     pass
    tick_until_stable(possible_supports_of_without,
                      possibly_supported_by, bricks_without, possibly_supported_by[without_xy])
    return sum(
        bricks_without[brick_xy] != bricks[brick_xy]
        for brick_xy in bricks_without)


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
            bricks[BrickXY(i, x_lo, y_lo, x_hi, y_hi)] = BrickZ(z_lo, z_hi)
    # print('bricks:', bricks)
    # print(bricks)
    # bricks.sort(key=lambda brick: brick.z_lo)
    # assert max(brick.z_lo for brick in bricks) == bricks[0].z_lo

    # for brick to possibly be supported by other
    # brick_xy must overlap with other_xy
    # and brick_z.z_lo > other_z.z_hi
    possible_supports_of: dict[BrickXY, tuple[BrickXY, ...]] = {
        brick_xy: tuple(
            b[0] for b in sorted(
                filter(
                    lambda tup: (
                        brick_xy.overlaps(tup[0])
                        and brick_z.z_lo > tup[1].z_hi),
                    bricks.items()),
                key=lambda b: b[1].z_hi, reverse=True))
        for brick_xy, brick_z in bricks.items()}
    # print('possible_supports_of:', possible_supports_of)

    # possibly_supported_by: dict[BrickXY, tuple[BrickXY, ...]] = {
    #     brick_xy: tuple(
    #         b[0] for b in sorted(
    #             filter(
    #                 lambda tup: (
    #                     brick_xy.overlaps(tup[0])
    #                     and brick_z.z_hi < tup[1].z_lo),
    #                 bricks.items()),
    #             key=lambda b: b[1].z_hi))
    #     for brick_xy, brick_z in bricks.items()}

    start = timeit.default_timer()
    while tick(possible_supports_of, bricks):
        pass
    # tick_until_stable(possible_supports_of, possibly_supported_by, bricks,
    #                   possibly_supported_by[min(
    #                       bricks,
    #                       key=lambda brick_xy: bricks[brick_xy].z_lo)])
    end = timeit.default_timer()
    print('tick_until_settled time:', end-start)
    # print('settled:', bricks)

    possible_supports_of: dict[BrickXY, tuple[BrickXY, ...]] = {
        brick_xy: tuple(
            b[0] for b in filter(
                lambda tup: (
                    brick_xy.overlaps(tup[0])
                    and brick_z.z_lo == tup[1].z_hi+1),
                bricks.items()))
        for brick_xy, brick_z in bricks.items()}

    possibly_supported_by: dict[BrickXY, tuple[BrickXY, ...]] = {
        brick_xy: tuple(
            b[0] for b in filter(
                lambda tup: (
                    brick_xy.overlaps(tup[0])
                    and brick_z.z_hi+1 == tup[1].z_lo),
                bricks.items()))
        for brick_xy, brick_z in bricks.items()}
    # print(possibly_supported_by)

    start = timeit.default_timer()
    s = sum(
        count_fall_without(possible_supports_of,
                           possibly_supported_by, bricks, brick_xy)
        for brick_xy in bricks)
    end = timeit.default_timer()
    print('count time:', end-start)

    # print('counts:', [
    #     (brick_xy, count_fall_without(possible_supports_of, bricks, brick_xy))
    #     for brick_xy in bricks])

    print('count:', s)

    # global a_count
    # global b_count
    # if b_count != 0:
    #     print(a_count/b_count)


if __name__ == '__main__':
    main()
