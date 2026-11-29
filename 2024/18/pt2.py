from __future__ import annotations
import os
import timeit

from utils import Index2
start = timeit.default_timer()


def print_grid(lines) -> None:
    print('\n'.join(''.join('#' if c else '.' for c in line)
          for line in lines))


def get_grid(lines, up_to: int) -> list[list[bool]]:
    grid = [[False for _ in range(WIDTH)] for _ in range(WIDTH)]
    for col, row in lines[:up_to]:
        grid[row][col] = True
    return grid


def exitable(grid: list[list[bool]]) -> bool:
    positions: set[Index2] = {Index2(0, 0)}
    visited = set()
    while True:
        if len(positions) == 0:
            return False
        new_positions = set()
        for pos in positions:
            if pos == Index2(len(grid)-1, len(grid[0])-1):
                # print(step)
                return True
            for new_pos in pos.neighbors4():
                if new_pos not in visited and new_pos.in_bounds(grid) and not new_pos.get(grid):
                    new_positions.add(new_pos)
                    visited.add(new_pos)
        positions = new_positions


WIDTH = 70+1
# WIDTH = 6+1


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[tuple[int, int]] = [tuple(map(int, line.split(',')))
                                        # type: ignore
                                        for line in f.read().splitlines()]

    lo = 0
    hi = len(lines)-1
    while lo+1 < hi:
        # print(lo, hi)
        mid = (lo + hi) // 2
        if exitable(get_grid(lines, mid)):
            lo = mid
        else:
            hi = mid
    assert exitable(get_grid(lines, lo))
    assert not exitable(get_grid(lines, lo+1))
    print(f'{lines[lo][0]},{lines[lo][1]}')


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
