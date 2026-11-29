from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))

# visited: set[tuple[int, int, str]] = set()
# def score(pos_row: int, pos_col: int, dir: str) -> int:
#     if lines[pos_row][pos_col] == 'E':
#         return 0
#     ret = 100000000000
    # for new_dir in {
    #     '>': ['^', 'v'],
    #     '<': ['^', 'v'],
    #     '^': ['<', '>'],
    #     'v': ['<', '>'],
    # }[dir]:
    #     if (pos_row, pos_col, new_dir) not in visited:
    #         ret = min(ret, score(pos_row, pos_col, new_dir)) + 1000
    #         visited.add((pos_row, pos_col, new_dir))
    # for new_row, new_col in [
    #     (pos_row+0, pos_col+1),
    #     (pos_row+1, pos_col+0),
    #     (pos_row+0, pos_col-1),
    #     (pos_row-1, pos_col+0),
    # ]:
    #     if (new_row, new_col, dir) not in visited:
    #         if lines[new_row][new_col] != '#':
    #             ret = min(ret, score(new_row, new_col, dir))
    #         visited.add((new_row, new_col, dir))
#     return ret


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        global lines
        lines = [list(line) for line in f.read().splitlines()]
    for row, line in enumerate(lines):
        for col, c in enumerate(line):
            if c == 'E':
                end_row, end_col = row, col
            if c == 'S':
                pos_row, pos_col = row, col
                # lines[row][col] = '.'
    del row
    del col
    del line
    del c
    dir = '>'

    distance: dict[tuple[int, int, str], int] = {(pos_row, pos_col, dir): 0}
    border: set[tuple[int, int, str]] = {(pos_row, pos_col, dir)}

    while len(border) > 0:
        print(len(border))
        new_border: set[tuple[int, int, str]] = set()
        for state in border:
            (pos_row, pos_col, dir) = state
            for new_dir in {
                '>': ['^', 'v'],
                '<': ['^', 'v'],
                '^': ['<', '>'],
                'v': ['<', '>'],
            }[dir]:
                new_state = (pos_row, pos_col, new_dir)
                if new_state not in distance or distance[new_state] > distance[state] + 1000:
                    distance[new_state] = distance[state] + 1000
                    new_border.add(new_state)
            new_row, new_col = {
                '>': (pos_row+0, pos_col+1),
                'v': (pos_row+1, pos_col+0),
                '<': (pos_row+0, pos_col-1),
                '^': (pos_row-1, pos_col+0),
            }[dir]
            if lines[new_row][new_col] == '#':
                continue
            new_state = (new_row, new_col, dir)
            if new_state not in distance or distance[new_state] > distance[state] + 1:
                distance[new_state] = distance[state] + 1
                new_border.add(new_state)
        border = new_border

    print(min(distance[(end_row, end_col, dir)]
          for dir in ['>', '^', '<', 'v']))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
