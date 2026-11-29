from __future__ import annotations
from math import prod
import os
from re import X
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def str_robots(x_max: int, y_max: int, robots) -> str:
    counts = [[0 for _ in range(x_max)] for _ in range(y_max)]
    for robot in robots:
        counts[robot[0][1]][robot[0][0]] += 1
    return '\n'.join(
        ''.join('.' if c == 0 else str(c) for c in line)
        for line in counts
    )


def should_print(x_max: int, y_max: int, robots) -> bool:
    x_average = 0
    y_average = 0
    for robot in robots:
        x_average += robot[0][0]
        y_average += robot[0][1]
    x_average /= len(robots)
    y_average /= len(robots)
    if abs(x_average - x_max//2) > 5:
        return True
    if abs(y_average - y_max//2) > 5:
        return True
    return False
# def stepped(p_x: int, p_y: int, v_x: int, v_y: int) -> tuple[int, int]:


def stepped(x_max: int, y_max: int, pos: tuple[int, int], vel: tuple[int, int]) -> tuple[int, int]:
    return (
        (pos[0]+vel[0]) % x_max,
        (pos[1]+vel[1]) % y_max,
    )


def main() -> None:
    x_max, y_max = 101, 103
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # x_max, y_max = 11, 7
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        lines = f.read().splitlines()
    robots: list[tuple[tuple[int, int], tuple[int, int]]] = list()
    for line in lines:
        pos_str, vel_str = line.split(' ')
        robots.append((
            tuple(map(int, pos_str[2:].split(','))),
            tuple(map(int, vel_str[2:].split(',')))))  # type: ignore
    print(robots)
    with open(os.path.dirname(__file__) + '/out.txt', 'w') as f:
        f.write('clear')
    for step in range(1, 10000):
        for i in range(len(robots)):
            robots[i] = (stepped(x_max, y_max, *robots[i]), robots[i][1])
        if should_print(x_max, y_max, robots):
            with open(os.path.dirname(__file__) + '/out.txt', 'a') as f:
                f.write(f'\n\nstep: {step}\n')
                f.write(str_robots(x_max, y_max, robots))
    # quads = [0, 0, 0, 0]
    # for robot in robots:
    #     pos = robot[0]

    #     if pos[0] == x_max//2:
    #         continue
    #     left = pos[0] < x_max//2

    #     if pos[1] == y_max//2:
    #         continue
    #     up = pos[1] < y_max//2

    #     quads[left + up*2] += 1
    # print(prod(quads))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
