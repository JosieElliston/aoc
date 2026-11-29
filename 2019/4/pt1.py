from __future__ import annotations
import itertools
import os
import timeit
start = timeit.default_timer()

def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))

def is_valid(n: int) -> bool:
    adj_same = False
    for l, r in itertools.pairwise(str(n)):
        if int(l) > int(r):
            return False
        if l == r:
            adj_same = True
    return adj_same

def main() -> None:
    print(sum(map(is_valid, range(193651, 649729+1))))
    


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
