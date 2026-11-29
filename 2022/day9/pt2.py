from copy import deepcopy


Pos = tuple[int, int]



class colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def head_step(head: Pos, move: str) -> Pos:
    return {
        "R": (head[0], head[1]+1),
        "L": (head[0], head[1]-1),
        "U": (head[0]-1, head[1]),
        "D": (head[0]+1, head[1]),
    }[move]

def tail_step(prev_head: Pos, head: Pos, tail: Pos) -> Pos:
    #   . . .
    # . . . . .
    # . . T . .
    # . . . . .
    #   . . .
    
    #   .
    # . .
    # . . T

    #         (-1,-1)
    # (-1,-1) ( 0, 0)
    # ( 0,-1) ( 0, 0) ( 0, 0)
    head_delta = head[0]-prev_head[0], head[1]-prev_head[1]
    delta = head[0]-tail[0], head[1]-tail[1]
    distance = abs(delta[0]) + abs(delta[1])

    step: Pos

    if distance <= 1:
        step = (0, 0)
    elif distance == 2:
        if abs(delta[0]) == 1 and abs(delta[1]) == 1:
            return tail
        # step = delta[0]//2, delta[1]//2
        else:
            return prev_head
    elif distance == 3:
        step = (-1 if delta[0] < 0 else 1), (-1 if delta[1] < 0 else 1)
    else:
        raise ValueError
    
    return tail[0] + step[0], tail[1] + step[1]
    
    
    # if distance > 3:
    #     raise ValueError
    # if distance == 0:
    #     return tail
    # if distance == 1:
    #     return tail
    # if abs(delta[0]) == 1 and abs(delta[1]) == 1:
    #     return tail
    # if delta[0]*delta[1] == 0:
    #     assert distance == 2
    #     if delta[0] == 0:
    #         assert abs(delta[1]) == 2
    #         return tail[0], tail[1] + delta[1]//2
    #     else:
    #         assert delta[1] == 0
    #         return tail[0] + delta[0]//2, tail[1]
    # if distance < 3:
    #     return tail
    # if distance == 3:
    #     if abs(delta[0]) == 2:
    #         assert abs(delta[1]) == 1
    #         return tail[0] + delta[0]//2, tail[1]
    #     else:
    #         assert abs(delta[1]) == 2
    #         assert abs(delta[0]) == 1
    #         return tail[0], tail[1] + delta[1]//2
    # # return tail    
    # raise ValueError

# def test() -> None:
#     tail = 0, 0
#     for oracle, head in [
#         ((0, 0), (0, 0))
#     ]:
#         if oracle == tail_step(head, tail):
#             print(colors.GREEN + "test passed" + colors.END)
#         else:
#             print(colors.FAIL + "test failed" + colors.END)
#             print("head", head)
#             print("oracle", oracle)
#             print("actual", tail_step(head, tail))
            
# test()

def print_visited(visited: set[Pos]) -> None:
    r_lo, r_hi = min(a[0] for a in visited), max(a[0] for a in visited)
    c_lo, c_hi = min(a[1] for a in visited), max(a[1] for a in visited)
    for row in range(r_lo, r_hi+1):
        for col in range(c_lo, c_hi+1):
            if (row, col) in visited:
                print("#", end="")
            else:
                print(".", end="")
        print()
    print()

def print_rope(rope: list[Pos], visited: set[Pos]) -> None:
    # r_lo, r_hi = min(a[0] for a in visited), max(a[0] for a in visited)
    # c_lo, c_hi = min(a[1] for a in visited), max(a[1] for a in visited)
    for row in range(6):
        for col in range(6):
            if (row, col) == (0, 0):
                print("s", end="")
            else:
                if (row, col) not in rope:
                    print(".", end="")
                else:
                    print(rope.index((row, col)), end="")
            print(" ", end="")
        print()
    print()

def update_rope(rope: list[Pos], prev_rope: list[Pos]) -> tuple[list[Pos], list[Pos]]:
    rope = deepcopy(rope)
    prev_rope = deepcopy(prev_rope)
    for i in range(1, len(rope)):
        # tail = tail_step(prev_head, head, tail)
        # assert tail == tail_step(prev_head, head, tail)
        # prev_head = head
        # visited.add(tail)
        temp = rope[i]
        rope[i] = tail_step(prev_rope[i-1], rope[i-1], rope[i])
        print(temp)
        prev_rope[i] = temp
    print("rope", rope)
    print("prev", prev_rope)
    return rope, prev_rope

rope: list[Pos] = [(0, 0) for i in range(3)]
prev_rope: list[Pos] = deepcopy(rope)
visited: set[Pos] = {rope[-1]}

with open("2022/day9/lines.txt", "r") as f:
    for line in f.read().split("\n")[:2]:
        first, second = line.split(" ")
        for i in range(int(second)):
            rope[0] = head_step(rope[0], first)
            # temp = deepcopy(rope)
            rope, prev_rope = update_rope(rope, prev_rope)
            # prev_rope = temp
            visited.add(rope[-1])
            print("rope", rope)
            print("prev", prev_rope)
            print_rope(rope, visited)

print_visited(visited)
print("len(visited)", len(visited))