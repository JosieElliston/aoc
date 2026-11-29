import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    rocks: list[list[str]] = [list(line) for line in f.read().splitlines()]

print()
print('\n'.join(''.join(line) for line in rocks))

def tilt_north(rocks: list[list[str]]):
    for row0 in range(len(rocks)):
        for col0 in range(len(rocks[row0])):
            if rocks[row0][col0] != 'O':
                continue
            row = row0
            while row >= 1 and rocks[row-1][col0] == '.':
                rocks[row][col0] = '.'
                rocks[row-1][col0] = 'O'
                row -= 1

tilt_north(rocks)

print()
print('\n'.join(''.join(line) for line in rocks))
print()

s = 0
for row0 in range(len(rocks)):
    print(''.join(rocks[row0]))
    # print(len(rocks)-row0, len(rocks[row0]) - rocks[row0].count('.'))
    print()
    # s += (len(rocks)-row0) * (len(rocks[row0]) - rocks[row0].count('.'))
    s += (len(rocks)-row0) * (rocks[row0].count('O'))
print(s)