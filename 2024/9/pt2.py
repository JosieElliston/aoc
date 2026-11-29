from __future__ import annotations
import os
import timeit
from typing import Optional
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def index_of_size(mem, size: int) -> Optional[int]:
    for i in range(len(mem)-size):
        if all([c is None for c in mem[i:i+size]]):
            return i
    return None


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        line: list[int] = [int(c) for c in f.read().strip()]

    mem: list[Optional[int]] = list()
    for i, file_size in enumerate(line):
        for _ in range(file_size):
            mem.append(i//2 if i % 2 == 0 else None)

    print(''.join(str(c) if c is not None else '.' for c in mem))

    assert mem[-1] is not None
    for file_id in range(mem[-1], 0, -1):
        # print()
        # print(file_id)
        # print(''.join(str(c) if c is not None else '.' for c in mem))
        file_lo = mem.index(file_id)
        file_hi = file_lo
        while file_hi < len(mem) and mem[file_hi] == file_id:
            file_hi += 1
        file_size = file_hi - file_lo
        lo = index_of_size(mem, file_size)
        if lo is None:
            continue
        if lo >= file_lo:
            continue
        for i in range(file_size):
            assert mem[lo+i] is None
            assert mem[file_lo+i] is not None
            mem[lo+i], mem[file_lo+i] = mem[file_lo+i], mem[lo+i]
    print(sum(i*c for i, c in enumerate(mem) if c is not None))
    # index_of_first_gap_of_size_geq_i

if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
