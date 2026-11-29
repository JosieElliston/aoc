import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    patterns: list[list[str]] = [group.split('\n') for group in f.read().split('\n\n')]

def is_mirror(pattern: list[str], row0: int) -> bool:
    # print()
    # print(row0)
    # print('\n'.join(pattern))
    for row_top in range(row0):
        row_bot = -(row_top - row0) + row0 - 1
        # print(row_top, row_bot)
        # if row_bot < 0:
        #     print('here')
        #     continue
        if row_bot >= len(pattern):
            continue
        if pattern[row_top] != pattern[row_bot]:
            return False
    # return False
    return True

def row_count(pattern: list[str]) -> int:
    for row0 in range(1, len(pattern)):
        if is_mirror(pattern, row0):
            return row0
    return 0

def main():
    s = 0
    for pattern in patterns:
        s += row_count(pattern) * 100

        flipped_pattern = [['A' for _ in range(len(pattern))] for _ in range(len(pattern[0]))]
        for row in range(len(pattern)):
            for col in range(len(pattern[row])):
                flipped_pattern[col][row] = pattern[row][col]
        s += row_count([''.join(line) for line in flipped_pattern])
    print(s)
main()