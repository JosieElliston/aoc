import itertools
import os

# 3501 high


def connects_up(char: str) -> bool:
    return char in {'|', 'L', 'J'}


def connects_down(char: str) -> bool:
    return char in {'|', 'F', '7'}


def connects_left(char: str) -> bool:
    return char in {'-', 'J', '7'}


def connects_right(char: str) -> bool:
    return char in {'-', 'L', 'F'}


def char_of_start(start_row: int, start_col: int) -> str:
    chars = {'|',
             '-',
             'L',
             'J',
             '7',
             'F'}
    row_1, col_1 = start_row+1, start_col
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_up(lines[row_1][col_1]):
            chars = set(filter(connects_down, chars))

    row_1, col_1 = start_row-1, start_col
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_down(lines[row_1][col_1]):
            chars = set(filter(connects_up, chars))

    row_1, col_1 = start_row, start_col+1
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_left(lines[row_1][col_1]):
            chars = set(filter(connects_right, chars))

    row_1, col_1 = start_row, start_col-1
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_right(lines[row_1][col_1]):
            chars = set(filter(connects_left, chars))

    assert len(chars) == 1
    return chars.pop()


with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = [list(line) for line in f.read().splitlines()]

Index = tuple[int, int]
in_loop: list[list[bool]] = [[False for _ in line] for line in lines]
start_row = lines.index(list(filter(lambda line: 'S' in line, lines))[0])
boundary: list[Index] = [(start_row, lines[start_row].index('S'))]
in_loop[boundary[0][0]][boundary[0][1]] = True
start_col = boundary[0][1]
lines[start_row][start_col] = char_of_start(start_row, start_col)

while len(boundary) != 0:
    row, col = boundary.pop()

    if connects_down(lines[row][col]) or (start_row, start_col) == (row, col):
        row_1, col_1 = row+1, col
        if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
            if connects_up(lines[row_1][col_1]):
                # print('connects_up')
                if not in_loop[row_1][col_1]:
                    in_loop[row_1][col_1] = True
                    boundary.append((row_1, col_1))

    if connects_up(lines[row][col]) or (start_row, start_col) == (row, col):
        row_1, col_1 = row-1, col
        if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
            if connects_down(lines[row_1][col_1]):
                # print('connects_down')
                if not in_loop[row_1][col_1]:
                    in_loop[row_1][col_1] = True
                    boundary.append((row_1, col_1))

    if connects_left(lines[row][col]) or (start_row, start_col) == (row, col):
        row_1, col_1 = row, col-1
        if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
            if connects_right(lines[row_1][col_1]):
                # print('connects_right')
                if not in_loop[row_1][col_1]:
                    in_loop[row_1][col_1] = True
                    boundary.append((row_1, col_1))

    if connects_right(lines[row][col]) or (start_row, start_col) == (row, col):
        row_1, col_1 = row, col+1
        if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
            if connects_left(lines[row_1][col_1]):
                # print('connects_left')
                if not in_loop[row_1][col_1]:
                    in_loop[row_1][col_1] = True
                    boundary.append((row_1, col_1))

# print(max(max([0] + list(c for c in line if c != infinity)) for line in in_loop))
# print(visited_max)

lines = [[c if in_loop[row][col] else '.' for col,
          c in enumerate(line)] for row, line in enumerate(lines)]
# lines = [['#' if in_loop[row][col] else '.' for col, c in enumerate(line)] for row, line in enumerate(lines)]
print('\n'.join(''.join(line) for line in lines))

is_wall: list[list[bool]] = [[False for _ in range(
    len(lines[0])*3)] for _ in range(len(lines)*3)]

for row, line in enumerate(lines):
    for col, c in enumerate(line):
        if c == '|':
            is_wall[3*row][3*col+1] = True
            is_wall[3*row+1][3*col+1] = True
            is_wall[3*row+2][3*col+1] = True
        elif c == '-':
            is_wall[3*row+1][3*col] = True
            is_wall[3*row+1][3*col+1] = True
            is_wall[3*row+1][3*col+2] = True
        elif c == 'L':
            is_wall[3*row][3*col+1] = True
            is_wall[3*row+1][3*col+1] = True
            is_wall[3*row+1][3*col+2] = True
        elif c == 'J':
            is_wall[3*row][3*col+1] = True
            is_wall[3*row+1][3*col+1] = True
            is_wall[3*row+1][3*col] = True
        elif c == '7':
            is_wall[3*row+1][3*col+1] = True
            is_wall[3*row+2][3*col+1] = True
            is_wall[3*row+1][3*col] = True
        elif c == 'F':
            is_wall[3*row+1][3*col+1] = True
            is_wall[3*row+2][3*col+1] = True
            is_wall[3*row+1][3*col+2] = True
        else:
            assert c == '.'


print()
print('\n'.join(''.join('#' if c else '.' for c in line) for line in is_wall))

boundary: list[Index] = [(0, 0)]
outside: list[list[bool]] = [[False for _ in is_wall[0]] for _ in is_wall]
outside[boundary[0][0]][boundary[0][1]] = True
while len(boundary) != 0:
    row, col = boundary.pop()
    # print()
    # print('\n'.join(''.join('#' if c else '.' for c in line) for line in outside))
    
    row_1, col_1 = row+1, col
    if 0 <= row_1 < len(is_wall) and 0 <= col_1 < len(is_wall[row_1]):
        if not is_wall[row_1][col_1] and not outside[row_1][col_1]:
            outside[row_1][col_1] = True
            boundary.append((row_1, col_1))
    
    row_1, col_1 = row-1, col
    if 0 <= row_1 < len(is_wall) and 0 <= col_1 < len(is_wall[row_1]):
        if not is_wall[row_1][col_1] and not outside[row_1][col_1]:
            outside[row_1][col_1] = True
            boundary.append((row_1, col_1))
    
    row_1, col_1 = row, col+1
    if 0 <= row_1 < len(is_wall) and 0 <= col_1 < len(is_wall[row_1]):
        if not is_wall[row_1][col_1] and not outside[row_1][col_1]:
            outside[row_1][col_1] = True
            boundary.append((row_1, col_1))
    
    row_1, col_1 = row, col-1
    if 0 <= row_1 < len(is_wall) and 0 <= col_1 < len(is_wall[row_1]):
        if not is_wall[row_1][col_1] and not outside[row_1][col_1]:
            outside[row_1][col_1] = True
            boundary.append((row_1, col_1))

print()
print('\n'.join(''.join('#' if c else '.' for c in line) for line in outside))

s = 0
for row in range(len(lines)):
    for col in range(len(lines[row])):
        s += all(
            not outside[row_1][col_1]
            for col_1 in range(3*col, 3*col+3)
            for row_1 in range(3*row, 3*row+3)
        )

print(s)