from __future__ import annotations
import itertools
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def achievable(target: int, args: list[int]) -> bool:
    for ops in itertools.product([
        lambda l, r: l+r,
        lambda l, r: l*r,
    ], repeat=len(args)-1):
        # print()
        # print(ops)
        res = args[0]
        for arg, op in zip(args[1:], ops, strict=True):
            res = op(res, arg)
        if res == target:
            return True
    return False


# assert achievable(292, [11, 6, 16, 20])


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines: list[tuple[int, list[int]]] = list()
        for line in f.read().splitlines():
            l_str, r_str = line.split(': ')
            lines.append((int(l_str), list(map(int, r_str.split(' ')))))

    # print_lines(lines)
    print(lines)
    ret = 0
    for line in lines:
        target, args = line
        if achievable(*line):
            print(line)
            ret += target
    print(ret)


if __name__ == '__main__':
    main()
