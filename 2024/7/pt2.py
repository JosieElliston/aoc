from __future__ import annotations
import functools
import itertools
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def achievable(target: int, args: list[int]) -> bool:
    for ops in itertools.product([
        lambda l, r: l+r,
        lambda l, r: l*r,
        lambda l, r: int(str(l)+str(r)),
    ], repeat=len(args)-1):
        # print()
        # print(ops)
        accumulator: int = args[0]
        # l = [accumulator]
        for arg, op in zip(args[1:], ops, strict=True):
            accumulator = op(accumulator, arg)
            # l.append(accumulator)
            # if accumulator > target:
            #     return False
        # assert l == sorted(l)
        if accumulator == target:
            # assert all(c <= target for c in l)
            return True
    return False


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[tuple[int, list[int]]] = list()
        for line in f.read().splitlines():
            l_str, r_str = line.split(': ')
            lines.append((int(l_str), list(map(int, r_str.split(' ')))))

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
