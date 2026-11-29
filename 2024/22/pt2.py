from __future__ import annotations
from collections import defaultdict
import itertools
import os
import timeit
from typing import Generator
start = timeit.default_timer()

# def print_lines(lines) -> None:
#     print('\n'.join(''.join(str(c) for c in line) for line in lines))


def next(secret: int) -> int:
    M = 16777216
    secret ^= secret * 64
    secret %= M
    secret ^= secret // 32
    secret %= M
    secret ^= secret * 2048
    secret %= M
    return secret


def next_n(secret: int) -> list[int]:
    ret = [secret]
    for _ in range(2000):
        ret.append(next(ret[-1]))
    assert len(ret) == 2001
    return list(r % 10 for r in ret)


def get_deltas(arr: list[int]) -> list[int]:
    ret = list()
    for l, r in itertools.pairwise(arr):
        ret.append(r-l)
    return ret


def quadwise(arr: list[int]) -> Generator[tuple[int, int, int, int]]:
    for i in range(2000-3):
        yield (arr[i], arr[i+1], arr[i+2], arr[i+3])


def bananas_of_sequence_for_secret(
    bananas: list[int],
    deltas: list[int],
    sequence: tuple[int, int, int, int]
) -> int:
    for i in range(2000-3):
        v = (deltas[i], deltas[i+1], deltas[i+2], deltas[i+3])
        if sequence == v:
            return bananas[i+4]
    return 0


def bananas_of_sequence(all_bananas: list[list[int]], all_deltas: list[list[int]], sequence: tuple[int, int, int, int]) -> int:
    return sum(
        bananas_of_sequence_for_secret(bananas, deltas, sequence)
        for bananas, deltas in
        zip(all_bananas, all_deltas, strict=True))


def main() -> None:

    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = list(map(int, f.read().splitlines()))

    all_bananas = [
        next_n(secret)
        for secret in lines]
    del lines
    all_deltas = [
        get_deltas(bananas)
        for bananas in all_bananas]

    # all_sequence_to_value: list[dict[tuple[int, int, int, int], int]] = list()
    # for bananas, deltas in zip(all_bananas, all_deltas, strict=True):
    #     d = defaultdict(int)
    #     for i, sequence in enumerate(quadwise(deltas)):
    #         if sequence not in d:
    #             d[sequence] = bananas[i+4]
    #     all_sequence_to_value.append(d)
    # sequence_to_value: dict[tuple[int, int, int, int], int] = defaultdict(int)
    # for d in all_sequence_to_value:
    #     for sequence, value in d.items():
    #         sequence_to_value[sequence] += value
    # print(max(sequence_to_value.values()))

    sequence_to_bananas: dict[tuple[int, int, int, int], int] = defaultdict(int)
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
