from __future__ import annotations
import os
import timeit
# from utils import *
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        g: dict[str, list[str]] = {}
        for line in f.read().splitlines():
            u, vs = line.split(': ')
            g[u] = vs.split(' ')
    
    def dfs(node: str) -> int:
        if node == 'out':
            return 1
        return sum(dfs(v) for v in g[node])
    
    print(dfs('you'))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
