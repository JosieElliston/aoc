from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))

def main() -> None:
    a: int = 51342988
    b: int = 0
    c: int = 0
    
    out = list()
    while a != 0:
        b = a % 8
        b = b ^ 3
        c = a // 2**b
        b = b ^ c
        b = b ^ 3
        a = a // 2**3
        out.append(b % 8)

    
    # print('arr:', ','.join(map(str, arr)))
    # print('registers:', reg_a, reg_b, reg_c)
    print('out:', ','.join(map(str, out)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
