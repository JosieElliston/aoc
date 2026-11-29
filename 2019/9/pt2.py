from __future__ import annotations
from collections import defaultdict
from copy import deepcopy
from dataclasses import dataclass
import itertools
import os
import timeit
from typing import Optional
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


@dataclass
class IntCode:
    arr: list[int]
    # arr: defaultdict[int, int]
    ptr: int
    input_queue: list[int]
    relative_base: int

    def __init__(self, arr: list[int]) -> None:
        # self.arr = defaultdict(int)
        # self.arr.update(dict(enumerate(arr)))
        self.arr = arr
        self.ptr = 0
        self.input_queue = list()
        self.relative_base = 0

    def __str__(self) -> str:
        ret = list()
        # for i in range(len(arr)):
        for i in range(max(self.ptr-4, 0), min(self.ptr+8, len(self.arr))):
            if i == self.ptr:
                ret.append(color.BOLD + str(self.arr[i]) + color.RESET)
            else:
                ret.append(str(self.arr[i]))
        return ','.join(ret)

    def push_input(self, input: int) -> None:
        self.input_queue.append(input)

    def arr_get(self, index: int) -> int:
        if index >= len(self.arr):
            return 0
        return self.arr[index]

    def arr_set(self, index: int, val: int) -> None:
        # reallocs the list if index is off the end
        while index >= len(self.arr):
            self.arr.append(0)
        # if index >= len(self.arr):
        #     self.arr.extend(0 for _ in range(len(self.arr)-index+1))
        #     assert len(self.arr) == index+1
        self.arr[index] = val

    def step(self) -> tuple[bool, Optional[int]]:
        # returns (halted, output)
        s = str(self.arr_get(self.ptr))
        opcode = int(s[-2:])
        modes = defaultdict(int)
        for i, mode in enumerate(reversed(s[:-2])):
            modes[i] = int(mode)

        def get_load(i: int) -> int:
            # returns the value
            match modes[i]:
                case 0:
                    return self.arr_get(self.arr_get(self.ptr+1+i))
                case 1:
                    return self.arr_get(self.ptr+1+i)
                case 2:
                    return self.arr_get(self.relative_base+self.arr_get(self.ptr+1+i))
                case _:
                    raise ValueError

        def get_store(i: int) -> int:
            # returns the index into which it should be stored
            match modes[i]:
                case 0:
                    return self.arr_get(self.ptr+1+i)
                case 1:
                    raise ValueError
                case 2:
                    return self.relative_base+self.arr_get(self.ptr+1+i)
                case _:
                    raise ValueError

        match opcode:
            case 1:
                # Opcode 1 adds together numbers read from two positions and stores the result in a third position. The three integers immediately after the opcode tell you these three positions - the first two indicate the positions from which you should read the input values, and the third indicates the position at which the output should be stored.
                self.arr_set(
                    get_store(2),
                    get_load(0) + get_load(1))
                self.ptr += 4
            case 2:
                # Opcode 2 works exactly like opcode 1, except it multiplies the two inputs instead of adding them. Again, the three integers after the opcode indicate where the inputs and outputs are, not their values.
                self.arr_set(
                    get_store(2),
                    get_load(0) * get_load(1))
                self.ptr += 4
            case 3:
                # Opcode 3 takes a single integer as input and saves it to the position given by its only parameter. For example, the instruction 3,50 would take an input value and store it at address 50.
                # self.arr[get_store(0)] = int(input("input: "))
                # self.arr[get_store(0)] = args[args_i]
                self.arr_set(
                    get_store(0),
                    self.input_queue.pop(0))
                self.ptr += 2
            case 4:
                # Opcode 4 outputs the value of its only parameter. For example, the instruction 4,50 would output the value at address 50.
                # print(get_load(0))
                # ret.append(get_load(0))
                ret = (False, get_load(0))
                self.ptr += 2
                return ret
            case 5:
                # Opcode 5 is jump-if-true: if the first parameter is non-zero, it sets the instruction pointer to the value from the second parameter. Otherwise, it does nothing.
                if get_load(0) != 0:
                    self.ptr = get_load(1)
                else:
                    self.ptr += 3
            case 6:
                # Opcode 6 is jump-if-false: if the first parameter is zero, it sets the instruction pointer to the value from the second parameter. Otherwise, it does nothing.
                if get_load(0) == 0:
                    self.ptr = get_load(1)
                else:
                    self.ptr += 3
            case 7:
                # Opcode 7 is less than: if the first parameter is less than the second parameter, it stores 1 in the position given by the third parameter. Otherwise, it stores 0.
                self.arr_set(
                    get_store(2),
                    int(get_load(0) < get_load(1)))
                self.ptr += 4
            case 8:
                # Opcode 8 is equals: if the first parameter is equal to the second parameter, it stores 1 in the position given by the third parameter. Otherwise, it stores 0.
                self.arr_set(
                    get_store(2),
                    int(get_load(0) == get_load(1)))
                self.ptr += 4
            case 9:
                self.relative_base += get_load(0)
                self.ptr += 2
            case 99:
                return (True, None)
            case _:
                raise ValueError
        return (False, None)

    def run_to_halt(self) -> list[int]:
        ret = list()
        while True:
            halted, out = self.step()
            if out is not None:
                ret.append(out)
            if halted:
                return ret

    def run_to_output(self) -> Optional[int]:
        # is None if it halted before giving an output
        while True:
            halted, out = self.step()
            if out is not None:
                return out
            if halted:
                return None


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        init_arr: list[int] = list(map(int, f.read().split(',')))
    intcode = IntCode(init_arr)
    intcode.push_input(2)
    print(intcode.run_to_halt())


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
