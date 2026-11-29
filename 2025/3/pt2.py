# top 531

from __future__ import annotations
import os
import timeit
import functools
start = timeit.default_timer()


@functools.cache
def max_bank(bank: str, l: int) -> str:
    assert l <= len(bank)
    if l == 0:
        return ''
    if len(bank) == l:
        return bank
    return max(
        max_bank(bank[1:], l),
        bank[0] + max_bank(bank[1:], l-1))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        banks: list[str] = f.read().splitlines()

    print(sum(int(max_bank(bank, 12)) for bank in banks))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
