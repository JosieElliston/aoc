from __future__ import annotations
from collections import defaultdict
import os


class Interval:
    def __init__(self, lo: int, hi: int) -> None:
        assert lo <= hi
        self.lo = lo
        self.hi = hi

    def split(self, pivot: int) -> tuple[Interval, Interval]:
        assert self.lo <= pivot < self.hi
        return Interval(self.lo, pivot), Interval(pivot, self.hi)

    def __repr__(self) -> str:
        return f'({self.lo}, {self.hi})'

    def __eq__(self, __value: object) -> bool:
        if not isinstance(__value, Interval):
            return False
        return (self.lo, self.hi) == (__value.lo, __value.hi)

    def __hash__(self) -> int:
        return hash((self.lo, self.hi))

# class IntervalSet:
#     def __init__(self) -> None:
#         self._data: list[Interval] = list()

#     def add(self, Interval: Interval) -> None:


# Interval = tuple[int, int]
# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    groups = f.read().split('\n\n')
    seeds_str = groups.pop(0)
    seeds_unprocessed = [int(seed)
                         for seed in seeds_str.split(': ')[1].split()]
    seed_tups: list[Interval] = list()
    for i in range(len(seeds_unprocessed) // 2):
        seed_tups.append(Interval(
            seeds_unprocessed[i*2], seeds_unprocessed[i*2] + seeds_unprocessed[i*2+1]))
        # seed_tups.append((seeds_unprocessed[i*2], seeds_unprocessed[i*2+1]))
    print(seeds_unprocessed)
    print(seed_tups)

    # mappings: list[list[tuple[int, int, int]]] = list()
    mappings: list[list[tuple[Interval, int]]] = list()
    for group in groups:
        lines = group.splitlines()
        group_name = lines.pop(0)
        # d: dict[int, int] = {i: i for i in Interval(max(seeds)+1)}
        # d: dict[int, int] = defaultdict(lambda key: key)
        # l: list[tuple[int, int, int]] = list()
        l: list[tuple[Interval, int]] = list()
        # print(lines)
        for line in lines:
            destination, source, length = (int(n) for n in line.split())
            l.append((Interval(source, source + length), destination - source))

            # l.append((destination, source, length))

        # mappings[group_name.split(' ')[0].split]
        mappings.append(l)
        # print(group)

# def mapping_get(mapping_n: int, source: int) -> int:
#     for destination0, source0, length in mappings[mapping_n]:
#         if source0 <= source < source0 + length:
#             return destination0 + source - source0
#     return source

# def location(seed: int) -> int:
#     n = seed
#     for mapping in mappings:
#         if mapping.get(n) != None:
#             n = mapping[n]
#     # print(n)
#     return n


def interval_intersection(lhs: Interval, rhs: Interval) -> list[Interval]:
    # ret is of len 0 or 1
    if lhs.hi < rhs.lo or rhs.hi < lhs.lo:
        return []
    return [Interval(max(lhs.lo, rhs.lo), min(lhs.hi, rhs.hi))]


def interval_minus(lhs: Interval, rhs: Interval) -> list[Interval]:
    # ret is of len 0, 1, or 2
    if rhs.hi < lhs.lo or lhs.hi < rhs.lo:
        return [lhs]

    if lhs.lo < rhs.lo < lhs.hi < rhs.hi:
        return [Interval(lhs.lo, rhs.lo)]

    if rhs.lo < lhs.lo < rhs.hi < lhs.hi:
        return [Interval(rhs.hi+1, lhs.hi+1)]

    if lhs.lo < rhs.lo < rhs.hi < lhs.hi:
        return [Interval(lhs.lo, rhs.lo), Interval(rhs.hi + 1, lhs.hi+1)]

    if rhs.lo < lhs.lo < lhs.hi < rhs.hi:
        return []
    
    print('unreachable')
    assert False


print(f'mappings: {mappings}')

# def apply(source0: Interval, mapping_source: Interval, mapping_destination: Interval) -> Interval:
#     assert mapping_source.min <= source0.min < source0.max <= mapping_source.max
#     delta = mapping_destination.min - mapping_source.min
#     return Interval(source0.min + delta, source0.max + delta)


def apply(source0: Interval, delta) -> Interval:
    return Interval(source0.lo + delta, source0.hi + delta)


sources: set[Interval] = set(seed_tups)
for mapping in mappings:
    new_sources: set[Interval] = set()
    done = False
    # old_hash = 1
    # while len(sources) != 0 and old_hash != hash((sources, new_sources)):
    while not done and len(sources) != 0:
        # for source0.min, source0.max in sources:
        done = True
        # old_hash = hash((sources, new_sources))
        # source0 = sources[-1]
        source0 = sources.pop()
        print(f'source0: {source0}')
        print(f'sources: {sources}')
        print(f'new_sources: {new_sources}')
        assert source0.lo < source0.hi # maybe <=
        for mapping_source, delta in mapping:
            inside = interval_intersection(source0, mapping_source)
            outside = interval_minus(source0, mapping_source)
            for s in inside:
                new_source = apply(s, delta)
                if new_source not in new_sources:
                    new_sources.add(new_source)
                    done = False
            for s in outside:
                if s not in sources:   
                    sources.add(s)
                    done = False
        # if done:
            
            # # TODO: <= or <
            # # source Interval is to the left of mapping source Interval
            # if source0.max <= mapping_source.min:
            #     print('jere')
            #     # sources.append(source0)
            # # source Interval is to the right of mapping source Interval
            # elif mapping_source.max <= source0.min:
            #     print('jere')
            #     # sources.append(source0)
            # # source Interval is fully inside mapping source Interval
            # elif mapping_source.min <= source0.min and source0.max <= mapping_source.max:
            #     new_sources.append(apply(source0, delta))
            #     done = False
            #     # sources.pop()
            #     # break
            #     # new_sources.append((mapping_destination + source0.min - mapping_source.min, source0_length))
            # # source Interval overlaps with the left of mapping source Interval
            # elif source0.min < mapping_source.min and source0.max <= mapping_source.max:
            #     # inside: Interval = Interval(mapping_source.min, source0.max)
            #     # outside: Interval = Interval(source0.min, mapping_source.min)
            #     outside, inside = source0.split(mapping_source.min)
            #     sources.append(outside)
            #     new_sources.append(apply(source0, delta))
            #     done = False
            #     # sources.pop()
            #     # break
            #     # new_sources.append((mapping_destination, source0_length - mapping_source.min + source0.min))
            # # source Interval overlaps with the right of mapping source Interval
            # elif mapping_source.min <= source0.min and mapping_source.max < source0.max:
            #     # inside: Interval = Interval(source0.min, mapping_source.max)
            #     # outside: Interval = Interval(mapping_source.max, source0.max)
            #     inside, outside = source0.split(mapping_source.max)
            #     sources.append(outside)
            #     new_sources.append(apply(source0, delta))
            #     done = False
            #     # sources.pop()
            #     # break
            #     # new_sources.append((mapping_destination + source0.min - mapping_source.min, source0_length - source0.max + mapping_source.max))
            # # TODO: also the case where mapping_source is fully contains inside source0
            # else:
            #     print('unreachable')
            #     assert False
        # else:  # no break
        #     new_sources.append(source0)
    print(f'sources: {sources}')
    print(f'new_sources before combo: {new_sources}')
    new_sources = new_sources | sources
    print(f'new_sources after combo: {new_sources}')
    sources = new_sources
    print(sources)
print(sources)
print(min(min(range(source.lo, source.hi)) for source in sources))

# sources: list[Interval] = seed_tups
# for mapping in mappings:
#     new_sources: list[Interval] = list()
#     for source0.min, source0_length in sources:
#         source0.max = source0.min + source0_length
#         for mapping_destination, mapping_source.min, mapping_length in mapping:
#             # TODO: <= or <
#             mapping_source.max = mapping_source.min + mapping_length
#             # source Interval is to the left of mapping source Interval
#             if source0.max <= mapping_source.min:
#                 continue
#             # source Interval is to the right of mapping source Interval
#             elif mapping_source.min + mapping_length <= source0.min:
#                 continue
#             # source Interval is fully inside mapping source Interval
#             elif mapping_source.min <= source0.min and source0.max <= mapping_source.max:
#                 new_sources.append((mapping_destination + source0.min - mapping_source.min, source0_length))
#             # source Interval overlaps with the left of mapping source Interval
#             elif source0.min < mapping_source.min and source0.max <= mapping_source.max:
#                 new_sources.append((mapping_destination, source0_length - mapping_source.min + source0.min))
#             # source Interval overlaps with the right of mapping source Interval
#             elif mapping_source.min <= source0.min and mapping_source.max < source0.max:
#                 new_sources.append((mapping_destination + source0.min - mapping_source.min, source0_length - source0.max + mapping_source.max))
#             else:
#                 print('unreachable')
#                 assert False
#     print(sources)
#     sources = new_sources
# print(sources)


# def location(seed: int) -> int:
#     n = seed
#     for mapping_n in Interval(len(mappings)):
#         n = mapping_get(mapping_n, n)
#     # print(n)
#     return n

# # returns the location
# def min_location_tup(seed_tup: Interval) -> int:
#     seed0, length = seed_tup
#     return location(min(Interval(seed0, seed0 + length), key = location))

# print(min_location_tup(min(seed_tups, key = lambda seed_tup: min_location_tup(seed_tup))))

# print(f'lines: {groups}')
