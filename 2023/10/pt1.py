import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = f.read().splitlines()
    
Index = tuple[int, int]
infinity = 10000000000000
distances: list[list[int]] = [[infinity for _ in line] for line in lines]
start_row = lines.index(list(filter(lambda line: 'S' in line, lines))[0])
boundary: list[Index] = [(start_row, lines[start_row].index('S'))]
distances[boundary[0][0]][boundary[0][1]] = 0
print(boundary)
visited_max = 0

def connects_up(char: str) -> bool:
    return char in {'|', 'L', 'J'}

def connects_down(char: str) -> bool:
    return char in {'|', 'F', '7'}

def connects_left(char: str) -> bool:
    return char in {'-', 'J', '7'}

def connects_right(char: str) -> bool:
    return char in {'-', 'L', 'F'}


while len(boundary) != 0:
    row, col = boundary.pop()
    # for step in [
    #     (item[0] + 1, item[1]),
    #     (item[0] - 1, item[1]),
    #     (item[0], item[1] + 1),
    #     (item[0], item[1] - 1),
    # ]:
    # step = (item[0] + 1, item[1])
    print(boundary)
    row_1, col_1 = row+1, col
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_up(lines[row_1][col_1]):
            # print('connects_up')
            if distances[row_1][col_1] >= distances[row][col]+1:
                distances[row_1][col_1] = distances[row][col]+1
                # print('append')
                boundary.append((row_1, col_1))
                visited_max = max(visited_max, distances[row][col]+1)
    
    row_1, col_1 = row-1, col
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_down(lines[row_1][col_1]):
            # print('connects_down')
            if distances[row_1][col_1] >= distances[row][col]+1:
                distances[row_1][col_1] = distances[row][col]+1
                boundary.append((row_1, col_1))
                visited_max = max(visited_max, distances[row][col]+1)

    row_1, col_1 = row, col-1
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_right(lines[row_1][col_1]):
            # print('connects_right')
            if distances[row_1][col_1] >= distances[row][col]+1:
                distances[row_1][col_1] = distances[row][col]+1
                boundary.append((row_1, col_1))
                visited_max = max(visited_max, distances[row][col]+1)
    
    row_1, col_1 = row, col+1
    if 0 <= row_1 < len(lines) and 0 <= col_1 < len(lines[row_1]):
        if connects_left(lines[row_1][col_1]):
            # print('connects_left')
            if distances[row_1][col_1] >= distances[row][col]+1:
                distances[row_1][col_1] = distances[row][col]+1
                print('append')
                boundary.append((row_1, col_1))
                visited_max = max(visited_max, distances[row][col]+1)

print(max(max([0] + list(c for c in line if c != infinity)) for line in distances))
# print(visited_max)