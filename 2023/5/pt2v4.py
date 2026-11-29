from __future__ import annotations
import itertools
import os
import timeit

# time = 0.018802042119204998

class Interval:
    # inclusive, inclusive
    def __init__(self, lo: int, hi: int) -> None:
        assert lo <= hi
        self.lo = lo
        self.hi = hi

    # def split(self, pivot: int) -> tuple[Interval, Interval]:
    #     assert self.min <= pivot < self.max
    #     return Interval(self.min, pivot), Interval(pivot, self.max)

    @staticmethod
    def from_length(min: int, length: int) -> Interval:
        return Interval(min, min + length - 1)

    def __repr__(self) -> str:
        return f'({self.lo}, {self.hi})'

    def contains(self, i: int) -> bool:
        return self.lo <= i <= self.hi

    def delta(self, delta: int) -> Interval:
        return Interval(self.lo + delta, self.hi + delta)

    def __eq__(self, __value: object) -> bool:
        if not isinstance(__value, Interval):
            return False
        return (self.lo, self.hi) == (__value.lo, __value.hi)

    def __hash__(self) -> int:
        return hash((self.lo, self.hi))

    # returns (outside, inside)
    # len(outside) = 0, 1, 2
    # len(inside) = 0, 1
    def split_inside_outside(self, tool: Interval) -> tuple[list[Interval], list[Interval]]:
        # self is to the left of tool
        if self.hi < tool.lo:
            return [self], []
        # self is to the right of tool
        elif tool.hi < self.lo:
            return [self], []
        # self is fully inside tool
        elif tool.lo <= self.lo and self.hi <= tool.hi:
            # sources.pop()
            return [], [self]
        # tool is fully contained inside self
        elif self.lo < tool.lo and tool.hi < self.hi:
            left = Interval(self.lo, tool.lo-1)
            inside = Interval(tool.lo, tool.hi)
            right = Interval(tool.hi + 1, self.hi)
            return [left, right], [inside]
        # self overlaps with the left of tool
        elif self.lo < tool.lo <= self.hi:
            assert self.hi <= tool.hi
            # sources.pop()
            left = Interval(self.lo, tool.lo-1)
            inside = Interval(tool.lo, self.hi)
            return [left], [inside]
        # self overlaps with the right of tool
        elif tool.lo <= self.lo and tool.hi < self.hi:
            assert self.lo <= tool.hi
            # sources.pop()
            inside = Interval(self.lo, tool.hi)
            right = Interval(tool.hi+1, self.hi)
            return [right], [inside]
        else:
            print('unreachable')
            assert False

    def split_by_tool(self, tool: Interval) -> set[Interval]:
        outside, inside = self.split_inside_outside(tool)
        ret = set(outside) | set(inside)
        assert len(ret) >= 1
        return ret

    def split_by_tools(self, tools: set[Interval]) -> set[Interval]:
        if len(tools) == 0:
            return {self}
        tools = tools.copy()
        tool = tools.pop()
        # ret: set[Interval] = set()
        # for splitted in self.split_by_tool(tool):
        #     ret.update(splitted.split_by_tools(tools))
        ret: set[Interval] = set(itertools.chain.from_iterable(
            splitted.split_by_tools(tools) for splitted in self.split_by_tool(tool)))
        return ret

    # @staticmethod
    # def split_many_by_tools(targets: set[Interval], tools: set[Interval]) -> set[Interval]:
    #     return set(itertools.chain.from_iterable(target.split_by_tools(tools) for target in targets))

    # @staticmethod
    # def split_many_by_tool(targets: set[Interval], tool: Interval) -> set[Interval]:
    #     return set(itertools.chain.from_iterable(target.split_by_tool(tool) for target in targets))

    # @staticmethod
    # def split_many_by_tools(targets: set[Interval], tools: set[Interval]) -> set[Interval]:
    #     if len(tools) == 0:
    #         return targets
    #     tools = tools.copy()
    #     tool = tools.pop()
    #     ret: set[Interval] = set()
    #     for splitted in Interval.split_many_by_tool(targets, tool):
    #         ret.update(splitted.split_by_tools(tools))
    #     return ret


# TODO: merging overlapping intervals
IntervalUnion = set[Interval]

# merging seems to never happen
# class IntervalUnion:
#     def __init__(self) -> None:
#         self.vals: list[Interval] = list()

#     def add(self, interval: Interval) -> None:
#         i = bisect.bisect_left(self.vals, interval.lo, key = lambda a: a.lo)
#         self.vals.insert(i, interval)

# def add(self, interval: Interval) -> None:
#     if len(self.vals) == 0:
#         self.vals.append(interval)
#         return
#     # i = bisect.bisect_left(self.vals, interval, key = lambda a, b: a.lo <= b.lo)
#     i = bisect.bisect_left(self.vals, interval.lo, key = lambda a: a.lo)
#     # i = bisect.bisect_left([val.lo for val in self.vals], interval.lo)
#     # print(interval)
#     # print(self.vals[i-1:i+1])
#     # print(self.vals[i-1:i+2])
#     if i == len(self.vals):
#         if interval.lo <= self.vals[-1].hi:
#             self.vals[-1].hi = interval.hi
#         else:
#             self.vals.append(interval)
#         return
#     assert 0 <= i < len(self.vals)
#     if i == 0 or i == len(self.vals)-1:
#         self.vals.insert(i, interval)
#         return

#     merged = False
#     if self.vals[i-1].hi >= interval.lo:
#         self.vals[i-1].hi = interval.hi
#         merged = True
#     if self.vals[i].lo <= interval.hi:
#         self.vals[i].lo = interval.lo
#         merged = True
#     if merged:
#         print('merged')
#         if self.vals[i-1].hi >= self.vals[i].lo:
#             self.vals[i-1].hi = self.vals[i].hi
#     else:
#         self.vals.insert(i, interval)

# def __iter__(self):
#     return self.vals.__iter__()


with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    groups = f.read().split('\n\n')
    seeds_str = groups.pop(0)
    seeds_unprocessed = [int(seed)
                         for seed in seeds_str.split(': ')[1].split()]
    seeds: IntervalUnion = IntervalUnion()
    for i in range(len(seeds_unprocessed) // 2):
        seeds.add(Interval.from_length(
            seeds_unprocessed[i*2], seeds_unprocessed[i*2+1]))

    mappings: list[list[tuple[Interval, int]]] = list()
    for group in groups:
        lines = group.splitlines()
        group_name = lines.pop(0)
        l: list[tuple[Interval, int]] = list()
        for line in lines:
            destination, source, length = (int(n) for n in line.split())
            l.append((Interval.from_length(source, length), destination - source))
        mappings.append(l)


def main():
    print(f'seeds: {seeds}')
    sources = seeds
    for mapping in mappings:
        tools = {mapping_source for mapping_source, delta in mapping}
        # split_sources: set[Interval] = Interval.split_many_by_tools(sources, tools)
        split_sources: set[Interval] = set(itertools.chain.from_iterable(
            source.split_by_tools(tools) for source in sources))

        # print(f'sources: {sources}')
        # print(f'tools: {set(mapping_source for mapping_source, delta in mapping)}')
        # print(f'split_sources: {split_sources}')
        new_sources = IntervalUnion()
        for source in split_sources:
            # assert len(source.split_by_tools(tools)) == 1
            for mapping_source, delta in mapping:
                # fully inside
                if mapping_source.lo <= source.lo and source.hi <= mapping_source.hi:
                    new_sources.add(source.delta(delta))
                    break
                # fully outside
                elif source.hi < mapping_source.lo or mapping_source.hi < source.lo:
                    pass
                else:
                    print('unreachable')
                    assert False
            else:  # no break, source wasn't in any of the mappings
                new_sources.add(source)
        sources = new_sources
    # print(min(min(range(source.lo, source.hi+1)) for source in sources))
    print(min(source.lo for source in sources))


start = timeit.default_timer()
main()
end = timeit.default_timer()
print(f'time: {end-start}')

# for _ in range(10):
#     main()
