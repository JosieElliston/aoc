from __future__ import annotations
import itertools
import os
import timeit
start = timeit.default_timer()

def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))

def is_valid(n: int) -> bool:
    s = str(n)
    for l, r in itertools.pairwise(s):
        if int(l) > int(r):
            return False
    for i in range(1, len(s)-2):
        l, ml, mr, r = s[i-1], s[i], s[i+1], s[i+2]
        if l != ml and ml == mr and mr != r:
            return True
    if s[0] == s[1] and s[1] != s[2]:
        return True
    if s[-1] == s[-2] and s[-2] != s[-3]:
        return True
    return False

def main() -> None:
    print(sum(map(is_valid, range(193651, 649729+1))))
    


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
