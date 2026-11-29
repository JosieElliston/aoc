from __future__ import annotations
import itertools
from collections import defaultdict
import os
import timeit

# took 590.1952492501587s

# inclusive, exclusive
class Interval:
    def __init__(self, lo: int, hi: int) -> None:
        assert lo < hi
        self.lo = lo
        self.hi = hi

    def split(self, pivot: int) -> tuple[Interval, Interval]:
        assert self.lo <= pivot < self.hi
        return Interval(self.lo, pivot), Interval(pivot, self.hi)

    def __repr__(self) -> str:
        return f'({self.lo}, {self.hi})'
    
    def contains(self, i: int) -> bool:
        return self.lo <= i < self.hi

with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    groups = f.read().split('\n\n')
    seeds_str = groups.pop(0)
    seeds_unprocessed = [int(seed)
                         for seed in seeds_str.split(': ')[1].split()]
    seeds: list[Interval] = list()
    for i in range(len(seeds_unprocessed) // 2):
        seeds.append(Interval(
            seeds_unprocessed[i*2], seeds_unprocessed[i*2] + seeds_unprocessed[i*2+1]))
        # seed_tups.append((seeds_unprocessed[i*2], seeds_unprocessed[i*2+1]))
    print(seeds_unprocessed)
    print(seeds)

    # mappings: list[list[tuple[int, int, int]]] = list()
    mappings: list[list[tuple[int, Interval]]] = list()
    for group in groups:
        lines = group.splitlines()
        group_name = lines.pop(0)
        # d: dict[int, int] = {i: i for i in Interval(max(seeds)+1)}
        # d: dict[int, int] = defaultdict(lambda key: key)
        # l: list[tuple[int, int, int]] = list()
        l: list[tuple[int, Interval]] = list()
        # print(lines)
        for line in lines:
            destination, source, length = (int(n) for n in line.split())
            l.append((destination - source, Interval(destination, destination + length)))

            # l.append((destination, source, length))

        # mappings[group_name.split(' ')[0].split]
        mappings.append(l)
        # print(group)

start = timeit.default_timer()
for location in itertools.count():
    if location > 340994526:
        print('location > 340994526')
    i = location
    for mapping in reversed(mappings):
        for delta, destination in mapping:
            if destination.contains(i):
                i -= delta
                break
    if any(seed.contains(i) for seed in seeds):
        print(f'seed: {i}')
        print(f'location: {location}')
        break
end = timeit.default_timer()
print(f'time taken: {end-start}')