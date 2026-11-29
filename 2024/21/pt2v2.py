from __future__ import annotations
from collections import defaultdict
import functools
import itertools
import os
import timeit
from typing import Final

from cycler import V
from utils import *
start = timeit.default_timer()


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

# TODO: i think that depth=0 should be the numeric keypad and that depth=TARGET_DEPTH should be the leaf nodes
# so children have to be lazily allocated?

# TODO: possibly a path shouldn't even have a depth

# TODO: possible all_paths: bidict[Path, int]

# maybe return a PathIndex in the future

# all_paths: set[Path] = set()
# all_paths: dict[Path, Path] = dict()
all_paths: dict[int, dict[tuple[str, ...] | tuple[Path, ...], Path]] = dict()


class Path:
    # depth: int
    # vals: tuple[str | Path, ...]

    def __init__(self, depth: int, vals: tuple[str, ...] | tuple[Path, ...]) -> None:
        self.depth = depth
        self.vals = vals

        assert 0 <= self.depth <= TARGET_DEPTH
        if self.depth == 0:
            for val in self.vals:
                assert type(val) == str
                # TODO: should maybe be in just DIRECTIONAL_NODES but i need to think about how to pass the initial code into get_paths
                assert val in DIRECTIONAL_NODES | NUMERIC_NODES
        else:
            for val in self.vals:
                assert type(val) == Path
                assert val.depth == self.depth-1

    @staticmethod
    def new(depth: int, vals: tuple[str, ...] | tuple[Path, ...]) -> Path:
        path = Path(depth, vals)
        if depth not in all_paths:
            all_paths[depth] = dict()
        if vals not in all_paths[depth]:
            all_paths[depth][vals] = path
        return all_paths[depth][vals]
        # get value by identity from a set
        # return {path}.intersection(all_paths).pop()

    def increased_depth(self) -> Path:
        if self.depth == 0:
            return Path.new(
                self.depth+1,
                tuple(map(
                    lambda s: Path.new(0, (s,)), # type: ignore
                    self.vals)))
        else:
            return Path.new(
                self.depth+1,
                tuple(map(lambda path: path.increased_depth(), self.vals)))  # type: ignore

    @staticmethod
    def from_depth_literal(depth: int, literal: str) -> Path:
        if depth == 0:
            return Path.new(0, (literal,))
        return Path.from_depth_literal(depth-1, literal).increased_depth()

    # TODO: cache this (possibly in __post_init__)
    def length(self) -> int:
        if self.depth == 0:
            return len(self.vals)
        else:
            return sum(val.length() for val in self.vals)  # type: ignore
    
    def extract_literal(self) -> str:
        # this is extra cursed
        assert len(self.vals) == 1
        if self.depth == 0:
            assert type(self.vals[0]) == str
            return self.vals[0]
        else:
            assert type(self.vals[0]) == Path
            return self.vals[0].extract_literal()
        

    def __add__(self, other: Path) -> Path:
        assert self.depth == other.depth
        return Path.new(self.depth, self.vals + other.vals)  # type: ignore

    def __eq__(self, other: object) -> bool:
        if type(other) is not Path:
            return False
        assert self.depth == other.depth
        return self.vals == other.vals

    def __hash__(self) -> int:
        return hash((self.depth, self.vals))

    def __repr__(self) -> str:
        # return f'(d: {self.depth}, v: {self.vals})'
        if self.depth == 0:
            return f'(d: {self.depth}, v: {self.vals})'
        else:
            return f'(d: {self.depth}, v: {tuple(val.depth for val in self.vals)})' # type: ignore

    # def __len__(self) -> int:
    #     # raise ValueError
    #     return self.length()


def paths_product(paths: tuple[tuple[Path, ...], ...]) -> tuple[Path, ...]:
    # returns paths of higher depth
    assert len(paths) > 0
    if len(paths) == 1:
        return tuple(map(lambda path: path.increased_depth(), paths[0]))
    # return tuple(map(lambda path_pairs: tuple(flatten(path_pairs)), itertools.product(*paths)))
    ret: list[Path] = list()
    for prefix in paths_product(paths[:-1]):
        for suffix in paths[-1]:
            ret.append(prefix + suffix.increased_depth())
    return tuple(ret)

# def paths_product(paths: tuple[tuple[Path, ...], ...]) -> Generator[Path]:
#     for path_pairs in itertools.product(*paths):
#         yield tuple(flatten(path_pairs))


def keep_only_min_and_indistinguishable_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    min_len = min(map(lambda path: path.length(), paths))
    paths = tuple(filter(lambda path: path.length() == min_len, paths))
    # only return one path for each start and end, throw away the rest
    start_end_to_path: dict[tuple[Path | str, Path | str],
                            list[Path]] = defaultdict(list)
    for path in paths:
        start_end_to_path[(path.vals[0], path.vals[-1])].append(path)
    # sorted so we keep the canonical path
    paths = tuple(
        sorted(paths, key=lambda path: path.vals)[0]
        for paths in start_end_to_path.values())
    # print(f'len(ret): {len(ret)}, len(ret[0]): {len(ret[0])}')
    return paths


def get_paths_graph(numeric: bool, source: str, target: str) -> tuple[Path, ...]:
    if numeric:
        graph = numeric_keypad_graph
        depth = TARGET_DEPTH
    else:
        graph = directional_keypad_graph
        depth = 0
    # this is probably correct even if you return only the minimal paths
    # # but for now just return all paths
    # do minimal paths
    assert source in graph.neighbors
    assert target in graph.neighbors
    ret: list[tuple[str, ...]] = list()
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
    # return keep_only_min_and_indistinguishable_paths(tuple(ret)) # this makes it broken
    assert all(len(path) >= 2 for path in ret)
    min_len = min(map(len, ret))
    ret = list(filter(lambda path: len(path) == min_len, ret))
    return tuple(map(
        lambda path_tup: functools.reduce(
            lambda l, r: l+r,
            map(
                lambda literal: Path.from_depth_literal(depth, literal), path_tup)),
        ret))
    # return tuple(ret)


# def get_paths(depth: int, target_path: tuple[str, ...]) -> tuple[Path, ...]:
#     # returns the possible paths that generate that path at a lower depth
#     # depth = target_path.depth
#     assert depth != 0
#     # if len(target_path.vals) > 2:
#     #     pivot = len(target_path.vals)//2
#     #     return keep_only_min_and_indistinguishable_paths(paths_product((
#     #         get_paths(Path.new(target_path.depth, target_path.vals[:pivot+1])),
#     #         get_paths(Path.new(target_path.depth, target_path.vals[pivot:])))))
#     if len(target_path) > 2:
#         pivot = len(target_path)//2
#         return keep_only_min_and_indistinguishable_paths(paths_product((
#             get_paths(depth, target_path[:pivot+1]),
#             get_paths(depth, target_path[pivot:]))))

#     assert len(target_path) == 2
#     source, target = target_path
#     assert type(source) == Path
#     assert type(target) == Path
#     # print('depth:', depth)

#     assert TARGET_DEPTH > 0
#     super_paths: tuple[Path, ...]
#     if depth == TARGET_DEPTH:
#         assert source in NUMERIC_NODES
#         assert target in NUMERIC_NODES
#         super_paths = get_paths_graph(True, source, target)
#         # super_paths = get_paths_numeric(source, target)
#     elif depth == 0:
#         assert source in DIRECTIONAL_NODES
#         assert target in DIRECTIONAL_NODES
#         return keep_only_min_and_indistinguishable_paths(get_paths_graph(False, source, target))
#         # return keep_only_min_and_indistinguishable_paths(get_paths_directional(source, target))
#     else:
#         assert source in DIRECTIONAL_NODES
#         assert target in DIRECTIONAL_NODES
#         super_paths = get_paths_graph(
#             False, source, target)
#         # super_paths = get_paths_directional(
#         #     source, target)

#     # ret: tuple[Path, ...] = tuple(flatten([
#     #     get_paths_pair_to_get_paths_vec(
#     #         lambda l, r: get_paths(depth-1, (l, r)),
#     #         ('A',) + super_path)
#     #     for super_path in super_paths]))
#     assert all(super_path.depth == depth-1 for super_path in super_paths)
#     ret: tuple[Path, ...] = tuple(flatten([
#         get_paths(
#             # Path.new(super_path.depth, ('A',) + super_path.vals)) # TODO: need to make a
#             Path.from_depth_literal(super_path.depth, 'A') + super_path)
#         for super_path in super_paths]))

#     return keep_only_min_and_indistinguishable_paths(ret)
def get_paths(target_path: Path) -> tuple[Path, ...]:
    # returns the possible paths that generate that path at a lower depth
    depth = target_path.depth
    # target_path: tuple[str, ...] | tuple[Path, ...] = target_path_input.vals
    assert depth != 0
    if len(target_path.vals) > 2:
        pivot = len(target_path.vals)//2
        return keep_only_min_and_indistinguishable_paths(paths_product((
            get_paths(Path.new(target_path.depth, target_path.vals[:pivot+1])),
            get_paths(Path.new(target_path.depth, target_path.vals[pivot:])))))

    assert len(target_path.vals) == 2
    source, target = target_path.vals
    assert type(source) == Path
    assert type(target) == Path
    # print('depth:', depth)

    assert TARGET_DEPTH > 0
    super_paths: tuple[Path, ...]
    if depth == TARGET_DEPTH:
        source = source.extract_literal()
        target = target.extract_literal()
        assert source in NUMERIC_NODES
        assert target in NUMERIC_NODES
        super_paths = get_paths_graph(True, source, target)
        # super_paths = get_paths_numeric(source, target)
    elif depth == 0:
        assert source in DIRECTIONAL_NODES
        assert target in DIRECTIONAL_NODES
        return keep_only_min_and_indistinguishable_paths(get_paths_graph(False, source, target))
        # return keep_only_min_and_indistinguishable_paths(get_paths_directional(source, target))
    else:
        assert source in DIRECTIONAL_NODES
        assert target in DIRECTIONAL_NODES
        super_paths = get_paths_graph(
            False, source, target)
        # super_paths = get_paths_directional(
        #     source, target)

    # ret: tuple[Path, ...] = tuple(flatten([
    #     get_paths_pair_to_get_paths_vec(
    #         lambda l, r: get_paths(depth-1, (l, r)),
    #         ('A',) + super_path)
    #     for super_path in super_paths]))
    
    # TODO: maybe this should be depth-1?
    assert all(super_path.depth == depth-1 for super_path in super_paths)
    ret: tuple[Path, ...] = tuple(flatten([
        get_paths(
            # Path.new(super_path.depth, ('A',) + super_path.vals)) # TODO: need to make a
            Path.from_depth_literal(super_path.depth, 'A') + super_path)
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

    a = Path.new(0, ('<', '>', '>',))
    b = Path.new(0, ('<', '>', '>',))
    c = Path.new(0, ('<', '>', '>',))
    assert a is b
    assert a is c
    assert b is a
    assert b is c
    assert c is a
    assert c is b
    # for key, value in all_paths.items():
    #     assert key is value
    #     assert value is key

    s = 0
    for code in codes:
        print()
        print('code:', code)
        # unproducted: tuple[tuple[Path, ...], ...] = tuple(
        #     get_paths(TARGET_DEPTH, l, r)
        #     for l, r in itertools.pairwise('A' + code))
        # paths: tuple[Path, ...] = tuple(paths_product(unproducted))
        paths = get_paths(functools.reduce(
            lambda l, r: l+r,
            (Path.from_depth_literal(TARGET_DEPTH, literal) for literal in 'A' + code)))
        # paths = get_paths(TARGET_DEPTH, tuple('A' + code))
        min_len = min(map(lambda path: path.length(), paths))
        paths = tuple(filter(lambda path: path.length() == min_len, paths))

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
