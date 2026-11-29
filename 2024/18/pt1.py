from __future__ import annotations
import itertools
import os
import timeit

from utils import Index2
start = timeit.default_timer()


def print_grid(lines) -> None:
    print('\n'.join(''.join('#' if c else '.' for c in line)
          for line in lines))


def main() -> None:
    WIDTH = 70+1
    UP_TO = 1024
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # WIDTH = 6+1
    # UP_TO = 12
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines: list[tuple[int, int]] = [tuple(map(int, line.split(',')))
                 for line in f.read().splitlines()][:UP_TO] # type: ignore

    grid = [[False for _ in range(WIDTH)] for _ in range(WIDTH)]
    for col, row in lines:
        grid[row][col] = True
    print_grid(grid)
    positions: set[Index2] = {Index2(0, 0)}
    visited = set()
    for step in itertools.count():
        assert len(positions) > 0
        new_positions = set()
        for pos in positions:
            if pos == Index2(len(grid)-1, len(grid[0])-1):
                print(step)
                return
            for new_pos in pos.neighbors4():
                if new_pos not in visited and new_pos.in_bounds(grid) and not new_pos.get(grid):
                    new_positions.add(new_pos)
                    visited.add(new_pos)
        positions = new_positions

    print_grid(lines)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
