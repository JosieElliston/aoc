import functools
import os
# import itertools
import timeit
# import numpy

# 1.387706250010524 s

with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    lines: list[tuple[str, tuple[int, ...]]] = list()
    for line in f.read().splitlines():
        springs, group_lens = line.split(' ')
        lines.append(
            ('?'.join([springs]*5), tuple(map(int, group_lens.split(',')))*5))

# print(f'lines: {lines}')

@functools.cache
def valid_count(springs: str, group_lens: tuple[int, ...], prev_spring: bool) -> int:
    # print(''.join(springs), group_lens)
    if len(group_lens) == 0:
        return int('#' not in springs)
    elif len(springs) == 0:
        return int(len(group_lens) == 1 and group_lens[0] == 0)
    elif springs[0] == '.':
        if prev_spring and group_lens[0] != 0:
            return 0
        if group_lens[0] == 0:
            return valid_count(springs[1:], group_lens[1:], False)
        else:
            return valid_count(springs[1:], group_lens, False)
    elif springs[0] == '#':
        if group_lens[0] == 0:
            return 0
        return valid_count(springs[1:], (group_lens[0]-1,) + group_lens[1:], True)
    elif springs[0] == '?':
        return valid_count('.' + springs[1:], group_lens, prev_spring) + valid_count('#' + springs[1:], group_lens, prev_spring)
    else:
        assert False


def main():
    s = 0
    for springs, group_lens in lines:
        c = valid_count(springs, group_lens, False)
        # print(''.join(springs), group_lens, c)
        s += c
    print(s)


start = timeit.default_timer()
main()
end = timeit.default_timer()
print(f'time: {end-start}')
