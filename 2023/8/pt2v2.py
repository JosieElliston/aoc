import os
# import numpy as np
import math

with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    # lines = f.read().splitlines()
    instructions, nodes_str = f.read().split('\n\n')
    node_mapping: dict[str, tuple[str, str]] = dict()
    for line in nodes_str.splitlines():
        root, to = line.split(' = ')
        to = to.removeprefix('(')
        to = to.removesuffix(')')
        left, right = to.split(', ')
        node_mapping[root] = (left, right)

# print(f'instruction: {instructions}')
# print(node_mapping)

def stepped(node: str, instruction_count: int) -> str:
    instruction = instructions[instruction_count % len(instructions)]
    if instruction == 'L':
        return node_mapping[node][0]
    elif instruction == 'R':
        return node_mapping[node][1]
    else:
        assert False

starts = list(filter(lambda node: node[-1] == 'A', node_mapping.keys()))
# print(len(starts))
# cycle_offset: list[int] = list()
cycle_lengths: list[int] = list()
for start in starts:
    node = start
    instruction_count = 0
    while node[-1] != 'Z':
        node = stepped(node, instruction_count)
        instruction_count += 1
    # cycle_offset.append(instruction_count)
    node = stepped(node, instruction_count)
    
    # TODO: im resetting the instruction_count when only the cycle_count should be reset WTF
    instruction_count = 0
    instruction_count += 1
    while node[-1] != 'Z':
        node = stepped(node, instruction_count)
        instruction_count += 1
    cycle_lengths.append(instruction_count)
print(f'cycle_lengths: {cycle_lengths}')
print(f'lcm: {math.lcm(*cycle_lengths)}')