import itertools
import os
from typing import Final
# import numpy as np
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = [list(line) for line in f.read().splitlines()]

print('\n'.join(''.join(line) for line in lines))

galaxies: list[tuple[int, int]] = list()
for row in range(len(lines)):
    for col in range(len(lines[row])):
        if lines[row][col] == '#':
            galaxies.append((row, col))
stepped_galaxies = galaxies.copy()

red_shift = 1000000-1
for row in range(len(lines)):
    if all(c == '.' for c in lines[row]):
        for galaxy_i, galaxy in enumerate(galaxies):
            assert galaxy[0] != row
            if galaxy[0] > row:
                stepped_galaxies[galaxy_i] = stepped_galaxies[galaxy_i][0]+ red_shift, stepped_galaxies[galaxy_i][1] 


for col in range(len(lines)):
    if all(lines[row][col] == '.' for row in range(len(lines))):
        for galaxy_i, galaxy in enumerate(galaxies):
            assert galaxy[1] != col
            if galaxy[1] > col:
                stepped_galaxies[galaxy_i] = stepped_galaxies[galaxy_i][0], stepped_galaxies[galaxy_i][1] + red_shift


s = 0
for i, j in itertools.combinations(range(len(galaxies)), r=2):
    assert i != j
    s += abs(stepped_galaxies[i][0]-stepped_galaxies[j][0])
    s += abs(stepped_galaxies[i][1]-stepped_galaxies[j][1])
print(s)