from __future__ import annotations
import os
import timeit
start = timeit.default_timer()
State = tuple[int, int, str]


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = [list(line) for line in f.read().splitlines()]
    for row, line in enumerate(lines):
        for col, c in enumerate(line):
            if c == 'E':
                end_row, end_col = row, col
                lines[row][col] = '.'
            if c == 'S':
                cur_row, cur_col = row, col
                lines[row][col] = '.'
    del row, line, col, c
    dir = '>'

    distance_prev: dict[State, tuple[int, list[State]]] = {
        (cur_row, cur_col, dir): (0, list())}
    border: set[State] = {(cur_row, cur_col, dir)}
    while len(border) > 0:
        new_border: set[State] = set()
        for state in border:
            (cur_row, cur_col, dir) = state
            for new_dir in {
                '>': ['^', 'v'],
                '<': ['^', 'v'],
                '^': ['<', '>'],
                'v': ['<', '>'],
            }[dir]:
                new_state = (cur_row, cur_col, new_dir)
                if new_state not in distance_prev or distance_prev[new_state][0] > distance_prev[state][0] + 1000:
                    distance_prev[new_state] = (
                        distance_prev[state][0] + 1000, [state])
                    new_border.add(new_state)
                elif distance_prev[new_state][0] == distance_prev[state][0] + 1000:
                    distance_prev[new_state][1].append(state)
                    assert len(distance_prev[new_state][1]) == len(
                        set(distance_prev[new_state][1]))
                    new_border.add(new_state)
            new_row, new_col = {
                '>': (cur_row+0, cur_col+1),
                'v': (cur_row+1, cur_col+0),
                '<': (cur_row+0, cur_col-1),
                '^': (cur_row-1, cur_col+0),
            }[dir]
            if lines[new_row][new_col] == '#':
                continue
            new_state = (new_row, new_col, dir)
            if new_state not in distance_prev or distance_prev[new_state][0] > distance_prev[state][0] + 1:
                distance_prev[new_state] = (
                    distance_prev[state][0] + 1, [state])
                new_border.add(new_state)
            elif distance_prev[new_state][0] == distance_prev[state][0] + 1:
                distance_prev[new_state][1].append(state)
                assert len(distance_prev[new_state][1]) == len(
                    set(distance_prev[new_state][1]))
                new_border.add(new_state)
        border = new_border

    best_distance = min(distance_prev[(end_row, end_col, dir)]
                        for dir in ['>', '^', '<', 'v'])[0]
    print('best_distance:', best_distance)
    print('time for best_distance:', timeit.default_timer()-start)

    border = set(filter(
        lambda state: distance_prev[state][0] == best_distance,
        [(end_row, end_col, '<'),
         (end_row, end_col, '>'),
         (end_row, end_col, '^'),
         (end_row, end_col, 'v')]))
    while len(border) > 0:
        new_border: set[State] = set()
        for state in border:
            (cur_row, cur_col, dir) = state
            lines[cur_row][cur_col] = 'O'
            for new_state in distance_prev[state][1]:
                new_border.add(new_state)
        border = new_border
    print(sum(line.count('O') for line in lines))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
