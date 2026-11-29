from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().splitlines()

    ret = 0
    col = 0
    while col < len(lines[-1]):
        op = lines[-1][col]
        if op == '+':
            acc = 0
        elif op == '*':
            acc = 1
        else:
            raise ValueError
        while col < len(lines[-1]):
            num = ''.join(lines[row][col] for row in range(len(lines)-1))
            col += 1
            if set(num) == {' '}:
                break
            if op == '+':
                acc += int(num)
            elif op == '*':
                acc *= int(num)
            else:
                raise ValueError
        ret += acc
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
