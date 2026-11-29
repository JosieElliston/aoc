from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        ranges: list[tuple[int, int]] = sorted(
            tuple(map(int, line.split('-')))  # type: ignore
            for line in
            f.read().split('\n\n')[0].splitlines())

    disjoint_ranges = list()
    for lo, hi in ranges:
        if not disjoint_ranges:
            disjoint_ranges.append((lo, hi))
            continue
        assert disjoint_ranges[-1][0] <= lo
        if hi <= disjoint_ranges[-1][1]:
            # fully contained
            continue
        if lo <= disjoint_ranges[-1][1]:
            # overlapping
            disjoint_ranges[-1] = (disjoint_ranges[-1][0], hi)
            continue
        assert disjoint_ranges[-1][1] < lo
        disjoint_ranges.append((lo, hi))

    print(sum(hi - lo + 1 for lo, hi in disjoint_ranges))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
