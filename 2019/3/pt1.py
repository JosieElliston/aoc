from __future__ import annotations
import os
import timeit
from utils import Index2, Direction4
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def positions_on_path(path: list[tuple[str, int]]) -> set[Index2]:
    cur = Index2(0, 0)
    positions = {cur}
    for direction, extent in path:
        delta = Direction4.delta_from_hand_letter(direction)
        for _ in range(extent):
            cur += delta
            positions.add(cur)
    return positions


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        path_left, path_right = [
            [(c[0], int(c[1:]))
             for c in line.split(',')]
            for line in f.read().splitlines()]

    print(min(map(
        lambda index: index.manhattan_distance(),
        positions_on_path(path_left)
        & positions_on_path(path_right)
        - {Index2(0, 0)})))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
