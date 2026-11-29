from codecs import ascii_decode
import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = f.read().replace('\n', '').split(',')

print(f'lines: {lines}')

def has(line: str) -> int:
    s = 0
    for c in line:
        s += ord(c)
        s *= 17
    s %= 256
    return s

def main():
    s = 0
    for line in lines:
        s += has(line)
    print(s)
main()