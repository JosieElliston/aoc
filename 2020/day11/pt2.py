from copy import deepcopy
from typing import Final, Optional

Pos = tuple[int, int]
State = list[list[Optional[bool]]]


with open("2020/day11/lines.txt", "r") as f:
    state: State = [[False if c == "L" else None for c in line] for line in f.read().split("\n")]

width: Final = len(state[0])
height: Final = len(state)

def gen_neighbors(state: State, row: int, col: int) -> list[Pos]:
    neighbors: list[Pos] = list()
    for step in [
        (lambda r, c: (r+1, c)),
        (lambda r, c: (r-1, c)),
        (lambda r, c: (r, c+1)),
        (lambda r, c: (r, c-1)),
        (lambda r, c: (r+1, c+1)),
        (lambda r, c: (r+1, c-1)),
        (lambda r, c: (r-1, c+1)),
        (lambda r, c: (r-1, c-1)),
    ]:
        r, c = step(row, col)
        while (0 <= r < height) and (0 <= c < width) and state[r][c] is None:
            r, c = step(r, c)

        if (0 <= r < height) and (0 <= c < width):
            neighbors.append((r, c))
    # for r in range(row-1, row+2):
    #     if not (0 <= r < height):
    #         continue
    #     for c in range(col-1, col+2):
    #         if not (0 <= c < width):
    #             continue
    #         if (r, c) == (row, col):
    #             continue
    #         neighbors.append((r, c))
    # print(neighbors)
    assert None not in [state[r][c] for (r, c) in neighbors]
    assert (row, col) not in neighbors
    # neighbors = list(filter(
    #     lambda pos: state[pos[0]][pos[1]] is not None,
    #     neighbors,
    # ))
    # print(neighbors)
    # print()
    return neighbors

neighbors: dict[Pos, list[Pos]] = dict()
for row in range(height):
    for col in range(width):
        neighbors[(row, col)] = gen_neighbors(state, row, col)

def step(state: State) -> State:
    new: State = deepcopy(state)
    for row in range(height):
        for col in range(width):
            if state[row][col] is None:
                continue
            count: int = 0
            for r, c in neighbors[(row, col)]:
                n = state[r][c]
                assert n is not None
                count += n
            # print(count)
            if count == 0:
                new[row][col] = True
            elif count >= 5:
                new[row][col] = False

    return new

def print_state(state: State) -> None:
    for row in range(height):
        for col in range(width):
            c = state[row][col]
            if c is None:
                print(".", end="")
            elif c == True:
                print("#", end="")
            else:
                print("L", end="")
        print()
    print()

i = 0
while True:
    # print_state(state)
    new = step(state)
    if new == state:
        break
    state = new
    i += 1
# print_state(state)
print("steps taken", i)
print("people count", sum(sum(c == True for c in line) for line in state))