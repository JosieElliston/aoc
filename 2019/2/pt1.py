from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        arr: list[int] = list(map(int, f.read().split(',')))

    arr[1] = 12
    arr[2] = 2

    ptr = 0
    while True:
        # print(f'ptr: {ptr}, arr[ptr]: {arr[ptr]}')
        match arr[ptr]:
            case 1:
                arr[arr[ptr+3]] = arr[arr[ptr+1]] + arr[arr[ptr+2]]
            case 2:
                arr[arr[ptr+3]] = arr[arr[ptr+1]] * arr[arr[ptr+2]]
            case 99:
                break
            case _:
                raise ValueError
        ptr += 4
    # print(','.join(map(str, arr)))
    print(arr[0])


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
