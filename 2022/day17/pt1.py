import itertools


with open('2022/day17/lines.txt', 'r') as f:
    wind = f.read().strip()
    
Coord = tuple[int, int]
rocks: list[set[Coord]] = list()
# (0, 0) is the top left

for rock_i, rock in enumerate('''####

.#.
###
.#.

..#
..#
###

#
#
#
#

##
##
'''.split('\n\n')):
    rocks.append(set())
    for row_i, row in enumerate(rock.split('\n')):
        for col_i, val in enumerate(row):
            if val == '#':
                rocks[rock_i].add((row_i, col_i))

print(rocks)
height = 0
for time in range(2022+1):
    direction = wind[time%len(wind)]
    