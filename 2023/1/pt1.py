import os
with open(os.path.dirname(__file__) + '/data.txt', 'r') as f:
    # lines: list[str] = [line for line in f.readlines().]
    lines = f.read().splitlines()

# print(f'lines: {lines}')

def get_forward(line: str) -> int:
    while True:
        if line[0].isnumeric():
            return 10 * int(line[0])
        line = line[1:]


def get_backward(line: str) -> int:
    while True:
        if line[-1].isnumeric():
            return int(line[-1])
        line = line[:-1]


s = 0
for line in lines:
    print(f'line: {line}')
    print(get_forward(line))
    print(get_backward(line))
    s += get_forward(line)
    s += get_backward(line)
print(s)
