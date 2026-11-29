from __future__ import annotations
from collections import defaultdict
import itertools
import os
import timeit
from typing import Generator
start = timeit.default_timer()


def next(secret: int) -> int:
    M = 16777216
    secret ^= secret << 6
    secret %= M
    secret ^= secret >> 5
    secret %= M
    secret ^= secret << 11
    secret %= M
    return secret


def next_n(secret: int) -> Generator[int]:
    yield secret % 10
    for _ in range(2000):
        secret = next(secret)
        yield secret % 10


def get_deltas(arr: list[int]) -> list[int]:
    ret = list()
    for l, r in itertools.pairwise(arr):
        ret.append(r-l)
    return ret


def quadwise(arr: list[int]) -> Generator[tuple[int, int, int, int]]:
    for i in range(2000-3):
        yield (arr[i], arr[i+1], arr[i+2], arr[i+3])


def main() -> None:

    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = list(map(int, f.read().splitlines()))

    all_bananas = [
        list(next_n(secret))
        for secret in lines]
    del lines
    all_deltas = [
        get_deltas(bananas)
        for bananas in all_bananas]

    sequence_to_bananas: defaultdict[
        tuple[int, int, int, int],
        int] = defaultdict(int)
    for bananas, deltas in zip(all_bananas, all_deltas, strict=True):
        visited = set()
        for i, sequence in enumerate(quadwise(deltas)):
            if sequence not in visited:
                sequence_to_bananas[sequence] += bananas[i+4]
                visited.add(sequence)

    print(max(sequence_to_bananas.values()))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
