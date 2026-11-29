from __future__ import annotations
from collections import defaultdict
import functools
import itertools
import os
import timeit
from typing import Callable, Final

from traitlets import default
from utils import *
start = timeit.default_timer()

Path = tuple[str, ...]


# +---+---+---+
# | 7 | 8 | 9 |
# +---+---+---+
# | 4 | 5 | 6 |
# +---+---+---+
# | 1 | 2 | 3 |
# +---+---+---+
#     | 0 | A |
#     +---+---+
numeric_keypad_graph = GraphNamedEdges()
numeric_keypad_graph.insert_edge('7', '8', '>')
numeric_keypad_graph.insert_edge('8', '9', '>')
numeric_keypad_graph.insert_edge('4', '5', '>')
numeric_keypad_graph.insert_edge('5', '6', '>')
numeric_keypad_graph.insert_edge('1', '2', '>')
numeric_keypad_graph.insert_edge('2', '3', '>')
numeric_keypad_graph.insert_edge('0', 'A', '>')

numeric_keypad_graph.insert_edge('8', '7', '<')
numeric_keypad_graph.insert_edge('9', '8', '<')
numeric_keypad_graph.insert_edge('5', '4', '<')
numeric_keypad_graph.insert_edge('6', '5', '<')
numeric_keypad_graph.insert_edge('2', '1', '<')
numeric_keypad_graph.insert_edge('3', '2', '<')
numeric_keypad_graph.insert_edge('A', '0', '<')

numeric_keypad_graph.insert_edge('7', '4', 'v')
numeric_keypad_graph.insert_edge('8', '5', 'v')
numeric_keypad_graph.insert_edge('9', '6', 'v')
numeric_keypad_graph.insert_edge('4', '1', 'v')
numeric_keypad_graph.insert_edge('5', '2', 'v')
numeric_keypad_graph.insert_edge('6', '3', 'v')
numeric_keypad_graph.insert_edge('2', '0', 'v')
numeric_keypad_graph.insert_edge('3', 'A', 'v')

numeric_keypad_graph.insert_edge('4', '7', '^')
numeric_keypad_graph.insert_edge('5', '8', '^')
numeric_keypad_graph.insert_edge('6', '9', '^')
numeric_keypad_graph.insert_edge('1', '4', '^')
numeric_keypad_graph.insert_edge('2', '5', '^')
numeric_keypad_graph.insert_edge('3', '6', '^')
numeric_keypad_graph.insert_edge('0', '2', '^')
numeric_keypad_graph.insert_edge('A', '3', '^')


#     +---+---+
#     | ^ | A |
# +---+---+---+
# | < | v | > |
# +---+---+---+
directional_keypad_graph = GraphNamedEdges()
directional_keypad_graph.insert_edge('^', 'A', '>')
directional_keypad_graph.insert_edge('<', 'v', '>')
directional_keypad_graph.insert_edge('v', '>', '>')

directional_keypad_graph.insert_edge('A', '^', '<')
directional_keypad_graph.insert_edge('v', '<', '<')
directional_keypad_graph.insert_edge('>', 'v', '<')

directional_keypad_graph.insert_edge('^', 'v', 'v')
directional_keypad_graph.insert_edge('A', '>', 'v')

directional_keypad_graph.insert_edge('v', '^', '^')
directional_keypad_graph.insert_edge('>', 'A', '^')


NUMERIC_NODES: Final[frozenset[str]] = frozenset(
    {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A'})
DIRECTIONAL_NODES: Final[frozenset[str]] = frozenset({'^', 'v', '<', '>', 'A'})

assert set(numeric_keypad_graph.neighbors.keys()) == set(NUMERIC_NODES)
assert set(directional_keypad_graph.neighbors.keys()) == set(DIRECTIONAL_NODES)


def str_path(path: Path) -> str:
    return ''.join(path)


def str_paths(paths: tuple[Path, ...]) -> str:
    return str(tuple(map(str_path, paths)))


def paths_product(paths: tuple[tuple[Path, ...], ...]) -> tuple[Path, ...]:
    # print()
    # print(str_paths(paths[0]))
    # s = paths[0][0][0]
    # assert type(s) == str
    # assert len(s) == 1
    # print(len(paths))
    assert len(paths) > 0
    if len(paths) == 1:
        return paths[0]
    # return tuple(map(lambda path_pairs: tuple(flatten(path_pairs)), itertools.product(*paths)))
    ret: list[Path] = list()
    for prefix in paths_product(paths[:-1]):
        for suffix in paths[-1]:
            ret.append(prefix + suffix)
    return tuple(ret)

# def paths_product(paths: tuple[tuple[Path, ...], ...]) -> Generator[Path]:
#     for path_pairs in itertools.product(*paths):
#         yield tuple(flatten(path_pairs))


def keep_only_min_and_indistinguishable_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    min_len = min(map(len, paths))
    paths = tuple(filter(lambda path: len(path) == min_len, paths))
    # only return one path for each start and end, throw away the rest
    start_end_to_path: dict[tuple[str, str], list[Path]] = defaultdict(list)
    for path in paths:
        start_end_to_path[(path[0], path[-1])].append(path)
    # sorted so we keep the canonical path
    paths = tuple(sorted(paths)[0] for paths in start_end_to_path.values())
    # print(f'len(ret): {len(ret)}, len(ret[0]): {len(ret[0])}')
    return paths

# def get_paths_pair_to_get_paths_vec(
#     get_paths_pair: Callable[[str, str], tuple[Path, ...]],
#     nodes: Path
# ) -> tuple[Path, ...]:
#     # ) -> Generator[Path]:
#     pair_paths: list[tuple[Path, ...]] = list()
#     for l, r in itertools.pairwise(nodes):
#         pair_paths.append(get_paths_pair(l, r))
#     return paths_product(tuple(pair_paths))


def get_paths_graph(graph: GraphNamedEdges, source: str, target: str) -> tuple[Path, ...]:
    # this is probably correct even if you return only the minimal paths
    # # but for now just return all paths
    # do minimal paths
    assert source in graph.neighbors
    assert target in graph.neighbors
    ret: list[Path] = list()
    for length in itertools.count():
        for path in itertools.product(['^', 'v', '<', '>'], repeat=length):
            node = source
            for edge in path:
                if edge not in graph.neighbors[node]:
                    # trying to go off screen
                    break
                node = graph.neighbors[node][edge]
                assert node in graph.neighbors
            else:  # no break
                if node == target:
                    ret.append(path + ('A',))

        if len(ret) != 0:
            break

    for path in ret:
        for direction in path:
            assert direction in DIRECTIONAL_NODES
    return keep_only_min_and_indistinguishable_paths(tuple(ret))
    min_len = min(map(len, ret))
    return tuple(filter(lambda path: len(path) == min_len, ret))
    # return tuple(ret)

# def get_paths_numeric(source: str, target: str) -> tuple[Path, ...]:
#     # this is probably correct even if you return only the minimal paths
#     # # but for now just return all paths
#     # do minimal paths
#     assert source in numeric_keypad_graph.neighbors
#     assert target in numeric_keypad_graph.neighbors
#     ret: list[Path] = list()
#     for length in itertools.count():
#         for path in itertools.product(['^', 'v', '<', '>'], repeat=length):
#             node = source
#             for edge in path:
#                 if edge not in numeric_keypad_graph.neighbors[node]:
#                     # trying to go off screen
#                     break
#                 node = numeric_keypad_graph.neighbors[node][edge]
#                 assert node in numeric_keypad_graph.neighbors
#             else:  # no break
#                 if node == target:
#                     ret.append(path + ('A',))

#         if len(ret) != 0:
#             break

#     for path in ret:
#         for direction in path:
#             assert direction in DIRECTIONAL_NODES
#     return keep_only_min_and_indistinguishable_paths(tuple(ret))
#     min_len = min(map(len, ret))
#     return tuple(filter(lambda path: len(path) == min_len, ret))
#     # return tuple(ret)


# def get_paths_directional(source: str, target: str) -> tuple[Path, ...]:
#     # this is probably correct even if you return only the minimal paths
#     # # but for now just return all paths
#     # do minimal paths
#     assert source in directional_keypad_graph.neighbors
#     assert target in directional_keypad_graph.neighbors
#     ret: list[Path] = list()
#     for length in itertools.count():
#         for path in itertools.product(['^', 'v', '<', '>'], repeat=length):
#             node = source
#             for edge in path:
#                 if edge not in directional_keypad_graph.neighbors[node]:
#                     # trying to go off screen
#                     break
#                 node = directional_keypad_graph.neighbors[node][edge]
#                 assert node in directional_keypad_graph.neighbors
#             else:  # no break
#                 if node == target:
#                     ret.append(path + ('A',))

#         if len(ret) != 0:
#             break

#     for path in ret:
#         for direction in path:
#             assert direction in DIRECTIONAL_NODES
#     # return keep_only_min_and_indistinguishable_paths(tuple(ret))
#     min_len = min(map(len, ret))
#     return tuple(filter(lambda path: len(path) == min_len, ret))
#     # return tuple(ret)


@functools.cache
# def get_paths(depth: int, source: str, target: str) -> tuple[Path, ...]:
def get_paths(depth: int, target_path: Path) -> tuple[Path, ...]:
    # print(depth, len(target_path))
    assert len(target_path) > 1
    if len(target_path) > 2:
        pivot = len(target_path)//2
        # ret = tuple(flatten(itertools.product(
        #     get_paths(depth, target_path[:pivot+1]),
        #     get_paths(depth, target_path[pivot:]))))
        return keep_only_min_and_indistinguishable_paths(paths_product((
            get_paths(depth, target_path[:pivot+1]),
            get_paths(depth, target_path[pivot:]))))

    source, target = target_path
    # print('depth:', depth)
    # if TARGET_DEPTH == 0:
    #     assert depth == 0
    #     return get_paths_graph(numeric_keypad_graph, source, target)

    assert TARGET_DEPTH > 0
    super_paths: tuple[tuple[str, ...], ...]
    if depth == TARGET_DEPTH:
        assert source in NUMERIC_NODES
        assert target in NUMERIC_NODES
        super_paths = get_paths_graph(numeric_keypad_graph, source, target)
        # super_paths = get_paths_numeric(source, target)
    elif depth == 0:
        assert source in DIRECTIONAL_NODES
        assert target in DIRECTIONAL_NODES
        return keep_only_min_and_indistinguishable_paths(get_paths_graph(directional_keypad_graph, source, target))
        # return keep_only_min_and_indistinguishable_paths(get_paths_directional(source, target))
    else:
        assert source in DIRECTIONAL_NODES
        assert target in DIRECTIONAL_NODES
        super_paths = get_paths_graph(
            directional_keypad_graph, source, target)
        # super_paths = get_paths_directional(
        #     source, target)

    # ret: tuple[Path, ...] = tuple(flatten([
    #     get_paths_pair_to_get_paths_vec(
    #         lambda l, r: get_paths(depth-1, (l, r)),
    #         ('A',) + super_path)
    #     for super_path in super_paths]))

    ret: tuple[Path, ...] = tuple(flatten([
        get_paths(
            depth-1,
            ('A',) + super_path)
        for super_path in super_paths]))

    return keep_only_min_and_indistinguishable_paths(ret)


TARGET_DEPTH = 14
# 13: 2108179488
# 14: 5244296788


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        codes = f.read().splitlines()

    # for target_depth in range(3, 16):
    #     global TARGET_DEPTH
    #     TARGET_DEPTH= target_depth
    #     start = timeit.default_timer()
    #     s = 0
    #     for code in codes:
    #         # unproducted: tuple[tuple[Path, ...], ...] = tuple(
    #         #     get_paths(target_depth, l, r)
    #         #     for l, r in itertools.pairwise('A' + code))
    #         # paths: tuple[Path, ...] = tuple(paths_product(unproducted))
    #         paths = get_paths(TARGET_DEPTH, tuple('A' + code))
    #         min_len = min(map(len, paths))
    #         paths = tuple(filter(lambda path: len(path) == min_len, paths))
    #         s += min_len * int(code[:-1])
    #     end = timeit.default_timer()
    #     print(f'{target_depth}, {end-start}')

    s = 0
    for code in codes:
        print()
        print('code:', code)
        # unproducted: tuple[tuple[Path, ...], ...] = tuple(
        #     get_paths(TARGET_DEPTH, l, r)
        #     for l, r in itertools.pairwise('A' + code))
        # paths: tuple[Path, ...] = tuple(paths_product(unproducted))
        paths = get_paths(TARGET_DEPTH, tuple('A' + code))
        min_len = min(map(len, paths))
        paths = tuple(filter(lambda path: len(path) == min_len, paths))

        # for pair_paths in unproducted:
        #     print(str_paths(pair_paths))
        # print('paths:', str_paths(paths[:5]))

        print(f'{min_len} * {int(code[:-1])}')
        s += min_len * int(code[:-1])
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)

# scalene 2024/21/pt2.py
