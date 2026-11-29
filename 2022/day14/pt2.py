from itertools import pairwise
import itertools
from typing import Callable

Coord = tuple[int, int]

def place(occupied, path):
    for p0, p1 in pairwise(path):
        next: Callable[[Coord], Coord]
        if p0[0] == p1[0]:
            if p0[1] < p1[1]:
                next = lambda p: (p[0], p[1]+1)
            else:
                assert p0[1] > p1[1]
                next = lambda p: (p[0], p[1]-1)
        else:
            assert p0[1] == p1[1]
            if p0[0] < p1[0]:
                next = lambda p: (p[0]+1, p[1])
            else:
                assert p0[0] > p1[0]
                next = lambda p: (p[0]-1, p[1])
        occupied.add(p0)
        p = p0
        while p != p1:
            p = next(p)
            occupied.add(p)

with open('2022/day14/lines.txt', 'r') as f:
    occupied: set[Coord] = set()
    lines = f.read().split('\n')
    for line in lines:
        path: list[Coord] = list()
        for pair in line.split(' -> '):
            first, second = pair.split(',')
            path.append((int(first), int(second)))
            place(occupied, path)
            
            
y_max = max(p[1] for p in occupied)
place(occupied, [(0, y_max+2), (1000, y_max+2)])
y_max += 2
assert y_max == max(p[1] for p in occupied)

def draw(occupied: set[Coord]) -> None:
    x_min = min(p[0] for p in occupied)
    x_max = max(p[0] for p in occupied)
    for row in range(0, y_max+1):
        for col in range(x_min, x_max+1):
            print("#" if (col, row) in occupied else ".", end=" ")
        print()
    print()

def step(occupied: set[Coord], sand: Coord) -> Coord:
    if sand in occupied:
        raise ValueError
    stepped = sand[0], sand[1]+1
    if stepped not in occupied:
        return stepped
    stepped = sand[0]-1, sand[1]+1
    if stepped not in occupied:
        return stepped
    stepped = sand[0]+1, sand[1]+1
    if stepped not in occupied:
        return stepped
    return sand

def main() -> None:
    for count in itertools.count(1):
        sand: Coord = (500, 0)
        while True:
            stepped = step(occupied, sand)
            if stepped == (500, 0):
                print("count", count)
                return
            if stepped == sand:
                occupied.add(sand)
                # print("placed")
                break
            
            if stepped[1] >= y_max:
                raise ValueError
            sand = stepped
        # print(len(occupied))
        # draw(occupied)
# draw(occupied)
main()
# draw(occupied)


# occupied: dict[Coord, bool] = dict()
# occupied: list[list[bool]] = list()
