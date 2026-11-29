import os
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

print(f'instruction: {instructions}')
print(node_mapping)

nodes = list(filter(lambda node: node[-1] == 'A', node_mapping.keys()))
instruction_i = 0
instruction_count = 0
while any(node[-1] != 'Z' for node in nodes):
    instruction = instructions[instruction_i]
    if instruction == 'L':
        for i, node in enumerate(nodes):
            nodes[i] = node_mapping[node][0]
    elif instruction == 'R':
        for i, node in enumerate(nodes):
            nodes[i] = node_mapping[node][1]
    else:
        assert False
    instruction_i += 1
    instruction_i %= len(instructions)
    instruction_count += 1
print(instruction_count)