import os


with open(os.path.dirname(__file__) + '/data.txt', 'r') as f:
    lines = f.read().splitlines()


# mapping from row, col to what part number (if any) overlap that cell
numbers: list[list[int | None]] = [[None for _ in line] for line in lines]
for row, line in enumerate(lines):
    col = 0
    while col < len(line):
        if line[col].isnumeric():
            col0 = col
            num = ''
            while col < len(line) and line[col].isnumeric():
                num += line[col]
                col += 1
            for c in range(col0, col):
                numbers[row][c] = int(num)
        col += 1


s = 0
for row0 in range(len(lines)):
    for col0 in range(len(lines[row0])):
        if lines[row0][col0] == '*':
            adj_nums: set[int] = set()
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
                if numbers[row][col] != None:
                    adj_nums.add(numbers[row][col])
            if len(adj_nums) == 2:
                s += adj_nums.pop() * adj_nums.pop()
print(s)
