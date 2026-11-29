from collections import deque
import functools
import os
from queue import PriorityQueue
import sys
sys.setrecursionlimit(10000)


def print_blocks(blocks: list[list[int]]):
    print('\n'.join(''.join(str(c) for c in line) for line in blocks))


def main():
    # with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        blocks = [[int(c) for c in line] for line in f.read().splitlines()]

    print_blocks(blocks)

    distances: dict[tuple[int, int, str], int] = dict()
    distances[(0, 0, 'vertical')] = 0
    distances[(0, 0, 'horizontal')] = 0

    def loss(row0: int, col0: int, from_dir: str, max_depth: int):
        # print(max_depth)
        if max_depth <= 0:
            return
        distance0 = distances[(row0, col0, from_dir)]
        if from_dir == 'vertical':
            next_dir = 'horizontal'
            for col1 in range(col0+1, col0+4):
                if (0 <= col1 < len(blocks[0])):
                    distance = distance0 + sum((blocks[row0][col]
                                               for col in range(col0+1, col1+1)))
                    if ((row0, col1, next_dir) not in distances
                            or distance < distances[(row0, col1, next_dir)]):
                        distances[(row0, col1, next_dir)] = distance
                        loss(row0, col1, next_dir, max_depth-1)
            for col1 in range(col0-3, col0):
                if (0 <= col1 < len(blocks[0])):
                    distance = distance0 + sum((blocks[row0][col]
                                               for col in range(col1, col0)))
                    if ((row0, col1, next_dir) not in distances
                            or distance < distances[(row0, col1, next_dir)]):
                        distances[(row0, col1, next_dir)] = distance
                        loss(row0, col1, next_dir, max_depth-1)
        elif from_dir == 'horizontal':
            next_dir = 'vertical'
            for row1 in range(row0+1, row0+4):
                if (0 <= row1 < len(blocks)):
                    distance = distance0 + sum((blocks[row][col0]
                                                for row in range(row0+1, row1+1)))
                    if ((row1, col0, next_dir) not in distances
                            or distance < distances[(row1, col0, next_dir)]):
                        distances[(row1, col0, next_dir)] = distance
                        loss(row1, col0, next_dir, max_depth-1)
            for row1 in range(row0-3, row0):
                if (0 <= row1 < len(blocks)):
                    distance = distance0 + sum((blocks[row][col0]
                                                for row in range(row1, row0)))
                    if ((row1, col0, next_dir) not in distances
                            or distance < distances[(row1, col0, next_dir)]):
                        distances[(row1, col0, next_dir)] = distance
                        loss(row1, col0, next_dir, max_depth-1)
        else:
            assert False

    max_depth_global = 2
    while not (((len(blocks)-1, len(blocks[0])-1, 'horizontal') in distances) and ((len(blocks)-1, len(blocks[0])-1, 'vertical') in distances)):
        loss(0, 0, 'vertical', max_depth_global)
        loss(0, 0, 'horizontal', max_depth_global)
        max_depth_global += 1
        print(len(distances))
    # loss(0, 0, 'vertical', 1000)
    # loss(0, 0, 'horizontal', 1000)
    # print(loss(0, 0, 'vertical'))
    # print(loss(0, 0, 'horizontal'))
    print(min(distances[(len(blocks)-1, len(blocks[0])-1, 'horizontal')],
          distances[(len(blocks)-1, len(blocks[0])-1, 'vertical')]))


if __name__ == '__main__':
    main()
