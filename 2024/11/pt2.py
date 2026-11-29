from __future__ import annotations
import functools
import os
import timeit
start = timeit.default_timer()


@functools.cache
def len_after_n_steps(stones: tuple[int, ...], n: int) -> int:
    if n == 0:
        return len(stones)
    if len(stones) == 0:
        return 0
    if len(stones) == 1:
        stone = stones[0]
        if stone == 0:
            return len_after_n_steps((1,), n-1)
        elif len(stone_str := str(stone)) % 2 == 0:
            return (
                len_after_n_steps((
                    int(stone_str[:len(stone_str)//2]),),
                    n-1)
                + len_after_n_steps((
                    int(stone_str[len(stone_str)//2:]),),
                    n-1))
        else:
            return len_after_n_steps((stone*2024,), n-1)
    else:
        return (
            len_after_n_steps(stones[:len(stones)//2], n) +
            len_after_n_steps(stones[len(stones)//2:], n))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        stones = tuple(int(c) for c in f.read().split(' '))
    # for i in range(76):
    #     print(i, len_after_step_n(stones, i))
    print(len_after_n_steps(stones, 75))
    # print(len_after_n_steps(stones, 500))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
