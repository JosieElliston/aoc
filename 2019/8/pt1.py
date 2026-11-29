from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    width, height = 25, 6
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # width, height = 3, 2
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = [int(c) for c in f.read().strip()]
    layers: list[list[list[int]]] = list()
    assert len(lines) % (width*height) == 0
    i = 0
    for _ in range(len(lines)//(width*height)):
        layer = list()
        for _ in range(height):
            line = list()
            for _ in range(width):
                line.append(lines[i])
                i += 1
            layer.append(line)
        layers.append(layer)
    # print(layers)
    layer = min(
        layers,
        key=lambda layer: sum(
            line.count(0)
            for line in layer))
    print(
        sum(line.count(1) for line in layer) *
        sum(line.count(2) for line in layer))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
