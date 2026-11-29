from __future__ import annotations
import itertools
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[list[int]] = [[int(c) for c in line.split()]
                                  for line in f.read().splitlines()]

    print(sum(
        (line == sorted(line) or line == sorted(line, reverse=True)) and all(
            1 <= abs(l-r) <= 3
            for l, r in
            itertools.pairwise(line))
        for line in lines))


if __name__ == '__main__':
    main()
