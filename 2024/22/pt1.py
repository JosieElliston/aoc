from __future__ import annotations
import os
import timeit
start = timeit.default_timer()

# def print_lines(lines) -> None:
#     print('\n'.join(''.join(str(c) for c in line) for line in lines))

def next(secret: int) -> int:
    M = 16777216
    secret ^= secret * 64
    secret %= M
    secret ^= secret // 32
    secret %= M
    secret ^= secret * 2048
    secret %= M
    return secret

def next_n(secret: int, n: int) -> int:
    for _ in range(n):
        secret = next(secret)
    return secret

def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = list(map(int, f.read().splitlines()))
    
    s = 0
    for line in lines:
        s += next_n(line, 2000)
    print(s)
    


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
