from __future__ import annotations
import os
from typing import Optional


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def get_mem() -> list[Optional[int]]:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        line: list[int] = [int(c) for c in f.read().strip()]

    mem: list[Optional[int]] = list()
    for i, file_size in enumerate(line):
        for _ in range(file_size):
            mem.append(i//2 if i % 2 == 0 else None)
    return mem


def main() -> None:
    mem = get_mem()
    # print(mem)
    # lo = mem.index(None)
    lo = 0
    hi = len(mem)-1
    while lo < hi:
        print(lo, hi)
        # assert lo < 30

        # print(lo, hi, mem[:20])
        # print(''.join(str(c) if c is not None else '.' for c in mem))
        # print(mem)
        while mem[lo] is not None:
            assert 0 <= lo < len(mem)
            lo += 1
        while mem[hi] is None:
            assert 0 <= hi < len(mem)
            hi -= 1
        assert mem[lo] is None
        assert mem[hi] is not None
        assert lo == mem.index(None)
        assert all([c is not None for c in mem[:lo]])
        # print(mem[hi-10:hi+10])
        # print(mem[hi:])
        assert all([c is None for c in mem[hi+1:]])
        if lo >= hi:
            break
        mem[lo], mem[hi] = mem[hi], mem[lo]
        # lo += 1
        # hi -= 1
    # print(list(filter(lambda c: c is not None, mem)))
    print(mem[mem.index(None)-10:mem.index(None)+10])
    assert all([c is None for c in mem[mem.index(None):]])
    assert all([c is not None for c in mem[:mem.index(None)]])
    print(''.join(str(c) if c is not None else '.' for c in mem))
    print(mem)

    print(sum(i*c for i, c in enumerate(mem) if c is not None))


if __name__ == '__main__':
    main()
