import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    patterns: list[list[str]] = [group.split(
        '\n') for group in f.read().split('\n\n')]

# 23236 incorrect

def is_mirror(pattern: list[str], row0: int) -> bool:
    # print()
    # print(row0)
    # print('\n'.join(pattern))
    for row_top in range(row0):
        row_bot = -(row_top - row0) + row0 - 1
        if row_bot >= len(pattern):
            continue
        if pattern[row_top] != pattern[row_bot]:
            return False
    return True


def valid_rows(pattern: list[str]) -> list[int]:
    ret = list()
    for row0 in range(1, len(pattern)):
        if is_mirror(pattern, row0):
            # return [row0]
            ret.append(row0)
    return ret


def valid_cols(pattern: list[str]) -> list[int]:
    flipped_pattern = [
        ['A' for _ in range(len(pattern))] for _ in range(len(pattern[0]))]
    for row in range(len(pattern)):
        for col in range(len(pattern[row])):
            flipped_pattern[col][row] = pattern[row][col]
    return valid_rows([''.join(line) for line in flipped_pattern])

# def score(pattern: list[str]) -> int:
#     s = 0
#     s += valid_rows(pattern) * 100

#     flipped_pattern = [
#         ['A' for _ in range(len(pattern))] for _ in range(len(pattern[0]))]
#     for row in range(len(pattern)):
#         for col in range(len(pattern[row])):
#             flipped_pattern[col][row] = pattern[row][col]
#     s += valid_rows([''.join(line) for line in flipped_pattern])
#     return s


def smudge_score(pattern: list[str]) -> int:
    # print()
    # print('\n'.join(pattern))
    ret = 0
    valid_rows0 = valid_rows(pattern)
    valid_cols0 = valid_cols(pattern)
    assert len(valid_rows0) + len(valid_cols0) == 1
    for row in range(len(pattern)):
        for col in range(len(pattern[0])):
            new_pattern = [list(line) for line in pattern]
            if new_pattern[row][col] == '.':
                new_pattern[row][col] = '#'
            else:
                new_pattern[row][col] = '.'
            new_pattern = [''.join(line) for line in new_pattern]
            valid_rows1 = valid_rows(new_pattern)
            valid_cols1 = valid_cols(new_pattern)
            if valid_rows1 != [] and valid_rows0 != valid_rows1:
                # print(row, col)
                diff = set(valid_rows1) - set(valid_rows0)
                assert len(diff) == 1
                return diff.pop() * 100
                assert ret == 0
                ret = diff.pop() * 100
                # return s
            if valid_cols1 != [] and valid_cols0 != valid_cols1:
                # print(row, col)
                diff = set(valid_cols1) - set(valid_cols0)
                assert len(diff) == 1
                return diff.pop()
                assert ret == 0
                ret = diff.pop()

    assert ret != 0
    return ret
    assert False


def main():
    s = 0
    for pattern in patterns:
        s += smudge_score(pattern)
    print(s)


main()
