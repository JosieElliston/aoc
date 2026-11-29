from collections import deque
import functools
import os
from queue import PriorityQueue
import sys
sys.setrecursionlimit(10000)

# 1140 high

def print_blocks(blocks: list[list[int]]):
    print('\n'.join(''.join(str(c) for c in line) for line in blocks))


# def slice_row(blocks: list[list[int]], row: int, col0: int, col1: int) -> list[int]:
#     # inclusive
#     if col1 < col0:
#         col0, col1 = col1, col0
#     return blocks[row][col0:col1+1]


# def slice_col(blocks: list[list[int]], col: int, row0: int, row1: int) -> list[int]:
#     raise NotImplemented


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        blocks = [[int(c) for c in line] for line in f.read().splitlines()]

    print_blocks(blocks)
    # infinity = 10000000000
    # loss: list[list[int]] = [[infinity for _ in line] for line in lines]
    # def compute(row: int, col: int, from_dir: str):

    # def valid_next_dir(from_dir: str, next_dir: str) -> bool:
    #     # if from_dir in ['up', 'down']:
    #     #     return next_dir in ['right', 'left']
    #     # else:
    #     #     return next_dir in ['up', 'down']
    #     if from_dir == 'vertical':
    #         return next_dir == 'horizontal'
    #     else:
    #         return next_dir in ['up', 'down']

    # visited: set[tuple[int, int, str]] = set()

    # @functools.cache

    def loss() -> int:
        # assert from_dir in ['vertical', 'horizontal']
        # print(f'row0: {row0}, col0: {col0}')
        # if (row0, col0, from_dir) in visited:
        #     return infinity
        # visited.add((row0, col0, from_dir))
        # queue: PriorityQueue[tuple[int, tuple[int, int, str]]] = PriorityQueue()
        # queue.put_nowait((0, (0, 0, 'vertical')))
        # queue.put_nowait((0, (0, 0, 'horizontal')))
        # queue: deque[tuple[int, int, str]] = deque()
        queue: list[tuple[int, int, str]] = list()
        queue.append((0, 0, 'vertical'))
        queue.append((0, 0, 'horizontal'))
        distances: dict[tuple[int, int, str], int] = dict()
        distances[(0, 0, 'vertical')] = 0
        distances[(0, 0, 'horizontal')] = 0
        visited: set[tuple[int, int, str]] = set()  # or a dict: tup -> bool
        # while queue.not_empty:
        while len(queue) > 0:
            # distance, (row0, col0, from_dir) = queue.get_nowait()
            # if distance != distances[(row0, col0, from_dir)]:
            #     continue
            if len(visited) == 2*len(blocks)*len(blocks[0]):
                break
            (row0, col0, from_dir) = queue.pop(
                min(
                    filter(
                        lambda i: queue[i] not in visited,
                        range(len(queue))
                    ),
                    key=lambda i: queue[i]))
            assert (row0, col0, from_dir) in distances
            assert (row0, col0, from_dir) not in visited
            visited.add((row0, col0, from_dir))
            distance0 = distances[(row0, col0, from_dir)]
            print(row0, col0, from_dir)
            # if row0 == len(blocks)-1 and col0 == len(blocks[0])-1:
            #     return distance0
            if from_dir == 'vertical':
                next_dir = 'horizontal'
                for delta in range(-3, 4):
                    if delta == 0:
                        continue
                    col1 = col0+delta
                    if not (0 <= col1 < len(blocks[0])):
                        continue
                    if col0 < col1:
                        distance = distance0 + sum(blocks[row0][col0+1:col1+1])
                    else:
                        distance = distance0 + sum(blocks[row0][col1:col0])
                    if ((row0, col1, next_dir) not in distances
                            or distance < distances[(row0, col1, next_dir)]):
                        distances[(row0, col1, next_dir)] = distance
                        queue.append((row0, col1, next_dir))
            elif from_dir == 'horizontal':
                next_dir = 'vertical'
                for delta in range(-3, 4):
                    if delta == 0:
                        continue
                    row1 = row0+delta
                    if not (0 <= row1 < len(blocks)):
                        continue
                    if row0 < row1:
                        distance = distance0 + sum(blocks[row][col0] for row in range(row0+1, row1+1))
                    else:
                        distance = distance0 + sum(blocks[row][col0] for row in range(row1, row0))
                    if ((row1, col0, next_dir) not in distances
                            or distance < distances[(row1, col0, next_dir)]):
                        distances[(row1, col0, next_dir)] = distance
                        queue.append((row1, col0, next_dir))
            else:
                assert False

        return min(distances[(len(blocks)-1, len(blocks[0])-1, 'horizontal')], distances[(len(blocks)-1, len(blocks[0])-1, 'vertical')]) - blocks[0][0]

    # print(loss(0, 0, 'vertical'))
    # print(loss(0, 0, 'horizontal'))
    print(loss())


if __name__ == '__main__':
    main()
