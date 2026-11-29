import os

Pattern = list[list[bool]]


def print_pattern(pattern: Pattern) -> None:
    print('\n'.join(''.join('#' if c else '.' for c in line)
          for line in pattern))


def transposed(pattern: Pattern) -> Pattern:
    return [
        [pattern[row][col]
         for row in range(len(pattern))]
        for col in range(len(pattern[0]))]


def fold_half(pattern: Pattern) -> Pattern:
    assert len(pattern) % 2 == 0
    new_pattern = list()
    for row_top in range(len(pattern) // 2):
        row_bot = len(pattern) - row_top - 1
        new_pattern.append([pattern[row_top][col] != pattern[row_bot][col]
                           for col in range(len(pattern[0]))])
    assert len(new_pattern) * 2 == len(pattern)
    return new_pattern


def get_folded(pattern: Pattern, row: int) -> Pattern:
    assert 0 < row < len(pattern)
    if row < len(pattern) / 2:
        row_top = 0
        row_bot = -(row_top - row) + row
        assert 0 <= row_top < row_bot < len(pattern)
    else:
        row_bot = len(pattern)
        row_top = -(row_bot - row) + row
        assert 0 <= row_top < row_bot <= len(pattern)
    return fold_half(pattern[row_top:row_bot])


def valid_rows(pattern: Pattern) -> set[int]:
    rows = set()
    for row in range(1, len(pattern)):
        if sum(sum(map(int, line)) for line in get_folded(pattern, row)) == 0:
            rows.add(row)
    return rows


def valid_smudge_rows(pattern: Pattern) -> set[int]:
    rows = set()
    for row in range(1, len(pattern)):
        if sum(sum(map(int, line)) for line in get_folded(pattern, row)) == 1:
            rows.add(row)
    return rows


def pt1(pattern: Pattern) -> int:
    rows = valid_rows(pattern)
    cols = valid_rows(transposed(pattern))
    assert len(rows) + len(cols) == 1
    if len(rows) == 1:
        return rows.pop() * 100
    else:
        return cols.pop()


def pt2(pattern: Pattern) -> int:
    rows = valid_smudge_rows(pattern)
    cols = valid_smudge_rows(transposed(pattern))
    assert len(rows) + len(cols) == 1
    if len(rows) == 1:
        return rows.pop() * 100
    else:
        return cols.pop()


# def pt2(pattern: Pattern) -> int:
#     # print()
#     # print_pattern(pattern)
#     # there are always two valid smudges
#     ret = 0
#     valid_rows0 = valid_rows(pattern)
#     valid_cols0 = valid_rows(transposed(pattern))
#     valid_smudges = 0
#     for row in range(len(pattern)):
#         for col in range(len(pattern[0])):
#             unsmudged: Pattern = deepcopy(pattern)
#             unsmudged[row][col] = not unsmudged[row][col]
#             # print()
#             # print('unsmudged')
#             # print_pattern(unsmudged)
#             valid_rows1 = valid_rows(unsmudged)
#             valid_cols1 = valid_rows(transposed(unsmudged))
#             if len(valid_rows1) != 0 and valid_rows0 != valid_rows1:
#                 assert not (len(valid_cols1) != 0 and valid_cols0 != valid_cols1)
#                 valid_smudges += 1
#                 # print()
#                 # print('unsmudged')
#                 # print_pattern(unsmudged)
#                 # print(row, col, valid_rows1)
#                 diff = valid_rows1 - valid_rows0
#                 assert len(diff) == 1
#                 # return diff.pop() * 100
#                 # if ret != 0:
#                 #     print('ret should be zero')
#                     # print()
#                     # print_pattern(pattern)
#                     # print()
#                     # print('unsmudged')
#                     # print_pattern(unsmudged)
#                 s = diff.pop() * 100
#                 assert ret == 0 or ret == s
#                 ret = s
#                 # return s
#             if len(valid_cols1) != 0 and valid_cols0 != valid_cols1:
#                 assert not (len(valid_rows1) != 0 and valid_rows0 != valid_rows1)
#                 valid_smudges += 1
#                 # print()
#                 # print('unsmudged')
#                 # print_pattern(unsmudged)
#                 # print(row, col, valid_cols1)
#                 diff = valid_cols1 - valid_cols0
#                 assert len(diff) == 1
#                 # return diff.pop()
#                 # if ret != 0:
#                 #     print('ret should be zero')
#                     # print()
#                     # print_pattern(pattern)
#                     # print()
#                     # print('unsmudged')
#                     # print_pattern(unsmudged)
#                 s = diff.pop()
#                 assert ret == 0 or ret == s
#                 ret = s
#     assert valid_smudges == 2
#     assert ret != 0
#     return ret


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        patterns: list[Pattern] = [[
            [c == '#' for c in line_str]
            for line_str in pattern_str.split('\n')]
            for pattern_str in f.read().split('\n\n')]
    print(f'pt1: {sum(map(pt1, patterns))}')
    print(f'pt2: {sum(map(pt2, patterns))}')


main()
