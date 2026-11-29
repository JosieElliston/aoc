import os
import sys
sys.setrecursionlimit(100000)


Beam = tuple[tuple[int, int], str]

with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = f.read().splitlines()


def stepped_pos(beam: Beam) -> tuple[int, int]:
    (row, col), dir = beam
    if dir == 'up':
        return row-1, col
    elif dir == 'down':
        return row+1, col
    elif dir == 'right':
        return row, col+1
    elif dir == 'left':
        return row, col-1
    else:
        assert False


def energize_count(beam0: Beam) -> int:
    has_beam: list[list[bool]] = [[False for _ in line] for line in lines]
    beams: list[list[set[str]]] = [[set() for _ in line] for line in lines]

    def compute(beam: Beam):
        # print('\n'.join(''.join('#' if c else '.' for c in line) for line in has_beam))
        (row, col), dir = beam
        if not (0 <= row < len(lines)):
            return
        if not (0 <= col < len(lines[0])):
            return
        if dir in beams[row][col]:
            return
        beams[row][col].add(dir)
        has_beam[row][col] = True
        symbol = lines[row][col]
        if symbol == '.':
            compute((stepped_pos(beam), dir))
        elif symbol == '/':
            if dir == 'up':
                compute(((row, col+1), 'right'))
            elif dir == 'down':
                compute(((row, col-1), 'left'))
            elif dir == 'right':
                compute(((row-1, col), 'up'))
            elif dir == 'left':
                compute(((row+1, col), 'down'))
            else:
                assert False
        elif symbol == '\\':
            if dir == 'up':
                compute(((row, col-1), 'left'))
            elif dir == 'down':
                compute(((row, col+1), 'right'))
            elif dir == 'right':
                compute(((row+1, col), 'down'))
            elif dir == 'left':
                compute(((row-1, col), 'up'))
            else:
                assert False
        elif symbol == '|':
            if dir == 'up':
                compute(((row-1, col), 'up'))
            elif dir == 'down':
                compute(((row+1, col), 'down'))
            elif dir == 'right':
                compute(((row-1, col), 'up'))
                compute(((row+1, col), 'down'))
            elif dir == 'left':
                compute(((row-1, col), 'up'))
                compute(((row+1, col), 'down'))
            else:
                assert False
        elif symbol == '-':
            if dir == 'up':
                compute(((row, col+1), 'right'))
                compute(((row, col-1), 'left'))
            elif dir == 'down':
                compute(((row, col+1), 'right'))
                compute(((row, col-1), 'left'))
            elif dir == 'right':
                compute(((row, col+1), 'right'))
            elif dir == 'left':
                compute(((row, col-1), 'left'))
            else:
                assert False
        else:
            assert False
    compute(beam0)
    return sum(sum(line) for line in has_beam)


# print(f'lines: {lines}')
s = 0
for row in range(len(lines)):
    s = max(s, energize_count(((row, 0), 'right')))
    s = max(s, energize_count(((row, len(lines[0])-1), 'left')))
for col in range(len(lines[0])):
    s = max(s, energize_count(((0, col), 'down')))
    s = max(s, energize_count(((len(lines)-1, col), 'up')))
print(s)
# print(energize_count(((0, 0), 'right')))
