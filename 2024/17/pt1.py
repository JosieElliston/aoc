from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test0.txt', 'r') as f:
        f_str = f.read().splitlines()
    reg_a: int = int(f_str[0].split(': ')[1])
    reg_b: int = int(f_str[1].split(': ')[1])
    reg_c: int = int(f_str[2].split(': ')[1])
    arr = list(map(int, f_str[4].split(': ')[1].split(',')))

    ptr = 0
    out = list()

    while ptr < len(arr):
        # print()
        # print('arr:', ','.join(map(str, arr)))
        # print('reg:', reg_a, reg_b, reg_c)
        # print('ptr:', ptr, arr[ptr], arr[ptr+1])
        literal = arr[ptr+1]
        match arr[ptr+1]:
            case 0:
                combo = 0
            case 1:
                combo = 1
            case 2:
                combo = 2
            case 3:
                combo = 3
            case 4:
                combo = reg_a
            case 5:
                combo = reg_b
            case 6:
                combo = reg_c
            case 7:
                combo = None
            case _:
                raise ValueError
        match arr[ptr]:
            case 0:
                assert combo is not None
                reg_a = reg_a // (2**combo)
            case 1:
                reg_b = reg_b ^ literal
            case 2:
                assert combo is not None
                reg_b = combo % 8
            case 3:
                if reg_a != 0:
                    # assert literal % 2 == 0
                    ptr = literal
                    continue
            case 4:
                reg_b = reg_b ^ reg_c
            case 5:
                assert combo is not None
                # print('out:', combo % 8)
                out.append(combo % 8)
            case 6:
                assert combo is not None
                reg_b = reg_a // (2**combo)
            case 7:
                assert combo is not None
                reg_c = reg_a // (2**combo)
            case _:
                raise ValueError
        ptr += 2
    print('arr:', ','.join(map(str, arr)))
    print('registers:', reg_a, reg_b, reg_c)
    print('out:', ','.join(map(str, out)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
