from __future__ import annotations
import dataclasses
import os
from typing import Iterable, Optional


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@dataclasses.dataclass(frozen=True)
class Part:
    x: int
    m: int
    a: int
    s: int


# inclusive hi (and lo)
@dataclasses.dataclass(frozen=True)
class PartRange:
    x_lo: int
    x_hi: int
    m_lo: int
    m_hi: int
    a_lo: int
    a_hi: int
    s_lo: int
    s_hi: int

    def __post_init__(self):
        assert self.x_lo <= self.x_hi
        assert self.m_lo <= self.m_hi
        assert self.a_lo <= self.a_hi
        assert self.s_lo <= self.s_hi

    def count_combinations(self) -> int:
        return (
            (self.x_hi - self.x_lo + 1) *
            (self.m_hi - self.m_lo + 1) *
            (self.a_hi - self.a_lo + 1) *
            (self.s_hi - self.s_lo + 1))


@dataclasses.dataclass(frozen=True)
class Rule:
    category: str
    greater_than: bool
    threshold: int
    destination: str

    # returns (rejected, accepted)
    def accepts(self, part: PartRange) -> tuple[Optional[PartRange], Optional[PartRange]]:
        part_dict: dict[str, int] = dataclasses.asdict(part)
        name_lo = self.category + '_lo'
        name_hi = self.category + '_hi'
        value_lo = part_dict[name_lo]
        value_hi = part_dict[name_hi]
        # TODO: reorder for speed
        if value_lo == self.threshold:
            if self.greater_than:
                left = part_dict.copy()
                right = part_dict.copy()
                left[name_hi] = self.threshold
                right[name_lo] = self.threshold+1
                return PartRange(**left), PartRange(**right)
            else:
                return part, None
        elif value_hi == self.threshold:
            if self.greater_than:
                return part, None
            else:
                left = part_dict.copy()
                right = part_dict.copy()
                left[name_hi] = self.threshold-1
                right[name_lo] = self.threshold
                return PartRange(**right), PartRange(**left)
        elif value_lo > self.threshold:
            if self.greater_than:
                return None, part
            else:
                return part, None
        elif value_hi < self.threshold:
            if self.greater_than:
                return part, None
            else:
                return None, part
        elif value_lo < self.threshold < value_hi:
            left = part_dict.copy()
            right = part_dict.copy()
            if self.greater_than:
                left[name_hi] = self.threshold
                right[name_lo] = self.threshold+1
                return PartRange(**left), PartRange(**right)
            else:
                left[name_hi] = self.threshold-1
                right[name_lo] = self.threshold
                return PartRange(**right), PartRange(**left)
        else:
            assert False


@dataclasses.dataclass(frozen=True)
class Workflow:
    rules: list[Rule]
    otherwise: str

    def step(self, part: PartRange) -> Iterable[tuple[PartRange, str]]:
        for rule in self.rules:
            rejected, accepted = rule.accepts(part)
            assert not (rejected is None and accepted is None)
            if accepted is not None:
                yield accepted, rule.destination
            if rejected is None:
                return
            part = rejected
        yield part, self.otherwise


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        workflow_str, part_str = f.read().split('\n\n')
        # construct workflows
        workflows: dict[str, Workflow] = dict()
        for line in workflow_str.splitlines():
            name = line.split('{')[0]
            rule_strs = line.split('{')[1][:-1].split(',')
            rules: list[Rule] = list()
            for rule_str in rule_strs[:-1]:
                condition, destination = rule_str.split(':')
                rules.append(Rule(
                    condition[0],
                    condition[1] == '>',
                    int(condition[2:]),
                    destination
                ))
            workflows[name] = Workflow(rules, rule_strs[-1])

        # validate workflows
        for workflow in workflows.values():
            for rule in workflow.rules:
                assert rule.category in ['x', 'm', 'a', 's']
                assert (destination in workflows
                        or destination in ['A', 'R'])
            assert (workflow.otherwise in workflows
                    or workflow.otherwise in ['A', 'R'])

    part_states: list[tuple[PartRange, str]] = [
        (PartRange(1, 4000, 1, 4000, 1, 4000, 1, 4000), 'in')]
    TOTAL_STATES = sum(
        part.count_combinations()
        for part, workflow_name in part_states)

    halted_states: list[tuple[PartRange, str]] = list()
    while len(part_states) != 0:
        assert TOTAL_STATES == sum(
            part.count_combinations()
            for part, workflow_name in part_states+halted_states)  # TODO: remove
        new_part_states: list[tuple[PartRange, str]] = list()
        for part, workflow_name in part_states:
            new_part_states.extend(workflows[workflow_name].step(part))

        part_states = list()
        for part, workflow_name in new_part_states:
            if workflow_name in ['A', 'R']:
                halted_states.append((part, workflow_name))
            else:
                part_states.append((part, workflow_name))

    assert TOTAL_STATES == sum(
        part.count_combinations()
        for part, workflow_name in halted_states)

    accepted_count = sum(
        part.count_combinations()
        for part, workflow_name in halted_states
        if workflow_name == 'A')
    print('accepted_count:', accepted_count)

    # construct parts
    #     parts: list[Part] = list()
    #     for x in range(1, 4001):
    #         for m in range(1, 4001):
    #             for a in range(1, 4001):
    #                 for s in range(1, 4001):
    #                     parts.append(Part(x, m, a, s))
    #     print('parts constructed')
    #     print('len(parts):', len(parts))

    # count = 0
    # for part in parts:
    #     workflow_name = 'in'
    #     while workflow_name not in ['A', 'R']:
    #         workflow_name = workflows[workflow_name].step(part)
    #     if workflow_name == 'A':
    #         count += 1
    # print(count)

    # count = sum(1 for _ in filter(
    #     lambda part: accepts(workflows, part),
    #     (
    #         Part(x, m, a, s)
    #         for x in range(1, 4001)
    #         for m in range(1, 4001)
    #         for a in range(1, 4001)
    #         for s in range(1, 4001)
    #     )
    # ))
    # print(count)


if __name__ == '__main__':
    main()
