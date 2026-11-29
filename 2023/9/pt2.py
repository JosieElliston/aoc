import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = [[int(val) for val in line.split()]
             for line in f.read().splitlines()]


def prev(line: list[int]) -> int:
    deltas: list[int] = list()
    for i in range(0, len(line)-1):
        deltas.append(line[i+1]-line[i])
    if all(delta == 0 for delta in deltas):
        return line[0]
    else:
        return line[0] - prev(deltas)


print(sum(prev(line) for line in lines))
