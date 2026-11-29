import os
from scoping import scoping
from sympy import per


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
        lines = [(
            {0: 'R', 1: 'D', 2: 'L', 3: 'U'}[int(line.split(' ')[2][-2])],
            int(line.split(' ')[2][2:-2], 16))
            for line in f.read().splitlines()]
    # print_lines(lines)

    points: list[tuple[int, int]] = [(0, 0)]
    old_row = 0
    old_col = 0
    for direction, extent in lines:
        facing_left_right = direction in ['L', 'R']
        assert facing_left_right or direction in ['U', 'D']
        if direction in ['L', 'U']:
            extent = -extent
        old_row = old_row + (0 if facing_left_right else extent)
        old_col = old_col + (extent if facing_left_right else 0)
        points.append((old_row, old_col))

    # print('points:', points)

    perimeter = sum(
        abs(points[i][1] - points[(i+1) % len(points)][1]) +
        abs(points[i][0] - points[(i+1) % len(points)][0])
        for i in range(len(points)))
    # print('perimeter:', perimeter)
    # print(perimeter)
    # print(perimeter//2)
    area = abs(sum(
        (points[i][1] + points[(i+1) % len(points)][1]) *
        (points[i][0] - points[(i+1) % len(points)][0])
        for i in range(len(points)))) // 2
    # print(area)
    # print(area-952408144115)

    corrected = area + perimeter//2 + 1
    print(corrected)
    # print(corrected-952408144115)


if __name__ == '__main__':
    main()
