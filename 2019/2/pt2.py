from __future__ import annotations
from copy import deepcopy
import os
import timeit
start = timeit.default_timer()


def run(arr: list[int]) -> int:
    ptr = 0
    while True:
        # print(f'ptr: {ptr}, arr[ptr]: {arr[ptr]}')
        match arr[ptr]:
            case 1:
                arr[arr[ptr+3]] = arr[arr[ptr+1]] + arr[arr[ptr+2]]
                ptr += 4
            case 2:
                arr[arr[ptr+3]] = arr[arr[ptr+1]] * arr[arr[ptr+2]]
                ptr += 4
            case 99:
                break
            case _:
                raise ValueError
    return arr[0]


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        innit_arr: list[int] = list(map(int, f.read().split(',')))

    target = 19690720
    for noun in range(100):
        for verb in range(100):
            arr = deepcopy(innit_arr)
            arr[1] = noun
            arr[2] = verb
            if run(arr) == target:
                print(100*noun+verb)
                break


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
