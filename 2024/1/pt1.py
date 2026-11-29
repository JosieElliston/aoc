from __future__ import annotations
import os


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().splitlines()
        left = list()
        right = list()
        for line in lines:
            l, r = map(int, line.split())
            left.append(l)
            right.append(r)
    left.sort()
    right.sort()
    print(sum(abs(l-r) for l, r in zip(left, right)))


if __name__ == '__main__':
    main()
