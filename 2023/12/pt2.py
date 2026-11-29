import os
import itertools
# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines: list[tuple[list[str], list[int]]] = list()
    for line in f.read().splitlines():
        springs, group_lens = line.split(' ')
        lines.append((list(springs+'?'+springs+'?'+springs+'?'+springs+'?'+springs), [int(c) for c in (group_lens+','+group_lens+','+group_lens+','+group_lens+','+group_lens).split(',')]))

print(f'lines: {lines}')

def is_valid(springs: list[str], group_lens: list[int]) -> bool:
    assert '?' not in springs
    group_i = 0
    for key, group in itertools.groupby(springs):
        group = list(group)
        # print(group)
        if key == '#':
            if group_i >= len(group_lens):
                return False
            if len(group) != group_lens[group_i]:
                return False
            group_i += 1
    if group_i != len(group_lens):
        return False
    assert group_i == len(group_lens)
    return True

def valid_count(springs: list[str], group_lens: list[int]) -> int:
    s = 0
    indices = [i for i in range(len(springs)) if springs[i] == '?']
    # print(springs)
    for replace in itertools.product([True, False], repeat=springs.count('?')):
        springs_1 = springs.copy()
        for i, r in zip(indices, replace):
            if r:
                springs_1[i] = '#'
            else:
                springs_1[i] = '.'
        # print(springs_1)
        if is_valid(springs_1, group_lens):
            s += 1
    return s

def main():
    s = 0
    for springs, group_lens in lines:
        s += valid_count(springs, group_lens)
        # assert False
    print(s)
main()