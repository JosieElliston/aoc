from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def step(stones: list[int]) -> list[int]:
    new_stones = list()
    for stone in stones:
        if stone == 0:
            new_stones.append(1)
        elif len(str(stone)) % 2 == 0:
            s = str(stone)
            new_stones.append(int(s[:len(s)//2]))
            new_stones.append(int(s[len(s)//2:]))
        else:
            new_stones.append(stone*2024)
    return new_stones

def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        stones = [int(c) for c in f.read().split(' ')]
    print(stones)
    for _ in range(25):
        # print(stones)
        stones = step(stones)
    print(stones)
    print(len(stones))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
