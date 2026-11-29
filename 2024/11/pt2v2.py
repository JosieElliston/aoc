from __future__ import annotations
import functools
import os
import sys
import timeit
start = timeit.default_timer()

sys.setrecursionlimit(2000000000)

@functools.cache
def len_after_n_steps(stone: int, n: int) -> int:
    if n == 0:
        return 1
    if stone == 0:
        return len_after_n_steps(1, n-1)
    elif len(stone_str := str(stone)) % 2 == 0:
        return (
            len_after_n_steps(int(stone_str[:len(stone_str)//2]), n-1) +
            len_after_n_steps(int(stone_str[len(stone_str)//2:]), n-1))
    else:
        return len_after_n_steps(stone*2024, n-1)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        stones = tuple(int(c) for c in f.read().split(' '))
    # for i in range(76):
    #     print(i, len_after_step_n(stones, i))
    print(sum(len_after_n_steps(stone, 75) for stone in stones))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
