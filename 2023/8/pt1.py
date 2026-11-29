import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    # lines = f.read().splitlines()
    instructions, nodes_str = f.read().split('\n\n')
    nodes: dict[str, tuple[str, str]] = dict()
    for line in nodes_str.splitlines():
        root, to = line.split(' = ')
        to = to.removeprefix('(')
        to = to.removesuffix(')')
        left, right = to.split(', ')
        nodes[root] = (left, right)

print(f'instruction: {instructions}')
print(nodes)

node = 'AAA'
instruction_i = 0
instruction_count = 0
while node != 'ZZZ':
    # print(node)
    # if instruction_count > 10:
    #     break
    instruction = instructions[instruction_i]
    if instruction == 'L':
        node = nodes[node][0]
    elif instruction == 'R':
        node = nodes[node][1]
    else:
        assert False
    instruction_i += 1
    instruction_i %= len(instructions)
    instruction_count += 1
print(instruction_count)