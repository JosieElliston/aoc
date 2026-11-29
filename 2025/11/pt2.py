from __future__ import annotations
import functools
import os
import timeit
start = timeit.default_timer()


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        g: dict[str, list[str]] = {}
        for line in f.read().splitlines():
            u, vs = line.split(': ')
            g[u] = vs.split(' ')

    @functools.cache
    def dfs(node: str, dac: bool, fft: bool) -> int:
        if node == 'out':
            return dac and fft
        return sum(
            dfs(v, dac or node == 'dac', fft or node == 'fft')
            for v in g[node])

    print(dfs('svr', False, False))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
