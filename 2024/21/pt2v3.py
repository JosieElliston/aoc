from __future__ import annotations
from collections import defaultdict
import functools
import itertools
import os
import timeit
from typing import Final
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


# _all_paths: dict[tuple[str, ...] | tuple[Path, ...], Path] = dict()
_all_paths: dict[Path, Path] = dict()
_depth: dict[Path, int] = dict()
_length: dict[Path, int] = dict()
_first_char: dict[Path, str] = dict()
_last_char: dict[Path, str] = dict()
_deeper: dict[Path, tuple[Path, ...]] = dict()


class Path:
    def __init__(self, vals: tuple[str, ...] | tuple[Path, ...]) -> None:
        assert len(vals) != 0
        self.vals = vals
        self._hash = hash(vals)
        if type(vals[0]) == str:
            for val in self.vals:
                assert type(val) == str
                # TODO: should maybe be in just DIRECTIONAL_NODES but i need to think about how to pass the initial code into get_paths
                assert val in DIRECTIONAL_NODES  # | NUMERIC_NODES
        else:
            assert type(vals[0]) == Path
            child_depth = vals[0].depth()
            for val in self.vals[1:]:
                assert type(val) == Path
                assert val.depth() == child_depth

    @staticmethod
    def new(vals: tuple[str, ...] | tuple[Path, ...]) -> Path:
        global _all_paths
        path = Path(vals)
        if path not in _all_paths:
            _all_paths[path] = path
        return _all_paths[path]

    # i think this is just for debugging
    def depth(self) -> int:
        if self not in _depth:
            if type(self.vals[0]) == str:
                _depth[self] = 0
            else:
                assert type(self.vals[0]) == Path
                _depth[self] = self.vals[0].depth() + 1
        return _depth[self]

    def length(self) -> int:
        if self not in _length:
            if type(self.vals[0]) == str:
                _length[self] = len(self.vals)
            else:
                s = 0
                for val in self.vals:
                    assert type(val) == Path
                    s += val.length()
                _length[self] = s
        return _length[self]

    def first_char(self) -> str:
        if self not in _first_char:
            if type(self.vals[0]) == str:
                _first_char[self] = self.vals[0]
            else:
                assert type(self.vals[0]) == Path
                _first_char[self] = self.vals[0].first_char()
        return _first_char[self]

    def last_char(self) -> str:
        if self not in _last_char:
            if type(self.vals[-1]) == str:
                _last_char[self] = self.vals[-1]
            else:
                assert type(self.vals[-1]) == Path
                _last_char[self] = self.vals[-1].last_char()
        return _last_char[self]

    def deeper(self) -> tuple[Path, ...]:
        # returns all min paths that are as though self is deeper
        if self not in _deeper:
            if type(self.vals[0]) == str:
                # if len(self.vals) == 1:
                #     return (Path.new((self,)),)
                pairwise_paths: list[tuple[Path, ...]] = list()
                for l, r in itertools.pairwise(('A',) + self.vals):
                    assert type(l) == str
                    assert type(r) == str
                    pairwise_paths.append(get_paths_graph(False, l, r))
                _deeper[self] = paths_product(tuple(pairwise_paths))
            else:
                pairwise_paths = list()
                for val in self.vals:
                    assert type(val) == Path
                    pairwise_paths.append(val.deeper())
                ret = paths_product(tuple(pairwise_paths))
                # TODO: this is weird
                # if ret[0].depth() > 2:
                ret = keep_only_min_and_indistinguishable_paths(ret)
                _deeper[self] = ret
        return _deeper[self]

        # return paths_product(tuple(pairwise_paths))
        # return keep_only_min_and_indistinguishable_paths(paths_product(tuple(ret)))

    def __eq__(self, other: object) -> bool:
        if type(other) is not Path:
            return False
        # assert self.depth() == other.depth()
        return self.vals == other.vals

    def __hash__(self) -> int:
        return self._hash
        # return hash(self.vals)

    def __repr__(self) -> str:
        # return f'(d: {self.depth}, v: {self.vals})'
        if type(self.vals[0]) == str:
            return f'(d: 0, v: {"".join(map(str, self.vals))})'
        else:
            # return f'(d: {self.depth()}, v: {tuple(val.depth() for val in self.vals)})'
            return f'(d: {self.depth()}, v: {self.vals})'


def paths_product(paths: tuple[tuple[Path, ...], ...]) -> tuple[Path, ...]:
    # returns paths of higher depth
    assert len(paths) > 0
    depth = paths[0][0].depth()
    # length = paths[0][0].length()
    # TODO: maybe also check length here
    for path_something in paths:
        for path in path_something:
            assert path.depth() == depth
    del path_something, path

    if len(paths) == 1:
        # TODO: possibly this should increase the depth
        # return paths[0]
        ret: tuple[Path, ...] = tuple(Path.new((path,)) for path in paths[0])
        # assert all(paths[0])
        # assert ret.depth() == paths[0].depth()+1
        for path in ret:
            assert path.depth() == depth+1
        return ret
    # paths = list(paths)
    # for i in range(1, len(paths)-1):
    #     paths[i] = (paths[i][0],)
    # paths = tuple(paths)
    ret = tuple(map(
        Path.new,
        itertools.product(*paths)))
    for path in ret:
        assert path.depth() == depth+1
    # TODO: this may be incorrect
    # return keep_only_min_and_indistinguishable_paths(ret)
    return ret
    # ret: list[Path] = list()
    # for prefix in paths_product(paths[:-1]):
    #     for suffix in paths[-1]:
    #         # TODO: is this keeping the depths the same across children correctly?
    #         # possibly it works only because pruning paths seems to keep <= 2 paths
    #         ret.append(prefix + suffix)
    # return tuple(ret)

# def paths_product(paths: tuple[tuple[Path, ...], ...]) -> Generator[Path]:
#     for path_pairs in itertools.product(*paths):
#         yield tuple(flatten(path_pairs))


def keep_only_min_and_indistinguishable_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    min_len = min(map(lambda path: path.length(), paths))
    paths = tuple(filter(lambda path: path.length() == min_len, paths))
    # for path in paths:
    #     assert path.last_char() == 'A'
    # # TODO: this is weird
    # if type(paths[0].vals[0]) == str:
    #     return paths
    # only return one path for each start and end, throw away the rest
    start_end_to_path: dict[str, list[Path]] = defaultdict(list)
    for path in paths:
        start_end_to_path[path.first_char()].append(path)
    # sorted so we keep the canonical path
    paths = tuple(
        sorted(paths, key=hash)[0]
        # sorted(paths, key=lambda path: min(
        #     map(lambda p: p.length(), path.deeper())))[0]
        for paths in start_end_to_path.values())
    # print(f'len(ret): {len(ret)}, len(ret[0]): {len(ret[0])}')
    return paths


def get_paths_graph(numeric: bool, source: str, target: str) -> tuple[Path, ...]:
    if numeric:
        graph = numeric_keypad_graph
    else:
        graph = directional_keypad_graph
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
    # return keep_only_min_and_indistinguishable_paths(tuple(ret)) this makes it broken
    # assert all(len(path) >= 2 for path in ret)
    min_len = min(map(len, ret))
    ret = list(filter(lambda path: len(path) == min_len, ret))
    
    # this is important for correctness when pruning and not just speed
    min_changes = min(sum(
        l != r for l, r in itertools.pairwise(path)) for path in ret)
    ret = list(filter(
        lambda path: sum(
            l != r for l, r in itertools.pairwise(path)) == min_changes,
        ret))
    return tuple(map(Path.new, ret))


TARGET_DEPTH = 2
# 13: 2108179488
# 14: 5244296788

def main() -> None:
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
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

    a = Path.new(('<', '>', '>',))
    b = Path.new(('<', '>', '>',))
    c = Path.new(('<', '>', '>',))
    assert a is b
    assert a is c
    assert b is a
    assert b is c
    assert c is a
    assert c is b
    del a, b, c

    s = 0
    for code in codes:
        print()
        print('code:', code)
        print('len(_all_paths):', len(_all_paths))
        # print('_all_paths:', _all_paths)

        # init_path = graph_numeric('A' + code)
        paths = paths_product(tuple(map(
            lambda pair: get_paths_graph(True, *pair),
            itertools.pairwise('A'+code))))
        # for path in paths:
        #     print(path)
        print('len(paths):', len(paths))
        for depth in range(TARGET_DEPTH):
            print('depth:', depth)
            paths = tuple(flatten(tuple(
                path.deeper()
                for path in paths)))
            print('len(paths):', len(paths))
            # if type(paths[0].vals[0]) != str and paths[0].depth() > 2:
            #     paths = keep_only_min_and_indistinguishable_paths(paths)

        min_len = min(map(
            lambda path: path.length(),
            paths))
        paths = tuple(filter(
            lambda path: path.length() == min_len,
            paths))

        print(f'{min_len} * {int(code[:-1])}')
        s += min_len * int(code[:-1])
    print(s)
    if TARGET_DEPTH == 2:
        assert s == 126384


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)

# scalene 2024/21/pt2v3.py
