import itertools
import os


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


# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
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


def is_inside(row0: int, col0: int) -> bool:
    if lines[row0][col0] != '.':
        return False
    print()
    crossings = 0
    inside_pipe = False
    for col in range(col0, len(lines[row0])):
        print(f'inside_pipe: {inside_pipe}')
        print(f'lines[row0][col]: {lines[row0][col]}')
        print(f'crossings: {crossings}')
        if inside_pipe:
            if lines[row0][col] == '|':
                assert False
            if lines[row0][col] == '-':
                crossings += 0
                inside_pipe = True
            if lines[row0][col] == 'L':
                assert False
            if lines[row0][col] == 'J':
                crossings += 1
                inside_pipe = False
            if lines[row0][col] == '7':
                crossings += 1
                inside_pipe = False
            if lines[row0][col] == 'F':
                assert False
        else:
            if lines[row0][col] == '|':
                crossings += 2
                inside_pipe = False
            if lines[row0][col] == '-':
                assert False
            if lines[row0][col] == 'L':
                crossings += 1
                inside_pipe = True
            if lines[row0][col] == 'J':
                assert False
            if lines[row0][col] == '7':
                assert False
            if lines[row0][col] == 'F':
                crossings += 1
                inside_pipe = True
    
    print(f'inside_pipe: {inside_pipe}')
    print(f'lines[row0][col]: {lines[row0][len(lines[row0])-1]}')
    print(f'crossings: {crossings}')

    assert crossings % 2 == 0
    return crossings % 4 == 2


temp = [['#' if is_inside(row, col) else '.' for col, c in enumerate(
    line)] for row, line in enumerate(lines)]
print()
print('\n'.join(''.join(line) for line in temp))

print(sum(sum(is_inside(row, col)
      for col in range(len(lines[row]))) for row in range(len(lines))))
