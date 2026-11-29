import os
from scoping import scoping


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def bounds(dug: list[list[bool]]) -> tuple[int, int, int, int]:
    row_lo = min(filter(
        lambda row: any(dug[row]),
        range(len(dug))))
    row_hi = max(filter(
        lambda row: any(dug[row]),
        range(len(dug))))
    col_lo = min(filter(
        lambda col: any(dug[row][col] for row in range(len(dug))),
        range(len(dug[0]))))
    col_hi = max(filter(
        lambda col: any(dug[row][col] for row in range(len(dug))),
        range(len(dug[0]))))
    return row_lo, row_hi, col_lo, col_hi


def print_dug_clipped(dug: list[list[bool]]):
    row_lo, row_hi, col_lo, col_hi = bounds(dug)
    print('\n'.join(''.join(
        '#' if c else '.' for c in line[col_lo:col_hi+1]) for line in dug[row_lo:row_hi+1]))


def print_dug(dug: list[list[bool]]):
    print('\n'.join(''.join(
        '#' if c else '.' for c in line) for line in dug))


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = [(line[0], int(line.split(' ')[1]))
                 for line in f.read().splitlines()]
    # print_lines(lines)

    # MAX = 2*sum(extent for (direction, extent) in lines)
    MAX = 1000
    print('MAX:', MAX)

    dug: list[list[bool]] = [[False for _ in range(MAX)] for _ in range(MAX)]
    with scoping():
        # do the perimeter trench
        old_row = MAX//2
        old_col = MAX//2
        for direction, extent in lines:
            facing_left_right = direction in ['L', 'R']
            assert facing_left_right or direction in ['U', 'D']
            if direction in ['L', 'U']:
                extent = -extent
            for delta in (
                    range(1, extent+1)
                    if extent > 0 else
                    range(extent, 0)):
                new_row = old_row + (0 if facing_left_right else delta)
                new_col = old_col + (delta if facing_left_right else 0)
                assert not dug[new_row][new_col]
                dug[new_row][new_col] = True
            old_row = old_row + (0 if facing_left_right else extent)
            old_col = old_col + (extent if facing_left_right else 0)

        print('\ntrenched with print clipping:')
        print_dug_clipped(dug)

    # clip dug to be smaller
    row_lo, row_hi, col_lo, col_hi = bounds(dug)
    dug = [line[col_lo-1:col_hi+2] for line in dug[row_lo-1:row_hi+2]]
    print('\nclipped:')
    print_dug(dug)

    outside: list[list[bool]] = [[False for _ in line] for line in dug]
    with scoping():
        # flood fill out the outside to find the inside
        outside[0][0] = True
        old_poses: set[tuple[int, int]] = {(0, 0)}
        while len(old_poses) != 0:
            print('len(old_poses):', len(old_poses))
            new_poses: set[tuple[int, int]] = set()
            for old_pos in old_poses:
                for new_row, new_col in [
                    (old_pos[0] - 1, old_pos[1]),
                    (old_pos[0] + 1, old_pos[1]),
                    (old_pos[0], old_pos[1] - 1),
                    (old_pos[0], old_pos[1] + 1),
                ]:
                    if not (0 <= new_row < len(dug)
                            and 0 <= new_col < len(dug[0])):
                        continue
                    if dug[new_row][new_col]:
                        continue
                    if outside[new_row][new_col]:
                        continue
                    outside[new_row][new_col] = True
                    new_poses.add((new_row, new_col))
            old_poses = new_poses

        print('\noutside:')
        print_dug(outside)

    # fill out the inside
    dug = [[not c for c in line] for line in outside]
    print('\ninside:')
    print_dug(dug)

    print(sum(sum(line) for line in dug))


if __name__ == '__main__':
    main()
