with open("2022/day10/lines.txt", "r") as f:
    lines = f.read().split("\n")

cycle = 0
state = 1
total = 0

# def add(n: int, cycle: int) -> tuple[int, int]:

def tick(cycle: int) -> int:
    cycle += 1
    if (cycle-20) % 40 == 0:
        print("cycle", cycle)
        print("state", state)
        global total
        total += cycle*state
    return cycle

for line in lines:
    if "noop" in line:
        cycle = tick(cycle)
    else:
        n = int(line.split(" ")[-1])
        cycle = tick(cycle)
        cycle = tick(cycle)
        state += n

print("total", total)