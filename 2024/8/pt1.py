from __future__ import annotations
from collections import defaultdict
import itertools
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().splitlines()
    nodes: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for row, line in enumerate(lines):
        for col, c in enumerate(line):
            if c != '.':
                nodes[c].append((row, col))

    antinodes: set[tuple[int, int]] = set()
    for _, positions in nodes.items():
        for pos1, pos2 in itertools.combinations(positions, r=2):
            delta = (pos1[0]-pos2[0], pos1[1]-pos2[1])
            l = (pos1[0] + delta[0], pos1[1] + delta[1])
            assert l != pos2
            r = (pos2[0] - delta[0], pos2[1] - delta[1])
            assert r != pos1
            antinodes.add(l)
            antinodes.add(r)
    antinodes = set(filter(
        lambda pos: (0 <= pos[0] < len(lines) and
                     0 <= pos[1] < len(lines[0])),
        antinodes))
    print(len(antinodes))


if __name__ == '__main__':
    main()
