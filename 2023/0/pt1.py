from __future__ import annotations
import os


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main():
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().splitlines()

    print_lines(lines)


if __name__ == '__main__':
    main()
