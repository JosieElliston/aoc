with open("2022/day5/lines.txt", "r") as f:
    state_text, moves_text = f.read().split("\n\n")


State = list[list[str]]

messages: list[str] = moves_text.split("\n")
state_text = state_text.replace("[", " ")
state_text = state_text.replace("]", " ")
state_lines = state_text.split("\n")
# MAX = int(state_lines[-1].replace(" ", "")[-1])
# print(MAX)
state_lines = [line[1:-1] for line in state_lines[:-1]]
state: list[list[str]] = [[line[i] for i in range(0, len(line), 4)] for line in state_lines]
letter_count = 0
for line in state:
    for char in line:
        letter_count += char != " "
for i in range(letter_count - len(state)):
    state.insert(0, [" " for j in range(len(state[0]))])

def print_state(state: State) -> None:
    print("\n".join("".join(char if char != " " else "." for char in line) for line in state) + "\n")

def move(state: State, n: int, fro: int, to: int) -> State:
    print("move")
    fro -= 1
    to -= 1
    start_i = 0
    while state[start_i][fro] == " ":
        start_i += 1
    hand: list[str] = list()
    for i in range(n):
        hand.append(state[start_i+i][fro])
        state[start_i+i][fro] = " "
    # print(hand)
    # print_state(state)

    start_i = 0
    while start_i < len(state) and state[start_i][to] == " ":
        start_i += 1
    start_i -= 1
    for i in range(n):
        state[start_i-i][to] = hand[len(hand)-i-1]
    print_state(state)
    return state

print_state(state)
# state = move(state, 1, 2, 1)
# state = move(state, 2, 1, 3)
# state = move(state, 2, 2, 1)
for mov in moves_text.split("\n"):
    tokens = mov.split(" ")
    n, fro, to = int(tokens[1]), int(tokens[3]), int(tokens[5])
    print(mov)
    state = move(state, n, fro, to)

top = [" " for i in range(len(state[0]))]
for row in range(len(state)):
    for col in range(len(state[0])):
        if top[col] == " ":
            top[col] = state[row][col]
print("".join(top))