from __future__ import annotations
from collections.abc import Sequence
from typing import Any, Generator, Generic, NamedTuple, TypeVar


T = TypeVar('T')


def flatten(grid: Sequence[Sequence[T]]) -> list[T]:
    ret = list()
    for line in grid:
        ret.extend(line)
    return ret


class Index2(NamedTuple):
    row: int
    col: int

    def __repr__(self) -> str:
        return f'({self.row}, {self.col})'

    def __add__(self, rhs: Index2) -> Index2:
        return Index2(self.row + rhs.row, self.col + rhs.col)

    def __mul__(self, rhs: int) -> Index2:
        return Index2(self.row * rhs, self.col * rhs)

    def __rmul__(self, lhs: int) -> Index2:
        return self * lhs

    def __neg__(self) -> Index2:
        return Index2(-self.row, -self.col)

    def __sub__(self, rhs: Index2) -> Index2:
        return Index2(self.row - rhs.row, self.col - rhs.col)

    def in_bounds(self, grid: Sequence[Sequence[T]]) -> bool:
        return (0 <= self.row < len(grid) and
                0 <= self.col < len(grid[0]))

    # def __get__(self, lines: list[str] | list[list[T]] | list[list[int]])
    # def get(self, lines: Sequence[Sequence[Any]]) -> Any:
    # def get[T](self, lines: Sequence[Sequence[T]]) -> T:
    def get(self, grid: Sequence[Sequence[T]]) -> T:
        return grid[self.row][self.col]

    def get_or_default(self, lines: Sequence[Sequence[T]], default: T) -> T:
        if self.in_bounds(lines):
            return self.get(lines)
        else:
            return default

    def neighbors4(self) -> Generator[Index2]:
        for delta in _index2_deltas4:
            yield self + delta

    def neighbors8(self) -> Generator[Index2]:
        for delta in _index2_deltas8:
            yield self + delta

    def manhattan_distance(self) -> int:
        return abs(self.row) + abs(self.col)

    @staticmethod
    def indexes(grid: Sequence[Sequence[T]]) -> Generator[Index2]:
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                yield Index2(row, col)

    # def rotate(self, direction: Direction) -> Index2


_index2_deltas4 = [
    Index2(1, 0),
    Index2(-1, 0),
    Index2(0, 1),
    Index2(0, -1)]
_index2_deltas8 = _index2_deltas4 + [
    Index2(1, 1),
    Index2(1, -1),
    Index2(-1, 1),
    Index2(-1, -1)]


class Direction4:
    @staticmethod
    def delta_from_arrows(arrow: str) -> Index2:
        return {
            '^': Index2(1, 0),
            'v': Index2(-1, 0),
            '>': Index2(0, 1),
            '<': Index2(0, -1)}[arrow]

    @staticmethod
    def delta_from_compass(compass: str) -> Index2:
        return {
            'S': Index2(1, 0),
            'N': Index2(-1, 0),
            'E': Index2(0, 1),
            'W': Index2(0, -1)}[compass]

    # left, right, up, down
    # 0 1 2 3

    # def clockwise
    # def cw
    # def counterclockwise
    # def ccw
    # def clockwise_twice / 180 / reflect(?)
    # def cw2
    # def other_directions
    # def perpendicular_directions
    # def __mul__(self, rhs: Direction)
# class Direction8

# class Int2:
# class Float2:
# class Index3:
# class Int3:
# class Float3:

# def bfs(is_wall: Callable[Position, bool])

# Node = TypeVar('Node')
# Weight = int
# Weight = float

# class Graph:
# class Graph[Node]:
# class Graph(Generic[Node]):
#     def __init__(self) -> None:
#         self.neighbors: dict[Node, set[Node]] = dict()

    # def insert_node(self, node: Node) -> None:
    # def insert_directed_edge(self, src: Node, dst: Node, edge: Weight) -> None:
    # def insert_symmetric_edge(self, src: Node, dst: Node, edge: Weight) -> None:

    # def bfs(self, src: Node, dst: Node) -> bool:


Node = TypeVar('Node')
# Weight = TypeVar('Weight', bound='int | float')
# Edge = str  # name of an edge
Edge = TypeVar('Edge')

# class WeightedGraph(Generic[Node, Weight]):


class Graph(Generic[Node, Edge]):
    def __init__(self) -> None:
        self.neighbors: dict[Node, dict[Node, Edge]] = dict()

    # def insert_node(self, node: Node) -> None:
    #     assert node not in self.neighbors
    #     self.neighbors[node] = dict()

    def insert_directed_edge(self, src: Node, dst: Node, name: Edge) -> None:
        if src not in self.neighbors:
            self.neighbors[src] = dict()

        assert dst not in self.neighbors[src]
        self.neighbors[src][dst] = name

        # if dst in self.neighbors[src]:
        #     self.neighbors[src][dst] = min(self.neighbors[src][dst], weight)
        # else:
        #     self.neighbors[src][dst] = weight

    # def insert_symmetric_edge(self, src: Node, dst: Node, weight: Weight) -> None:
    #     self.insert_directed_edge(src, dst, weight)
    #     self.insert_directed_edge(dst, src, weight)

    # def dijkstra(self, src: Node) -> dict[Node, Weight]:
    #     distance: dict[Node, Weight] = {
    #         src: 0}
    #     border: set[Node] = {src}
    #     while len(border) > 0:
    #         new_border: set[Node] = set()
    #         for node in border:
    #             for new_node in self.neighbors[node]:
    #                 if new_node not in distance or distance[new_node] > distance[node] + self.neighbors[node][new_node]:
    #                     distance[new_node] = (
    #                         distance[node] + self.neighbors[node][new_node])
    #                     new_border.add(new_node)
    #         border = new_border
    #     return distance

    def dijkstra_prev(self, src: Node) -> dict[Node, tuple[int, list[tuple[Node, Edge]]]]:
        distance_prev: dict[Node, tuple[int, list[tuple[Node, Edge]]]] = {
            src: (0, list())}
        border: set[Node] = {src}
        while len(border) > 0:
            new_border: set[Node] = set()
            for node in border:
                for new_node in self.neighbors[node]:
                    if new_node not in distance_prev or distance_prev[new_node][0] > distance_prev[node][0] + 1:
                        distance_prev[new_node] = (
                            distance_prev[node][0] + 1,
                            [(node, self.neighbors[node][new_node])])
                        new_border.add(new_node)
                    elif distance_prev[new_node][0] == distance_prev[node][0] + 1:
                        distance_prev[new_node][1].append(
                            (node, self.neighbors[node][new_node]))
                        new_border.add(new_node)
            border = new_border
        return distance_prev

    # def dijkstra_paths(self, src: Node) -> dict[Node, tuple[Weight, list[list[Node]]]]:
    # def dijkstra_paths(self, src: Node, dst: Node) -> tuple[Weight, list[list[Node]]]:
    def dijkstra_paths(self, src: Node, dst: Node) -> Generator[tuple[Edge, ...]]:
        if src == dst:
            # yield tuple()
            return
        # TODO: cache distance_prev between recursions
        distance_prev = self.dijkstra_prev(src)
        print(distance_prev)
        # ret: list[list[Node]] = list()
        for prev_node, prev_edge in distance_prev[dst][1]:
            for prev_edges in self.dijkstra_paths(src, prev_node):
                yield prev_edges + (prev_edge,)
    # def dijkstra_paths(self, src: Node, dst: Node) -> set[tuple[Node, ...]]:
    #     distance_prev = self.dijkstra_prev(src)
    #     border = {(dst,)}
    #     while True:
    #         new_border = set()
    #         for path in border:
    #             for prev in distance_prev[path[0]][1]:
    #                 new_border.add((prev,) + path)
    #         if prev == src:
    #             assert all(path[0] == src for path in new_border)
    #             return new_border
    #         border = new_border

    # @staticmethod
    # def from_grid(grid: Sequence[Sequence[T]], wall: T) -> Graph[Index2]:
    #     # insert edges of weight 1 between nodes that aren't wall
    #     graph: Graph[Index2] = Graph()
    #     for node in Index2.indexes(grid):
    #         if node.get(grid) == wall:
    #             continue
    #         for new_node in node.neighbors4():
    #             if new_node.in_bounds(grid) and new_node.get(grid) != wall:
    #                 graph.insert_directed_edge(node, new_node, 1)
    #     return graph


class GraphNamedEdges(Generic[Node, Edge]):
    def __init__(self) -> None:
        self.neighbors: dict[Node, dict[Edge, Node]] = dict()

    def insert_edge(self, src: Node, dst: Node, name: Edge) -> None:
        if src not in self.neighbors:
            self.neighbors[src] = dict()

        assert name not in self.neighbors[src]
        self.neighbors[src][name] = dst
