from __future__ import annotations
from collections import defaultdict, namedtuple
from copy import deepcopy
import os
import timeit
from typing import Any, Callable, Optional
start = timeit.default_timer()

# Index = namedtuple('Index', ['row: int', 'col: int'])
Index = tuple[int, int]


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def print_lines_highlight(lines: list[str], row: int, col: int) -> None:
    lines = deepcopy(lines)
    lines[row] = lines[row][:col] + '.' + lines[row][col + 1:]
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def get_region(lines: list[str], row0: int, col0: int) -> set[Index]:
    region: set[tuple[int, int]] = {(row0, col0)}
    border: set[tuple[int, int]] = {(row0, col0)}
    while len(border) != 0:
        new_border: set[tuple[int, int]] = set()
        for row, col in border:
            for new_row, new_col in [
                (row-1, col),
                (row+1, col),
                (row, col-1),
                (row, col+1),
            ]:
                # assert len(set(lines[row][col] for row, col in region)) == 1
                if not 0 <= new_row < len(lines):
                    continue
                if not 0 <= new_col < len(lines[0]):
                    continue
                if (new_row, new_col) in region:
                    continue
                if lines[new_row][new_col] != lines[row0][col0]:
                    continue
                assert lines[new_row][new_col] == lines[row][col]
                new_border.add((new_row, new_col))
                region.add((new_row, new_col))
        border = new_border
    assert len(set(lines[row][col] for row, col in region)) == 1
    return region


def get_perimeter(region: set[Index]) -> int:
    perimeter = 0
    for row, col in region:
        for new_row, new_col in [
            (row-1, col),
            (row+1, col),
            (row, col-1),
            (row, col+1),
        ]:
            if (new_row, new_col) not in region:
                perimeter += 1
    return perimeter

# def score_region(lines: list[str], region: set[Index]) -> int:
#     # print()
#     # print()
#     # print()
#     # print()
#     # print()
#     print(region)
#     pos0 = min(region, key=lambda pos: pos[0])
#     while (pos0[0], pos0[1]-1) in region:
#         pos0 = (pos0[0], pos0[1]-1)
#     dir0 = 'right'
#     pos = pos0
#     dir = 'right'
#     sides = 0
#     while True:
#         # print()
#         # print('pos ', pos, dir)
#         # print('pos0', pos0)
#         # print_lines_highlight(lines, *pos)
#         if dir == 'right':
#             if (pos[0], pos[1]+1) in region:
#                 pos = (pos[0], pos[1]+1)
#             else:
#                 dir = 'down'
#                 sides += 1
#         elif dir == 'down':
#             if (pos[0]+1, pos[1]) in region:
#                 pos = (pos[0]+1, pos[1])
#             else:
#                 dir = 'left'
#                 sides += 1
#         elif dir == 'left':
#             if (pos[0], pos[1]-1) in region:
#                 pos = (pos[0], pos[1]-1)
#             else:
#                 dir = 'up'
#                 sides += 1
#         elif dir == 'up':
#             if (pos[0]-1, pos[1]) in region:
#                 pos = (pos[0]-1, pos[1])
#             else:
#                 dir = 'right'
#                 sides += 1

#         if pos == pos0 and dir == dir0:
#             sides += 1
#             break

#     return sides * len(region)


def connected_components(neighbors: dict[tuple[float, float], set[tuple[float, float]]]):
    seen = set()

    def component(node):
        nodes = set([node])
        while nodes:
            node = nodes.pop()
            seen.add(node)
            nodes |= neighbors[node] - seen
            yield node
    for node in neighbors:
        if node not in seen:
            yield component(node)


def index_predicate(l: list[Any], f: Callable) -> Optional[int]:
    for i, v in enumerate(l):
        if f(v):
            return i
    return None


def score_region(lines: list[str], region: set[Index]) -> int:
    perimeter: set[tuple[float, float]] = set()
    for row, col in region:
        for new_row, new_col in [
            (row-1, col),
            (row+1, col),
            (row, col-1),
            (row, col+1),
        ]:
            if (new_row, new_col) not in region:
                # perimeter.add(((new_row+row)/2, (new_col+col)/2))
                perimeter.add(((new_row+row+row+row)/4, (new_col+col+col+col)/4))
    pruned_perimeter = deepcopy(perimeter)
    # edges: list[set[tuple[float, float]]] = list()
    # graph: dict[tuple[float, float], set[tuple[float, float]]] = {
    #     pos: set() for pos in perimeter}
    connected_components: list[set[tuple[float, float]]] = [
        {pos} for pos in perimeter]
    for row, col in perimeter:
        if int(row) == row:
            assert int(col) != col
            # if (row+1, col) in perimeter and (row+2, col) in perimeter:
            if (row+1, col) in perimeter:
                # pruned_perimeter.discard(((row+1, col)))
                cc_0_index = index_predicate(
                    connected_components,
                    lambda cc: (row, col) in cc)
                assert cc_0_index is not None
                cc_1_index = index_predicate(
                        connected_components,
                        lambda cc: (row+1, col) in cc)
                assert cc_1_index is not None
                if cc_0_index != cc_1_index:
                    connected_components[cc_0_index].update(connected_components[cc_1_index])
                    del connected_components[cc_1_index]
                
                # cc_0_index = index_predicate(
                #     connected_components,
                #     lambda cc: (row, col) in cc)
                # assert cc_0_index is not None
                # cc_2_index = index_predicate(
                #         connected_components,
                #         lambda cc: (row+2, col) in cc)
                # assert cc_2_index is not None
                # if cc_0_index != cc_2_index:
                #     connected_components[cc_0_index].update(connected_components[cc_2_index])
                #     del connected_components[cc_2_index]
                # graph[(row, col)].add((row+1, col))
                # graph[(row, col)].add((row+2, col))
                # graph[(row+1, col)].add((row, col))
                # graph[(row+1, col)].add((row+2, col))
                # graph[(row+2, col)].add((row, col))
                # graph[(row+2, col)].add((row+1, col))
        elif int(col) == col:
            assert int(row) != row
            # if (row, col+1) in perimeter and (row, col+2) in perimeter:
            if (row, col+1) in perimeter:
                # pruned_perimeter.discard(((row, col+1)))
                cc_0_index = index_predicate(
                    connected_components,
                    lambda cc: (row, col) in cc)
                assert cc_0_index is not None
                cc_1_index = index_predicate(
                        connected_components,
                        lambda cc: (row, col+1) in cc)
                assert cc_1_index is not None
                if cc_0_index != cc_1_index:
                    connected_components[cc_0_index].update(connected_components[cc_1_index])
                    del connected_components[cc_1_index]
                
                # cc_0_index = index_predicate(
                #     connected_components,
                #     lambda cc: (row, col) in cc)
                # assert cc_0_index is not None
                # cc_2_index = index_predicate(
                #         connected_components,
                #         lambda cc: (row, col+2) in cc)
                # assert cc_2_index is not None
                # if cc_0_index != cc_2_index:
                #     connected_components[cc_0_index].update(connected_components[cc_2_index])
                #     del connected_components[cc_2_index]
                # graph[(row, col)].add((row, col+1))
                # graph[(row, col)].add((row, col+2))
                # graph[(row, col+1)].add((row, col))
                # graph[(row, col+1)].add((row, col+2))
                # graph[(row, col+2)].add((row, col))
                # graph[(row, col+2)].add((row, col+1))
        else:
            raise ValueError

    # print()
    # print()
    # print('perimeter:')
    # for row, col in perimeter:
    #     print(f'{row}, {col}')
        
    # print()
    # print('pruned_perimeter')
    # for row, col in pruned_perimeter:
    #     print(f'{row}, {col}')
    
    # print()
    # print('connected_components:')
    # for cc in connected_components:
    #     for row, col in cc:
    #         print(f'{row}, {col}')
    #     print()
        
    # print('graph:', graph)
    # print('connected_components:', [list(cc) for cc in connected_components(graph)])
    # print(pruned_perimeter)
    # return len(pruned_perimeter) * len(region)
    # return len([list(cc) for cc in connected_components(graph)]) * len(region)
    return len(connected_components) * len(region)


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().splitlines()

    # print_lines(lines)
    regions: list[set[Index]] = list()
    for row in range(len(lines)):
        for col in range(len(lines[0])):
            if not any((row, col) in region for region in regions):
                regions.append(get_region(lines, row, col))
    assert sum(len(region) for region in regions) == sum(len(line)
                                                         for line in lines)
    # print('regions:', regions)
    # print('len(regions):', len(regions))
    print(sum(score_region(lines, region) for region in regions))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
