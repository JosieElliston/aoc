from collections import defaultdict
import os
# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
#     groups = f.read().split('\n\n')
#     seeds_str = groups.pop(0)
#     seeds = [int(seed) for seed in seeds_str.split(': ')[1].split()]
#     # mappings: dict[str, dict[int, int]] = dict()
#     mappings: list[dict[int, int]] = list()
#     for group in groups:
#         lines = group.splitlines()
#         group_name = lines.pop(0)
#         # d: dict[int, int] = {i: i for i in range(max(seeds)+1)}
#         # d: dict[int, int] = defaultdict(lambda key: key)
#         d = dict()
#         print(lines)
#         for line in lines:
#             destination, source, length = [int(n) for n in line.split()]
#             for i in range(length):
#                 d[source + i] = destination + i
#         # mappings[group_name.split(' ')[0].split]
#         mappings.append(d)
#         print(group)
# # print(mappings[0])
# # print(mappings[0][98])
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    groups = f.read().split('\n\n')
    seeds_str = groups.pop(0)
    seeds = [int(seed) for seed in seeds_str.split(': ')[1].split()]
    mappings2: list[list[tuple[int, int, int]]] = list()
    for group in groups:
        lines = group.splitlines()
        group_name = lines.pop(0)
        # d: dict[int, int] = {i: i for i in range(max(seeds)+1)}
        # d: dict[int, int] = defaultdict(lambda key: key)
        d = list()
        print(lines)
        for line in lines:
            d.append(tuple(int(n) for n in line.split()))
            
        # mappings[group_name.split(' ')[0].split]
        mappings2.append(d)
        # print(group)
# print(mappings[0])
# print(mappings[0][98])

def mapping_get(mapping_n: int, source: int) -> int:
    for destination0, source0, length in mappings2[mapping_n]:
        if source0 <= source < source0 + length:
            return destination0 + source - source0
    return source

# def location(seed: int) -> int:
#     n = seed
#     for mapping in mappings:
#         if mapping.get(n) != None:
#             n = mapping[n]
#     # print(n)
#     return n

def location(seed: int) -> int:
    n = seed
    for mapping_n in range(len(mappings2)):
        n = mapping_get(mapping_n, n)
    # print(n)
    return n

print(location(min(seeds, key = location)))

# print(f'lines: {groups}')

