from __future__ import annotations
from copy import deepcopy
import dataclasses
import os
from typing import Iterable
from collections import deque


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


pulse_low: int = 0
pulse_high: int = 0


@dataclasses.dataclass(frozen=True)
class Pulse:
    source_name: str
    destination_name: str
    high: bool

    def __post_init__(self):
        global pulse_low
        global pulse_high
        if self.high:
            pulse_high += 1
        else:
            pulse_low += 1


@dataclasses.dataclass
class Module:
    name: str
    destination_names: list[str]

    def tick(self, pulse: Pulse) -> Iterable[Pulse]:
        raise NotImplemented


@dataclasses.dataclass
class FlipFlop(Module):
    on: bool

    def tick(self, pulse: Pulse) -> Iterable[Pulse]:
        assert pulse.destination_name == self.name
        if pulse.high:
            return
        self.on = not self.on
        for destination in self.destination_names:
            yield Pulse(self.name, destination, self.on)


@dataclasses.dataclass
class Conjunction(Module):
    inputs: dict[str, bool]

    def tick(self, pulse: Pulse) -> Iterable[Pulse]:
        assert pulse.destination_name == self.name
        assert len(self.inputs) != 0
        assert pulse.source_name in self.inputs
        self.inputs[pulse.source_name] = pulse.high
        all_high = all(self.inputs.values())
        return (Pulse(self.name, destination, not all_high)
                for destination in self.destination_names)


@dataclasses.dataclass
class Broadcast(Module):
    def tick(self, pulse: Pulse) -> Iterable[Pulse]:
        assert pulse.destination_name == self.name
        return (Pulse(self.name, destination, pulse.high)
                for destination in self.destination_names)

    # def push_button(self) -> Iterable[Pulse]:
    #     return (Pulse(self.name, destination, False)
    #             for destination in self.destinations)


@dataclasses.dataclass
class Untyped(Module):
    def tick(self, pulse: Pulse) -> Iterable[Pulse]:
        assert pulse.destination_name == self.name
        return ()


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test1.txt', 'r') as f:  # 32000000
        # with open(os.path.dirname(__file__) + '/test2.txt', 'r') as f: # 11687500
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]

        modules: dict[str, Module] = dict()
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
            # else:
                # assert type_name == 'output'
                # modules[type_name] = Untyped(type_name, [])

        # create untyped modules
        untyped_names: set[str] = set()
        for source in modules.values():
            for destination_name in source.destination_names:
                if destination_name not in modules:
                    untyped_names.add(destination_name)
        for untyped_name in untyped_names:
            modules[untyped_name] = Untyped(untyped_name, [])

        # initialize Conjunction dicts to have the elements and to low
        for source in modules.values():
            for destination in (modules[destination_name] for destination_name in source.destination_names):

                if not isinstance(destination, Conjunction):
                    continue
                destination.inputs[source.name] = False

    # modules_initial = deepcopy(modules)

    def push_button():
        pulses: deque[Pulse] = deque()
        pulses.append(Pulse('button', 'broadcaster', False))
        while len(pulses) != 0:
            pulse = pulses.popleft()
            pulses.extend(modules[pulse.destination_name].tick(pulse))

    for _ in range(1000):
        push_button()

    # test 1
    # 1 push: 8 low, 4 high pulses are sent
    # 1000 push: 8000 low, 4000 high
    # mul: 32000000

    # test 2
    # 4 push: restored to initial
    # 1000 push: 4250 low, 2750 high
    # mul: 11687500

    print('pulse_low:', pulse_low)
    print('pulse_high:', pulse_high)
    print(pulse_low*pulse_high)


if __name__ == '__main__':
    main()
