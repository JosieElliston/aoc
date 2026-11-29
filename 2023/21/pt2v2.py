# https://johnhw.github.io/hashlife/index.md.html
# scalene ./21/pt2v2.py

from __future__ import annotations
from typing import Any, Optional
import functools
import os
import timeit
from typing import Final


Grid = tuple[tuple[bool, ...], ...]


# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    # lines: list[list[int]] = [[int(c) for c in line]
    #                           for line in f.read().splitlines()]
    # lines = f.read().splitlines()
    f_lines_str = f.read().splitlines()
    global is_wall
    global initial_grid
    is_wall: Final[Grid] = tuple(tuple(c == '#' for c in line)
                                 for line in f_lines_str)
    initial_grid: Final[Grid] = tuple(tuple(c == 'S' for c in line)
                                      for line in f_lines_str)


# The base quadtree node
# `k` is the level of the node
# `a, b, c, d` are the children of this node (or None, if `k=0`).
# `n` is the number of on cells in this node (useful for bookkeeping and display)
# `hash` is a precomputed hash of this node
# (if we don't do this, Python will recursively compute the hash every time it is needed!)
class Node:
    __slots__ = ["k", "grid",
                 "a", "b",
                 "c", "d", "hash"]

    def __init__(
            self,
            k: int,
            grid: Optional[Grid],
            top_left: Optional[Node] = None,
            top_right: Optional[Node] = None,
            bot_left: Optional[Node] = None,
            bot_right: Optional[Node] = None) -> None:
        assert k >= 0
        if k == 0:
            assert grid is not None
            assert top_left is None
            assert top_right is None
            assert bot_left is None
            assert bot_right is None
        else:
            assert grid is None
            assert top_left is not None
            assert top_left.k == k - 1
            assert top_right is not None
            assert top_right.k == k - 1
            assert bot_left is not None
            assert bot_left.k == k - 1
            assert bot_right is not None
            assert bot_right.k == k - 1

        self.k = k
        self.grid = grid
        # self.pop_count = None if grid is None else sum(sum(line) for line in grid)
        self.a = top_left
        self.b = top_right
        self.c = bot_left
        self.d = bot_right
        self.hash = (grid, top_left, top_right, bot_left, bot_right).__hash__()

    def __hash__(self):
        return self.hash

    def __repr__(self):
        return f"Node(k: {self.k}, {1<<self.k} x {1<<self.k}, grid: {self.grid}, hash: {self.hash})"


# @lru_cache(maxsize=2 ** 24)
@functools.cache
def join(a: Node, b: Node, c: Node, d: Node) -> Node:
    """
    Combine four children at level `k-1` to a new node at level `k`.
    If this is cached, return the cached node. 
    Otherwise, create a new node, and add it to the cache.
    """
    return Node(a.k+1, None, a, b, c, d)


# @lru_cache(maxsize=1024)
@functools.cache
def new_empty(k: int) -> Node:
    """Return an empty node at level `k`."""
    if k == 0:
        return Node(
            0,
            tuple(tuple(False for _ in line) for line in f_lines_str),
            None, None, None, None)
    else:
        return join(new_empty(k - 1), new_empty(k - 1), new_empty(k - 1), new_empty(k - 1))


def new_centered(m: Node) -> Node:
    """Return a node at level `k+1`, which is centered on the given quadtree node."""
    # assert m.k >= 1
    if m.k == 0:
        z = new_empty(0)
        return join(m, z, z, z)
    else:
        z = new_empty(m.k-1)
        return join(
            join(z, z, z, m.a),
            join(z, z, m.b, z),
            join(z, m.c, z, z),
            join(m.d, z, z, z),
        )


# def base_case_1x1(a, b, c, d, E, f, g, h, i):
#     """The standard life rule, taking eight neighbors and a center cell E.
#     Returns on if should be on, and off otherwise."""
#     outer = sum([t.n for t in [a, b, c, d, f, g, h, i]])
#     return on if (E.n and outer == 2) or outer == 3 else off

def base_case_1x1(
        grid: Grid,
        up: Grid,
        down: Grid,
        left: Grid,
        right: Grid) -> Node:
    # inside
    new_grid: list[list[bool]] = [[False for _ in line]
                                  for line in grid]
    for row, line in enumerate(grid):
        for col, c in enumerate(line):
            if not c:
                continue
            for (new_row, new_col) in filter(
                lambda tup: (
                    0 <= tup[0] < len(grid) and
                    0 <= tup[1] < len(grid[0])
                ),
                [
                    (row-1, col),
                    (row+1, col),
                    (row, col-1),
                    (row, col+1),
                ]
            ):
                if is_wall[new_row][new_col]:
                    continue
                new_grid[new_row][new_col] = True
    # border
    # don't need to check for walls because they're guaranteed not to be on the edges
    for col1 in range(len(initial_grid[0])):
        if up[-1][col1]:
            new_grid[0][col1] = True
        if down[0][col1]:
            new_grid[-1][col1] = True
    for row1 in range(len(initial_grid)):
        if left[row1][-1]:
            new_grid[row1][0] = True
        if right[row1][0]:
            new_grid[row1][-1] = True

    return Node(
        0,
        tuple(tuple(line) for line in new_grid),
        None, None, None, None)


def base_case_4x4(m: Node) -> Node:
    """
    Return the next generation of a $k=2$ (i.e. 4x4) cell. 
    To terminate the recursion, at the base level, 
    if we have a $k=2$ 4x4 block, 
    we can compute the 2x2 central successor by iterating over all 
    the 3x3 sub-neighborhoods of 1x1 cells using the standard Life rule.
    """
    assert m.k == 2
    assert m.a is not None
    assert m.b is not None
    assert m.c is not None
    assert m.d is not None
    assert m.a.d is not None
    assert m.a.d.grid is not None
    assert m.a.b is not None
    assert m.a.b.grid is not None
    assert m.c.b is not None
    assert m.c.b.grid is not None
    assert m.a.c is not None
    assert m.a.c.grid is not None
    assert m.b.c is not None
    assert m.b.c.grid is not None
    assert m.b.c is not None
    assert m.b.c.grid is not None
    assert m.b.a is not None
    assert m.b.a.grid is not None
    assert m.d.a is not None
    assert m.d.a.grid is not None
    assert m.a.d is not None
    assert m.a.d.grid is not None
    assert m.b.d is not None
    assert m.b.d.grid is not None
    assert m.c.b is not None
    assert m.c.b.grid is not None
    assert m.a.d is not None
    assert m.a.d.grid is not None
    assert m.c.d is not None
    assert m.c.d.grid is not None
    assert m.c.a is not None
    assert m.c.a.grid is not None
    assert m.d.a is not None
    assert m.d.a.grid is not None
    assert m.d.a is not None
    assert m.d.a.grid is not None
    assert m.b.c is not None
    assert m.b.c.grid is not None
    assert m.d.c is not None
    assert m.d.c.grid is not None
    assert m.c.b is not None
    assert m.c.b.grid is not None
    assert m.d.b is not None
    assert m.d.b.grid is not None
    return join(
        base_case_1x1(m.a.d.grid,
                      m.a.b.grid, m.c.b.grid,
                      m.a.c.grid, m.b.c.grid),
        base_case_1x1(m.b.c.grid,
                      m.b.a.grid, m.d.a.grid,
                      m.a.d.grid, m.b.d.grid),
        base_case_1x1(m.c.b.grid,
                      m.a.d.grid, m.c.d.grid,
                      m.c.a.grid, m.d.a.grid),
        base_case_1x1(m.d.a.grid,
                      m.b.c.grid, m.d.c.grid,
                      m.c.b.grid, m.d.b.grid),
    )

# @functools.cache
# def stepped_once(m: Node) -> Node:
#     if m.k == 2:
#         return base_case_4x4(m)
#     else:
#         assert m.a is not None
#         assert m.b is not None
#         assert m.c is not None
#         assert m.d is not None
#         c1 = stepped_once(join(m.a.a, m.a.b, m.a.c, m.a.d))
#         c2 = stepped_once(join(m.a.b, m.b.a, m.a.d, m.b.c))
#         c3 = stepped_once(join(m.b.a, m.b.b, m.b.c, m.b.d))
#         c4 = stepped_once(join(m.a.c, m.a.d, m.c.a, m.c.b))
#         c5 = stepped_once(join(m.a.d, m.b.c, m.c.b, m.d.a))
#         c6 = stepped_once(join(m.b.c, m.b.d, m.d.a, m.d.b))
#         c7 = stepped_once(join(m.c.a, m.c.b, m.c.c, m.c.d))
#         c8 = stepped_once(join(m.c.b, m.d.a, m.c.d, m.d.c))
#         c9 = stepped_once(join(m.d.a, m.d.b, m.d.c, m.d.d))
#         # TODO: this is weird
#         return join(
#             join(c1.d, c2.c, c4.b, c5.a),
#             join(c2.d, c3.c, c5.b, c6.a),
#             join(c4.d, c5.c, c7.b, c8.a),
#             join(c5.d, c6.c, c8.b, c9.a),
#         )


# @lru_cache(maxsize=2 ** 24)
@functools.cache
def stepped_pow(m: Node, j: int) -> Node:
    """
    Return the 2**k-1 x 2**k-1 successor, 2**j generations in the future, 
    where j <= k - 2, caching the result.
    """
    # if m.n == 0:  # empty
    #     return m.a
    assert m.k >= 2
    if m.k == 2:  # base case
        return base_case_4x4(m)
    else:
        j = m.k - 2 if j is None else min(j, m.k - 2)
        assert m.a is not None
        assert m.b is not None
        assert m.c is not None
        assert m.d is not None
        c1 = stepped_pow(join(m.a.a, m.a.b, m.a.c, m.a.d), j)
        c2 = stepped_pow(join(m.a.b, m.b.a, m.a.d, m.b.c), j)
        c3 = stepped_pow(join(m.b.a, m.b.b, m.b.c, m.b.d), j)
        c4 = stepped_pow(join(m.a.c, m.a.d, m.c.a, m.c.b), j)
        c5 = stepped_pow(join(m.a.d, m.b.c, m.c.b, m.d.a), j)
        c6 = stepped_pow(join(m.b.c, m.b.d, m.d.a, m.d.b), j)
        c7 = stepped_pow(join(m.c.a, m.c.b, m.c.c, m.c.d), j)
        c8 = stepped_pow(join(m.c.b, m.d.a, m.c.d, m.d.c), j)
        c9 = stepped_pow(join(m.d.a, m.d.b, m.d.c, m.d.d), j)

        if j < m.k - 2:
            return join(
                (join(c1.d, c2.c, c4.b, c5.a)),
                (join(c2.d, c3.c, c5.b, c6.a)),
                (join(c4.d, c5.c, c7.b, c8.a)),
                (join(c5.d, c6.c, c8.b, c9.a)),
            )
        else:
            return join(
                stepped_pow(join(c1, c2, c4, c5), j),
                stepped_pow(join(c2, c3, c5, c6), j),
                stepped_pow(join(c4, c5, c7, c8), j),
                stepped_pow(join(c5, c6, c8, c9), j),
            )


# def construct_initial():
#     """
#     Turn a list of (x,y) coordinates into a quadtree
#     and return the top-level Node.
#     """
#     pattern = {(0, 0): initial_grid}
#     k = 0
#     while len(pattern) != 1:
#         # bottom-up construction
#         next_level = {}
#         z = new_empty(k)
#         while len(pattern) > 0:
#             x, y = next(iter(pattern))
#             x, y = x - (x & 1), y - (y & 1)
#             # read all 2x2 neighbours, removing from those to work through
#             # at least one of these must exist by definition
#             a = pattern.pop((x, y), z)
#             b = pattern.pop((x + 1, y), z)
#             c = pattern.pop((x, y + 1), z)
#             d = pattern.pop((x + 1, y + 1), z)
#             next_level[x >> 1, y >> 1] = join(a, b, c, d)
#         # merge at the next level
#         pattern = next_level
#         k += 1
#     return pad(pattern.popitem()[1])


def expand(node: Node, x=0, y=0, clip=None, level=0) -> list[tuple[int, int, Any]]:
    """Turn a quadtree a list of (x,y,gray) triples 
    in the rectangle (x,y) -> (clip[0], clip[1]) (if clip is not-None).    
    If `level` is given, quadtree elements at the given level are given 
    as a grayscale level 0.0->1.0,  "zooming out" the display.
    """
    raise NotImplemented
    if node.grid == 0:  # quick zero check
        return []
    size = 2 ** node.k
    # bounds check
    if clip is not None:
        if x + size < clip[0] or x > clip[1] or y + size < clip[2] or y > clip[3]:
            return []
    if node.k == level:
        # base case: return the gray level of this node
        gray = node.grid / (size ** 2)
        return [(x >> level, y >> level, gray)]
    else:
        # return all points contained inside this node
        assert node.a is not None
        assert node.b is not None
        assert node.c is not None
        assert node.d is not None
        offset = size >> 1
        return (
            expand(node.a, x, y, clip, level)
            + expand(node.b, x + offset, y, clip, level)
            + expand(node.c, x, y + offset, clip, level)
            + expand(node.d, x + offset, y + offset, clip, level)
        )


def print_node(node: Node) -> None:
    """
    Print out a node, fully expanded    
    """
    points = expand(crop(node))
    px, py = 0, 0
    for x, y, gray in sorted(points, key=lambda x: (x[1], x[0])):
        while y > py:
            print()
            py += 1
            px = 0
        while x > px:
            print(" ", end="")
            px += 1
        print("*", end="")


def is_padded(node: Node) -> bool:
    """
    True if the pattern is surrounded by at least one sub-sub-block of
    empty space.
    """
    # assert node.a is not None
    # assert node.a.d is not None
    # assert node.a.d.d is not None
    # assert node.b is not None
    # assert node.b.c is not None
    # assert node.b.c.c is not None
    # assert node.c is not None
    # assert node.c.b is not None
    # assert node.c.b.b is not None
    # assert node.d is not None
    # assert node.d.a is not None
    # assert node.d.a.a is not None
    # return (
    #     node.a.grid == node.a.d.d.grid
    #     and node.b.grid == node.b.c.c.grid
    #     and node.c.grid == node.c.b.b.grid
    #     and node.d.grid == node.d.a.a.grid
    # )
    assert node.a is not None
    assert node.a.d is not None
    assert node.b is not None
    assert node.b.c is not None
    assert node.c is not None
    assert node.c.b is not None
    assert node.d is not None
    assert node.d.a is not None
    return (
        count_plots(node.a) == count_plots(node.a.d.d)
        and count_plots(node.b) == count_plots(node.b.c.c)
        and count_plots(node.c) == count_plots(node.c.b.b)
        and count_plots(node.d) == count_plots(node.d.a.a)
    )


def inner(node: Node) -> Node:
    """
    Return the central portion of a node -- the inverse operation
    of center()
    """
    assert node.a is not None
    assert node.b is not None
    assert node.c is not None
    assert node.d is not None
    return join(node.a.d, node.b.c, node.c.b, node.d.a)


def crop(node: Node) -> Node:
    """
    Repeatedly take the inner node, until all padding is removed.
    """
    cropped = inner(node)
    if cropped.k <= 3 or not is_padded(cropped):
        return node
    else:
        assert count_plots(node) == count_plots(node)
        ret = crop(cropped)
        assert count_plots(ret) == count_plots(node)
        return ret
    # if node.k <= 3 or not is_padded(node):
    #     return node
    # else:
    #     ret = crop(inner(node))
    #     assert count_plots(ret) == count_plots(node)
    #     return ret


def pad(node: Node) -> Node:
    """
    Repeatedly center a node, until it is fully padded.
    """
    if node.k <= 3 or not is_padded(node):
        return pad(new_centered(node))
    else:
        return node


# def ffwd(node, n):
#     """Advance as quickly as possible, taking n
#     giant leaps"""
#     gens = 0
#     for i in range(n):
#         node = pad(node)
#         gens += 1 << (node.k - 2)
#         node = stepped_pow(node)
#     return node, gens


def stepped_n(node: Node, n: int) -> Node:
    """Advance node by exactly n generations, using
    the binary expansion of n to find the correct successors"""
    if n == 0:
        return node
    bits = []
    # get the binary expansion, and pad sufficiently
    while n > 0:
        bits.append(n & 1)
        n = n >> 1
        node = new_centered(node)

    # apply the successor rule
    for k, bit in enumerate(reversed(bits)):
        j = len(bits) - k - 1
        if bit:
            node = stepped_pow(node, j)
            # node = crop(pad(stepped_pow(node, j)))
            print(node)

    return crop(node)


@functools.cache
def count_plots(node: Node) -> int:
    if node.k == 0:
        assert node.grid is not None
        return sum(sum(line) for line in node.grid)
    else:
        assert node.a is not None
        assert node.b is not None
        assert node.c is not None
        assert node.d is not None
        return sum([
            count_plots(node.a),
            count_plots(node.b),
            count_plots(node.c),
            count_plots(node.d),
        ])


def count_plots_after(step_count: int) -> int:
    node = Node(0,
                initial_grid,
                None, None, None, None)
    node = pad(node)
    # print(node)
    # print(count_plots(node))
    node = stepped_n(node, step_count)
    # for _ in range(step_count):
    #     # print(node)
    #     # print(count_plots(node))
    #     # print()
    #     node = crop(pad(stepped_once(node)))
    print(node)
    return count_plots(node)


def main():
    test_cases = {
        6: 16,
        10: 50,
        50: 1594,
        100: 6536,
        500: 167004,
        1000: 668697,  # this one took 6.75s
        5000: 16733044
    }
    for step_count, oracle in test_cases.items():
        start = timeit.default_timer()
        actual = count_plots_after(step_count)
        if actual == oracle:
            print('test passed', step_count, oracle)
        else:
            print('test failed', step_count, oracle, actual)
        end = timeit.default_timer()
        print('time:', end-start)
        print()
    # print(count_plots_after(26501365))


if __name__ == "__main__":
    main()

# if __name__ == "__main__":
#     from lifeparsers import autoguess_life_file
#     import time

#     # run the breeder forward many generations
#     def load_lif(fname):
#         pat, comments = autoguess_life_file(fname)
#         return construct(pat)

#     init_t = time.perf_counter()
#     print(ffwd(load_lif("lifep/breeder.lif"), 64))
#     t = time.perf_counter() - init_t
#     print(f"Computation took {t*1000.0:.1f}ms")
#     print(successor.cache_info())
#     print(join.cache_info())

#     from render import render_img
#     import matplotlib.pyplot as plt

#     ## test the Gosper glider gun
#     pat = load_lif("lifep/gun30.LIF")
#     pat = load_lif("lifep/gun30.lif")
#     render_img(expand(pat))
#     plt.savefig("imgs/gun30_0.png", bbox_inches="tight")
#     render_img(expand(advance(center(center(pat)), 30)))
#     plt.savefig("imgs/gun30_30.png", bbox_inches="tight")

#     render_img(expand(advance(center(center(pat)), 120), level=0))
#     plt.savefig("imgs/gun30_120_0.png", bbox_inches="tight")
#     render_img(expand(advance(center(center(pat)), 120), level=1))
#     plt.savefig("imgs/gun30_120_1.png", bbox_inches="tight")
#     render_img(expand(advance(center(center(pat)), 120), level=2))
#     plt.savefig("imgs/gun30_120_2.png", bbox_inches="tight")
#     render_img(expand(advance(center(center(pat)), 120), level=3))
#     plt.savefig("imgs/gun30_120_3.png", bbox_inches="tight")
