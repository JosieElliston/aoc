from __future__ import annotations
from ast import mod
import dataclasses
import itertools
import os
from typing import Iterable
from collections import deque
from scoping import scoping
import timeit

from module_classes import *

# TODO: im doing sectors pulsing rx low some time inside a button push
# but this is wrong because they could fail to pulse at the same time
# i should instead look at either 'mf' or 'jf', 'mz', __, __

# test if 'mz' pulses low/high more than once per button push

# maybe if i detect that all sectors pulse during the push
# i need to go and step through that push slower to see if it's really and all the pulses line up


# @dataclasses.dataclass
# class Box:
#     val: str


def push_button(modules: dict[str, Module]) -> bool:
    pulses: deque[Pulse] = deque()
    pulses.append(Pulse('button', 'broadcaster', False))
    ret = False
    while len(pulses) != 0:
        pulse = pulses.popleft()
        if isinstance(modules[pulse.destination_name], Untyped) and not pulse.high:
            ret = True
            # return True
        pulses.extend(modules[pulse.destination_name].tick(pulse))
    return ret


def _count_until_rx_low(modules: dict[str, Module]) -> int:
    start = timeit.default_timer()
    prev_button_count = 1
    for button_count in itertools.count(1):
        end = timeit.default_timer()
        if end-start > 1.0:
            print('progress:', button_count/100000000000000)
            print('buttons per sec:', (button_count-prev_button_count)/(end-start))
            start = timeit.default_timer()
            prev_button_count = button_count
        # print(button_count)
        if push_button(modules):
            # print('button_count', button_count)
            return button_count
    assert False


# count_until_rx_low_hash: dict[str, tuple[dict[str, Module], int]] = dict()
count_until_rx_low_cache: dict[str, tuple[str, int]] = dict()


# def count_until_rx_low(modules_box: Box) -> int:
#     # modules_str = str(modules)
#     if modules_box.val not in count_until_rx_low_hash:
#         modules: dict[str, Module] = eval(modules_box.val)
#         count = _count_until_rx_low(modules)
#         count_until_rx_low_hash[modules_box.val] = str(modules), count
#         return count
#     else:
#         count = count_until_rx_low_hash[modules_box.val][1]
#         modules_box.val = count_until_rx_low_hash[modules_box.val][0]
#         return count


def count_until_rx_low(modules_str: str) -> tuple[str, int]:
    # modules_str = str(modules)
    if modules_str not in count_until_rx_low_cache:
        modules: dict[str, Module] = eval(modules_str)
        count = _count_until_rx_low(modules)
        count_until_rx_low_cache[modules_str] = str(modules), count
    return count_until_rx_low_cache[modules_str]


def sector(modules: dict[str, Module], center: str) -> dict[str, Module]:
    entrance = (set(modules['broadcaster'].destination_names)
                & set(modules[center].destination_names)).pop()
    assert entrance == 'rh' or center != 'hz'
    exit = next(filter(
        lambda module_name: ('mf' in modules[module_name].destination_names
                             and module_name in modules[center].destination_names),
        modules))
    assert exit == 'mz' or center != 'hz'
    sector_modules: dict[str, Module] = {
        'broadcaster': Broadcast('broadcaster', [entrance]),
        'mf': Conjunction('mf', ['rx'], {exit: False}),
        'rx': Untyped('rx', []),
    }
    for name, module in modules.items():
        if (
            name == center
            or name in modules[center].destination_names
            or center in module.destination_names
        ):
            sector_modules[name] = module
    return sector_modules


def main():
    # around 100000000000000 button pushes
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test1.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test2.txt', 'r') as f:

        modules: dict[str, Module] = dict()
        with scoping():
            for line in f.read().splitlines():
                type_name, destinations_str = line.split(' -> ')
                destinations = destinations_str.split(', ')
                if type_name == 'broadcaster':
                    modules[type_name] = Broadcast(type_name, destinations)
                elif type_name[0] == '%':
                    modules[type_name[1:]] = FlipFlop(
                        type_name[1:], destinations, False)
                elif type_name[0] == '&':
                    modules[type_name[1:]] = Conjunction(
                        type_name[1:], destinations, dict())
                else:
                    assert False

        with scoping():
            # create untyped modules
            untyped_names: set[str] = set()
            for source in modules.values():
                for destination_name in source.destination_names:
                    if destination_name not in modules:
                        assert destination_name == 'output' or destination_name == 'rx'
                        untyped_names.add(destination_name)
            for untyped_name in untyped_names:
                modules[untyped_name] = Untyped(untyped_name, [])

        with scoping():
            # initialize Conjunction dicts to have the elements and to low
            for source_name, source in modules.items():
                for destination_name in source.destination_names:
                    destination = modules[destination_name]
                    if isinstance(destination, Conjunction):
                        destination.inputs[source_name] = False

    # top right sector thing
    # top_right_modules_box = Box(str(sector(modules, 'hz')))
    top_left_modules_str = str(sector(modules, 'xc'))
    top_right_modules_str = str(sector(modules, 'hz'))
    bot_left_modules_str = str(sector(modules, 'cn'))
    bot_right_modules_str = str(sector(modules, 'gh'))

    # import visualization
    # visualization.pyvis_render(modules)

    # for _ in range(20):
    #     # print('count_until_rx_low:', count_until_rx_low(top_right_modules_box))
    #     top_left_modules_str, count = count_until_rx_low(
    #         top_left_modules_str)
    #     print('count_until_rx_low:', count)

    next_lows: dict[str, tuple[str, int]] = {
        'top_left': (top_left_modules_str, 0),
        'top_right': (top_right_modules_str, 0),
    }

    # next_lows_cache: dict[str, tuple[str, int]] = dict()
    next_lows_cache: set[str] = set()

    button_count = 0
    start = timeit.default_timer()
    prev_button_count = button_count
    while True:
        # for sector_name, (modules_str, count_until) in next_lows.items():
        #     print(sector_name, count_until)
        # print()
        end = timeit.default_timer()
        if end-start > 1.0:
            print('progress:', button_count/100000000000000)
            print('buttons per sec:', (button_count-prev_button_count)/(end-start))
            start = timeit.default_timer()
            prev_button_count = button_count
        assert all(count_until >= 0 for sector_name,
                   (modules_str, count_until) in next_lows.items())
        if str(next_lows) in next_lows_cache:
            # print('str(next_lows) in next_lows_hash')
            pass
        else:
            print('str(next_lows) not in next_lows_hash')
            for sector_name, (modules_str, count_until) in next_lows.items():
                print(sector_name, count_until)
            print()
        next_lows_cache.add(str(next_lows))
        next_sector_name = min(
            next_lows,
            key=lambda sector_name: next_lows[sector_name][1])
        count_until_next = next_lows[next_sector_name][1]
        button_count += count_until_next
        for sector_name in next_lows:
            next_lows[sector_name] = (next_lows[sector_name][0],
                                      next_lows[sector_name][1]-count_until_next)
        for sector_name, (modules_str, count_until) in next_lows.items():
            if count_until == 0:
                next_lows[sector_name] = count_until_rx_low(modules_str)

        if len(set(next_lows.values())) == 1:
            print('len(set(next_lows.values())) == 1')
            break
        if all(count_until == 0 for (modules_str, count_until) in next_lows.values()):
            print('all(count_until == 0)')
            break

    print(next_lows['top_left'])
    print('count:', button_count)


if __name__ == '__main__':
    main()
