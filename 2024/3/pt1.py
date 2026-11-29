from __future__ import annotations
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        # lines = f.read().splitlines()
        lines = f.read().split('mul')
    ret = 0
    for line in lines:
        # print(line)
        if line[0] != '(':
            continue
        line = line[1:]
        if not line.count(')') > 0:
            continue
        line = line[:line.index(')')]
        # line = line[:-1]
        if not line.count(',') == 1:
            continue
        
        l, r = line.split(',')
        try: 
            l = int(l)
            try:
                r = int(r)
                ret += l*r
            except:
                pass
        except:
            pass
    print(ret)

    # print_lines(lines)


if __name__ == '__main__':
    main()
