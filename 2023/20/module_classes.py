import dataclasses
from typing import Iterable


@dataclasses.dataclass(frozen=True)
class Pulse:
    source_name: str
    destination_name: str
    high: bool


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
        for destination_name in self.destination_names:
            yield Pulse(self.name, destination_name, self.on)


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
