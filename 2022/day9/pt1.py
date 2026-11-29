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

def print_state(head: Pos, tail: Pos, visited: set[Pos]) -> None:
    r_lo, r_hi = min(a[0] for a in visited), max(a[0] for a in visited)
    c_lo, c_hi = min(a[1] for a in visited), max(a[1] for a in visited)
    for row in range(r_lo-1, r_hi+2):
        for col in range(c_lo-1, c_hi+2):
            h = (row, col) == head
            t = (row, col) == tail
            if (row, col) == (0, 0):
                print("s", end="")
            elif h and t:
                print("O", end="")
            elif h:
                print("H", end="")
            elif t:
                print("T", end="")
            else:
                print(".", end="")
        print()
    print()

head: Pos = (0, 0)
prev_head: Pos = (0, 0)
tail: Pos = (0, 0)
visited: set[Pos] = {tail}

with open("2022/day9/lines.txt", "r") as f:
    for line in f.read().split("\n"):
        first, second = line.split(" ")
        for i in range(int(second)):
            head = head_step(head, first)
            tail = tail_step(prev_head, head, tail)
            assert tail == tail_step(prev_head, head, tail)
            prev_head = head
            visited.add(tail)
            # print("move", first)
            # print_state(head, tail, visited)

print_visited(visited)
print("head", head)
print("tail", tail)

print("len(visited)", len(visited))