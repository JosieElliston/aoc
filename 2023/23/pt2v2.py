from __future__ import annotations
from dataclasses import dataclass
import os
from typing import Optional
import sys
sys.setrecursionlimit(100000)


Index = tuple[int, int]

# nodes: list[Index],


def longest_path(
        edges: dict[Index, list[tuple[Index, int]]],
        target: Index,
        visited: set[Index],
        pos: Index) -> Optional[int]:
    if pos == target:
        return 0

    return max([
        recursive_distance+distance
        for move, distance in edges[pos]
        if (
            move not in visited and
            (recursive_distance := longest_path(edges, target, visited | {pos}, move)) is not None)],
        default=None)


def find_path(
        is_wall: list[list[bool]],
        targets: set[Index],
        visited: set[Index],
        pos: Index) -> Optional[tuple[Index, int]]:
    assert 0 <= pos[0] < len(is_wall)
    assert 0 <= pos[1] < len(is_wall[0])
    assert pos not in visited
    assert not is_wall[pos[0]][pos[1]]
    if pos in targets:
        return (pos, 1)

    results = [
        (c[0], c[1]+1) for move in [
            (pos[0]-1, pos[1]),
            (pos[0]+1, pos[1]),
            (pos[0], pos[1]-1),
            (pos[0], pos[1]+1)]
        if (
            # 0 <= move[0] < len(is_wall) and
            # 0 <= move[1] < len(is_wall[0]) and
            not is_wall[move[0]][move[1]] and
            move not in visited and
            (c := find_path(is_wall, targets, visited | {pos}, move)) is not None)]
    assert sum(tup[1] is not None for tup in results) <= 1
    ret = min(
        results,
        default=None)
    if ret is not None:
        assert ret[0] in targets
    return ret


def neighbors(
    is_wall: list[list[bool]],
    other_nodes: set[Index],
    node: Index,
) -> set[tuple[Index, int]]:
    ret = {
        tup
        for move in [
            (node[0]-1, node[1]),
            (node[0]+1, node[1]),
            (node[0], node[1]-1),
            (node[0], node[1]+1)]
        if (
            0 <= move[0] < len(is_wall) and
            # 0 <= move[1] < len(is_wall[0]) and
            not is_wall[move[0]][move[1]] and
            (tup := find_path(is_wall, other_nodes, {node}, move)) is not None)}
    for tup in ret:
        assert tup[0] in other_nodes
    return ret


def wall_count(is_wall: list[list[bool]], pos: Index) -> int:
    # return sum(
    #     is_wall[row][col]
    #     for row, col in [
    #         (pos[0]-1, pos[1]),
    #         (pos[0]+1, pos[1]),
    #         (pos[0], pos[1]-1),
    #         (pos[0], pos[1]+1)]
    #     if (
    #         0 <= row < len(is_wall) and
    #         0 <= col < len(is_wall[0])))
    row, col = pos
    return sum([
        is_wall[row-1][col],
        is_wall[row+1][col],
        is_wall[row][col-1],
        is_wall[row][col+1]])


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        is_wall: list[list[bool]] = [
            [c == '#' for c in line]
            for line in f.read().splitlines()]

    nodes: set[Index] = set()
    for row in range(1, len(is_wall)-1):
        for col in range(1, len(is_wall[0])-1):
            if is_wall[row][col]:
                continue
            s = wall_count(is_wall, (row, col))
            assert s <= 2
            if s < 2:
                nodes.add((row, col))
    nodes.add((0, 1))
    nodes.add((len(is_wall)-1, len(is_wall[0])-2))
    print('len(nodes):', len(nodes))

    edges = {
        node: list(neighbors(is_wall, nodes-{node}, node))
        for node in nodes}
    # print(edges)
    # print(sum(sum(not c for c in line) for line in is_wall))
    print(longest_path(edges, (len(is_wall)-1, len(is_wall)-2), set(), (0, 1)))


if __name__ == '__main__':
    main()
