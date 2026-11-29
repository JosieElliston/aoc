from __future__ import annotations
from collections import defaultdict
import os


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))

def count_accessible(connections: dict[str, list[str]], start: str) -> int:
    visited: set[str] = set()
    border: set[str] = {start}
    while True:
        new_border: set[str] = set()
        for node in border:
            if node in visited:
                continue
            visited.add(node)
            new_border.update(connections[node])
        border = new_border
        if len(border) == 0:
            break
    return len(visited)

def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # names: list[str] = list()
        # id_of_name: dict[str, int] = dict()
        # connections: dict[int, list[int]] = defaultdict(list)
        # for line in f.read().splitlines():
        #     source_name, target_str = line.split(': ')
        #     if source_name not in id_of_name:
        #         id_of_name[source_name] = len(names)
        #         names.append(source_name)
        #     for target_name in target_str.split(' '):
        #         if target_name not in id_of_name:
        #             id_of_name[target_name] = len(names)
        #             names.append(target_name)
        #         connections[id_of_name[source_name]].append(
        #             id_of_name[target_name])
        # connections = dict(connections)

        connections: dict[str, list[str]] = defaultdict(list)
        for line in f.read().splitlines():
            source, target_str = line.split(': ')
            for target in target_str.split(' '):
                connections[source].append(
                    target)
                connections[target].append(
                    source)
        connections = dict(connections)

    # find cuts using visualization
    # cuts = cmj/qhd, jll/lnf, kkp/vtv
    # cuts = [('hfx', 'pzl'), ('bvb', 'cmg'), ('nvd', 'jqt')]
    cuts = [('cmj', 'qhd'), ('jll', 'lnf'), ('kkp', 'vtv')]
    for left, right in cuts:
        connections[left].remove(right)
        connections[right].remove(left)
    
    # print(connections)
    count1 = count_accessible(connections, cuts[0][0])
    count2 = count_accessible(connections, cuts[0][1])
    print(count1)
    print(count2)
    print(count1*count2)
    


if __name__ == '__main__':
    main()
