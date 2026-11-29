from __future__ import annotations
import os
import timeit
from typing import Optional
from utils import Index2
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join('#' if c else '.' for c in line) for line in lines))


def stepped(lines: tuple[tuple[bool, ...], ...]) -> tuple[tuple[bool, ...], ...]:
    new_lines: list[list[Optional[bool]]] = [
        [None for _ in range(len(lines[0]))]
        for _ in range(len(lines))]

    for index in Index2.indexes(lines):
        assert index.get(new_lines) is None
        s = sum(
            neighbor.get_or_default(lines, False)
            # neighbor.in_bounds(lines) and neighbor.get(lines)
            for neighbor in index.neighbors4())
        if index.get(lines) and s != 1:
            new_lines[index.row][index.col] = False
        elif not index.get(lines) and s == 1 or s == 2:
            new_lines[index.row][index.col] = True
        else:
            new_lines[index.row][index.col] = index.get(lines)

    assert all(all(c is not None for c in line) for line in new_lines)
    return tuple(tuple(line) for line in new_lines)  # type: ignore


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = tuple(tuple(c == '#' for c in line)
                      for line in f.read().splitlines())

    seen = set()
    while True:
        # print()
        # print_lines(lines)
        seen.add(lines)
        lines = stepped(lines)
        if lines in seen:
            break
    print()
    print_lines(lines)
    
    s = 0
    val = 1
    for line in lines:
        for c in line:
            if c:
                s += val
            val *= 2
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
