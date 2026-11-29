from functools import reduce
from typing import Callable


with open("2022/day8/lines.txt", "r") as f:
    heights = [[int(h) for h in line] for line in f.read().split("\n")]

print("\n".join("".join(str(h) for h in line) for line in heights))
SIZE = len(heights)

def view(row0: int, col0: int, step: Callable[[int, int], tuple[int, int]]) -> int:
    max_height = heights[row0][col0]
    row, col = row0, col0
    row, col = step(row, col)
    distance = 1
    while (
        1 <= row < SIZE-1 and
        1 <= col < SIZE-1 and
        heights[row][col] < max_height
    ):
        distance += 1
        row, col = step(row, col)
        # print(row, col)
    return distance

def score(row: int, col: int) -> int:
    return reduce(
        (lambda a, b: a*b),
        [view(row, col, step) for step in [
            (lambda r, c: (r+1, c)),
            (lambda r, c: (r-1, c)),
            (lambda r, c: (r, c+1)),
            (lambda r, c: (r, c-1)),  
        ]]
    )

# print(score(3, 2))
# print(view(3, 2, (lambda r, c: (r+1, c))))

pos = max([(i, j) for i in range(SIZE) for j in range(SIZE)], key=lambda pos: score(*pos))
print("pos", pos)
# print(heights[pos[0]][pos[1]])
print("max score", max([score(i, j) for i in range(SIZE) for j in range(SIZE)]))
