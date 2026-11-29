from __future__ import annotations
import functools
import itertools
import os
import timeit
from typing import Callable, Final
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

# @functools.cache
def paths_product(paths: tuple[tuple[Path, ...], ...]) -> tuple[Path, ...]:
    s = paths[0][0][0]
    assert type(s) == str
    assert len(s) == 1

    assert len(paths) > 0
    if len(paths) == 1:
        return paths[0]
    ret: list[Path] = list()
    for prefix in paths_product(paths[:-1]):
        for suffix in paths[-1]:
            ret.append(prefix + suffix)
    return tuple(ret)


# def get_paths_pair_to_get_paths_vec(
#     get_paths_pair: Callable[[str, str], tuple[Path, ...]]
# ) -> Callable[list[str], tuple[Path, ...]]:
def get_paths_pair_to_get_paths_vec(
    get_paths_pair: Callable[[str, str], tuple[Path, ...]],
    nodes: Path
) -> tuple[Path, ...]:
    pair_paths: list[tuple[Path, ...]] = list()
    for l, r in itertools.pairwise(nodes):
        pair_paths.append(get_paths_pair(l, r))
    return paths_product(tuple(pair_paths))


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

    return tuple(ret)
# def get_paths_numeric(source: str, target: str) -> tuple[Path, ...]:
#     # this is probably correct even if you return only the minimal paths
#     # # but for now just return all paths
#     # do minimal paths
#     assert source in NUMERIC_NODES
#     assert target in NUMERIC_NODES
#     ret: list[Path] = list()
#     for length in itertools.count(1):
#         for path in itertools.product(['^', 'v', '<', '>'], repeat=length):
#             node = source
#             for edge in path:
#                 if edge not in numeric_keypad_graph.neighbors[node]:
#                     # trying to go off screen
#                     break
#                 node = numeric_keypad_graph.neighbors[node][edge]
#                 assert node in NUMERIC_NODES
#             else:  # no break
#                 if node == target:
#                     ret.append(path + ('A',))

#         if len(ret) != 0:
#             break

#     for path in ret:
#         for direction in path:
#             assert direction in DIRECTIONAL_NODES

#     return tuple(ret)


# def get_paths_directional(source: str, target: str) -> tuple[Path, ...]:
#     # probably won't be correct if return only minimal paths
#     # but i'll do minimal paths for now
#     assert source in DIRECTIONAL_NODES
#     assert target in DIRECTIONAL_NODES
#     ret: list[Path] = list()

#     for path in ret:
#         for direction in path:
#             assert direction in DIRECTIONAL_NODES
#     raise NotImplemented
#     return ret

# def get_paths_pair(depth: int, source: str, target: str) -> tuple[Path, ...]:
#     assert source in NUMERIC_NODES
#     assert target in NUMERIC_NODES
#     if depth == 0:
#         return get_paths_numeric(source, target)
#     ret: list[Path] = list()
#     for super_path in get_paths_pair(depth-1, source, target):
#         paths: list[Path] = list()
#         for l, r in itertools.pairwise(super_path):
#             new_paths: list[Path] = list()
#             for extension in get_paths_directional(l, r):
#                 for path in paths:
#                     # TODO: possibly + ('A',)
#                     new_paths.append(path + extension)
#             paths = new_paths
#         ret.extend(paths)
#     return tuple(ret)

# # TODO: this should be recursive on target_path
# def get_paths_path(depth: int, target_path: Path) -> tuple[Path, ...]:
#     for node in target_path:
#         assert node in NUMERIC_NODES

#     ret: list[Path] = list()
#     for l, r in itertools.pairwise(target_path):
#         new_ret: list[Path] = list()
#         for extension in get_paths_pair(depth, l, r):
#             for path in ret:
#                 # TODO: possibly + ('A',)
#                 new_ret.append(path + extension)
#         ret = new_ret
#     return tuple(ret)

@functools.cache
def get_paths(depth: int, source: str, target: str) -> tuple[Path, ...]:
    # if depth == TARGET_DEPTH:
    #     assert source in NUMERIC_NODES
    #     assert target in NUMERIC_NODES
    #     ret: list[Path] = list()
    #     for path in get_paths_graph(numeric_keypad_graph, source, target)
    #     return tuple(ret)
    # return get_paths_numeric(source, target)
    # return paths_product(tuple(get_paths(depth-1, l, r)
    #                     for l, r in itertools.pairwise('A' + get_paths_graph(numeric_keypad_graph, ))))
    # return get_paths_graph(numeric_keypad_graph, source, target)
    # assert source in DIRECTIONAL_NODES
    # assert target in DIRECTIONAL_NODES
    if TARGET_DEPTH == 0:
        assert depth == 0
        return get_paths_graph(numeric_keypad_graph, source, target)

    assert TARGET_DEPTH > 0
    super_paths: tuple[tuple[str, ...], ...]
    if depth == TARGET_DEPTH:
        assert source in NUMERIC_NODES
        assert target in NUMERIC_NODES
        super_paths = get_paths_graph(numeric_keypad_graph, source, target)
    elif depth == 0:
        assert source in DIRECTIONAL_NODES
        assert target in DIRECTIONAL_NODES
        return get_paths_graph(directional_keypad_graph, source, target)
    else:
        assert source in DIRECTIONAL_NODES
        assert target in DIRECTIONAL_NODES
        # super_paths = get_paths(depth-1, source, target)
        super_paths = get_paths_graph(directional_keypad_graph, source, target)
    # ret: list[tuple[Path, ...]] = list()
    # ret: list[Path] = list()
    # for super_path in super_paths:
    #     pair_paths: list[tuple[Path, ...]] = list()
    #     # TODO: possibly ('A',) + super_path
    #     for l, r in itertools.pairwise(super_path):
    #         # pair_path.append(get_paths_directional(l, r))
    #         # pair_paths.append(get_paths_graph(directional_keypad_graph, l, r))
    #         pair_paths.append(get_paths(depth-1, l, r))
    #     ret.extend(paths_product(tuple(pair_paths)))

    ret: tuple[Path, ...] = tuple(flatten([
        get_paths_pair_to_get_paths_vec(
            lambda l, r: get_paths(depth-1, l, r),
            ('A',)+super_path)
        for super_path in super_paths]))

    min_len = min(map(len, ret))
    # TODO: should maybe have easing like <= min_len+2
    return tuple(filter(lambda path: len(path) <= min_len, ret))
    # return tuple(ret)
    # ret: list[Path] = list()
    # for super_path in get_paths(depth-1, source, target):
    #     paths: list[Path] = list()
    #     for l, r in itertools.pairwise(super_path):
    #         new_paths: list[Path] = list()
    #         for extension in get_paths_directional(l, r):
    #             for path in paths:
    #                 # TODO: possibly + ('A',)
    #                 new_paths.append(path + extension)
    #         paths = new_paths
    #     ret.extend(paths)
    # return tuple(ret)


TARGET_DEPTH = 2


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        codes = f.read().splitlines()

    # print()
    # paths = get_paths(TARGET_DEPTH, 'A', '0')
    # print('paths:', str_paths(paths))
    # min_len = min(map(len, paths))

    s = 0
    for code in codes:
        print()
        print('code:', code)
        unproducted: tuple[tuple[Path, ...], ...] = tuple(
            get_paths(TARGET_DEPTH, l, r)
            for l, r in itertools.pairwise('A' + code))
        paths: tuple[Path, ...] = paths_product(unproducted)
        min_len = min(map(len, paths))
        paths = tuple(filter(lambda path: len(path) == min_len, paths))

        for pair_paths in unproducted:
            print(str_paths(pair_paths))
        print('paths:', str_paths(paths[:5]))
        print(f'{min_len} * {int(code[:-1])}')
        s += min_len * int(code[:-1])
    print(s)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
