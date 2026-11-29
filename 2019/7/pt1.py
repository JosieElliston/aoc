from __future__ import annotations
from collections import defaultdict
from copy import deepcopy
import itertools
import os
import timeit
start = timeit.default_timer()


class color:
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    DARKCYAN = '\033[36m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


def arr_to_str(arr: list[int], ptr: int) -> str:
    ret = list()
    # for i in range(len(arr)):
    for i in range(max(ptr-4, 0), min(ptr+8, len(arr))):
        if i == ptr:
            ret.append(color.BOLD + str(arr[i]) + color.RESET)
        else:
            ret.append(str(arr[i]))
    return ','.join(ret)


def run(arr: list[int], args: list[int]) -> list[int]:
    args_i = 0
    ret = list()
    ptr = 0
    while True:
        # print()
        # print(f'ptr: {ptr}, arr[ptr]: {arr[ptr]}')
        # print(arr_to_str(arr, ptr))
        s = str(arr[ptr])
        opcode = int(s[-2:])
        modes = defaultdict(int)
        for i, mode in enumerate(reversed(s[:-2])):
            modes[i] = int(mode)

        def get_load(i: int) -> int:
            # returns the value
            match modes[i]:
                case 0:
                    return arr[arr[ptr+1+i]]
                case 1:
                    return arr[ptr+1+i]
                case _:
                    raise ValueError

        def get_store(i: int) -> int:
            # returns the index into which it should be stored
            match modes[i]:
                case 0:
                    return arr[ptr+1+i]
                case 1:
                    raise ValueError
                case _:
                    raise ValueError

        match opcode:
            case 1:
                # Opcode 1 adds together numbers read from two positions and stores the result in a third position. The three integers immediately after the opcode tell you these three positions - the first two indicate the positions from which you should read the input values, and the third indicates the position at which the output should be stored.
                arr[get_store(2)] = get_load(0) + get_load(1)
                ptr += 4
            case 2:
                # Opcode 2 works exactly like opcode 1, except it multiplies the two inputs instead of adding them. Again, the three integers after the opcode indicate where the inputs and outputs are, not their values.
                arr[get_store(2)] = get_load(0) * get_load(1)
                ptr += 4
            case 3:
                # Opcode 3 takes a single integer as input and saves it to the position given by its only parameter. For example, the instruction 3,50 would take an input value and store it at address 50.
                # arr[get_store(0)] = int(input("input: "))
                arr[get_store(0)] = args[args_i]
                args_i += 1
                ptr += 2
            case 4:
                # Opcode 4 outputs the value of its only parameter. For example, the instruction 4,50 would output the value at address 50.
                # print(get_load(0))
                ret.append(get_load(0))
                ptr += 2
            case 5:
                # Opcode 5 is jump-if-true: if the first parameter is non-zero, it sets the instruction pointer to the value from the second parameter. Otherwise, it does nothing.
                if get_load(0) != 0:
                    ptr = get_load(1)
                else:
                    ptr += 3
            case 6:
                # Opcode 6 is jump-if-false: if the first parameter is zero, it sets the instruction pointer to the value from the second parameter. Otherwise, it does nothing.
                if get_load(0) == 0:
                    ptr = get_load(1)
                else:
                    ptr += 3
            case 7:
                # Opcode 7 is less than: if the first parameter is less than the second parameter, it stores 1 in the position given by the third parameter. Otherwise, it stores 0.
                arr[get_store(2)] = int(get_load(0) < get_load(1))
                ptr += 4
            case 8:
                # Opcode 8 is equals: if the first parameter is equal to the second parameter, it stores 1 in the position given by the third parameter. Otherwise, it stores 0.
                arr[get_store(2)] = int(get_load(0) == get_load(1))
                ptr += 4
            case 99:
                break
            case _:
                raise ValueError
    return ret


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        init_arr: list[int] = list(map(int, f.read().split(',')))
    m = None
    for phases in itertools.permutations(range(5)):
        input_signal = 0
        for phase in phases:
            out = run(deepcopy(init_arr), [phase, input_signal])
            assert len(out) == 1
            input_signal = out[0]
        if m is None or m < input_signal:
            m = input_signal
    print(m)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
