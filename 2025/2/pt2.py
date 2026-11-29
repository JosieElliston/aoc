# top 265 for part 2

from __future__ import annotations
import os
import timeit
# from utils import *
start = timeit.default_timer()


def is_invalid(id_int: int) -> bool:
    id = str(id_int)
    for l in range(1, len(id)//2 + 1):
        s = id[:l]
        if id == (len(id)//len(s)) * s:
            return True
    return False


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().split(',')
    ret = 0
    for line in lines:
        lo, hi = map(int, line.split('-'))
        for id in range(lo, hi+1):
            if is_invalid(id):
                ret += id
    print(ret)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
