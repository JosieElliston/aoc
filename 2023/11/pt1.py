import itertools
import os
# import numpy as np
# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = [list(line) for line in f.read().splitlines()]

# print('\n'.join(''.join(line) for line in lines))

new_lines = list()
for line in lines:
    if all(c == '.' for c in line):
        new_lines.append(line)
    new_lines.append(line)
lines = new_lines

new_lines = [['A' for _ in range(len(lines))] for _ in range(len(lines[0]))]
for row in range(len(lines)):
    for col in range(len(lines[row])):
        new_lines[col][row] = lines[row][col]
lines = new_lines

new_lines = list()
for line in lines:
    if all(c == '.' for c in line):
        new_lines.append(line)
    new_lines.append(line)
lines = new_lines

new_lines = [['A' for _ in range(len(lines))] for _ in range(len(lines[0]))]
for row in range(len(lines)):
    for col in range(len(lines[row])):
        new_lines[col][row] = lines[row][col]
lines = new_lines

# for col in range(len(lines[0])):
#     if all(lines[row][col] == '.' for row in range(len(lines))):
        

# print('\n'.join(''.join(line) for line in lines))
galaxies: list[tuple[int, int]] = list()
for row in range(len(lines)):
    for col in range(len(lines[row])):
        if lines[row][col] == '#':
            galaxies.append((row, col))

s = 0
for i, j in itertools.combinations(range(len(galaxies)), r=2):
    assert i != j
    s += abs(galaxies[i][0]-galaxies[j][0])
    s += abs(galaxies[i][1]-galaxies[j][1])
print(s)