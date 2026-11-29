from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def fuel_for_module(module: int) -> int:
    total = 0
    val = module//3 - 2
    while val > 0:
        total += val
        val = val//3 - 2
    return total


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[int] = [int(line) for line in f.readlines()]

    print(sum(map(fuel_for_module, lines)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
