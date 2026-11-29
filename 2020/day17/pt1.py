from copy import deepcopy

WIDTH = 16

with open("2020/day17/lines.txt", "r") as f:
    start = [[char for char in line][:-1] for line in f.readlines()]
    assert len(start[0]) == len(start[-1])

print(start)

space: list[list[list[bool]]] = [[[False for i in range(WIDTH)] for j in range(WIDTH)] for k in range(WIDTH)]

for y, row in enumerate(start):
    for x, char in enumerate(row):
        space[WIDTH//2 + x - len(row)//2][WIDTH//2 + y - len(row)//2][WIDTH//2] = char == "#"

# print(space)

def print_space() -> None:
    for z in range(WIDTH):
        print("z:", z)
        for y in range(WIDTH):
            for x in range(WIDTH):
                print("# " if space[x][y][z] else ". ", end="")
            print()
        print()
    print()

def indexable(x: int, y: int, z: int) -> bool:
    return (
        0 <= x < WIDTH and
        0 <= y < WIDTH and
        0 <= z < WIDTH
    )

def neighbors(x: int, y: int, z: int) -> int:
    count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            for k in range(-1, 2):
                if indexable(x+i, y+j, z+k):
                    count += space[x+i][y+j][z+k]
    count -= space[x][y][z]
    return count
def stepped() -> list[list[list[bool]]]:
    new = deepcopy(space)
    for z in range(WIDTH):
        for y in range(WIDTH):
            for x in range(WIDTH):
                count = neighbors(x, y, z)
                if count == 3:
                    new[x][y][z] = True
                elif count != 2:
                    new[x][y][z] = False
    return new

# print_space()
for i in range(6):
    space = stepped()
# print_space()
count = 0
for z in range(WIDTH):
    for y in range(WIDTH):
        for x in range(WIDTH):
            count += space[x][y][z]
print(count)