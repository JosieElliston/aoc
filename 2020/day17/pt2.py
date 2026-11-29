from copy import deepcopy
WIDTH = 22 # len(start[0]) + 2*time + 2 (buffer)


with open("2020/day17/lines.txt", "r") as f:
    start = [[char for char in line][:-1] for line in f.readlines()]
    assert len(start[0]) == len(start[-1])

# print(start)

space: list[list[list[list[bool]]]] = [[[[False for i in range(WIDTH)] for j in range(WIDTH)] for k in range(WIDTH)] for l in range(WIDTH)]

for y, row in enumerate(start):
    for x, char in enumerate(row):
        space[WIDTH//2 + x - len(row)//2][WIDTH//2 + y - len(row)//2][WIDTH//2][WIDTH//2] = char == "#"

def print_space() -> None:
    for w in range(WIDTH):
        for z in range(WIDTH):
            contains = False
            for y in range(WIDTH):
                for x in range(WIDTH):
                    if space[x][y][z][w]:
                        contains = True
            if not contains:
                continue
            print(f"z={z}, w={w}")
            for y in range(WIDTH):
                for x in range(WIDTH):
                    print("# " if space[x][y][z][w] else ". ", end="")
                print()
            print()
        print()
    print()

# def indexable(x: int, y: int, z: int, w: int) -> bool:
#     return (
#         0 <= x < WIDTH and
#         0 <= y < WIDTH and
#         0 <= z < WIDTH and 
#         0 <= w < WIDTH
#     )

def neighbors(x: int, y: int, z: int, w: int) -> int:
    count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            for k in range(-1, 2):
                for l in range(-1, 2):
                    count += space[x+i][y+j][z+k][w+l]
    count -= space[x][y][z][w]
    return count

def stepped() -> list[list[list[list[bool]]]]:
    new = deepcopy(space)
    for w in range(1, WIDTH-1):
        for z in range(1, WIDTH-1):
            for y in range(1, WIDTH-1):
                for x in range(1, WIDTH-1):
                    count = neighbors(x, y, z, w)
                    if count == 3:
                        new[x][y][z][w] = True
                    elif count != 2:
                        new[x][y][z][w] = False
    return new

print_space()
for i in range(6):
    space = stepped()
    print_space()
count = 0
for w in range(WIDTH):
    for z in range(WIDTH):
        for y in range(WIDTH):
            for x in range(WIDTH):
                count += space[x][y][z][w]
print(count)