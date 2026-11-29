import os


def is_symbol_adj(lines: list[str], row0: int, col0: int) -> bool:
    for row_d, col_d in [
        (-1, -1),
        (-1, 0),
        (-1, 1),
        (0, -1),
        (0, 1),
        (1, -1),
        (1, 0),
        (1, 1),
    ]:  
        row, col = row0 + row_d, col0 + col_d
        if not (0 <= row < len(lines)):
            continue
        if not (0 <= col < len(lines[row])):
            continue
        if lines[row][col] == '.':
            continue
        if not lines[row][col].isnumeric():
            return True
    return False


with open(os.path.dirname(__file__) + '/data.txt', 'r') as f:
    lines = f.read().splitlines()

s = 0
for row, line in enumerate(lines):
    col = 0
    while col < len(line):
        if line[col].isnumeric():
            is_counted = False
            num = ''
            while col < len(line) and line[col].isnumeric():
                num += line[col]
                is_counted = is_counted or is_symbol_adj(lines, row, col)
                col += 1
            if is_counted:
                s += int(num)
        col += 1


print(f'lines: {lines}')

print(s)
