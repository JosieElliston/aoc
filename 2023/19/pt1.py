from __future__ import annotations
import dataclasses
import os


def print_lines(lines):
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


@dataclasses.dataclass(frozen=True)
class Part:
    x: int
    m: int
    a: int
    s: int


@dataclasses.dataclass(frozen=True)
class Rule:
    category: str
    greater_than: bool
    threshold: int
    destination: str

    def accepts(self, part: Part) -> bool:
        part_value = dataclasses.asdict(part)[self.category]
        if self.greater_than:
            return part_value > self.threshold
        else:
            return part_value < self.threshold


@dataclasses.dataclass(frozen=True)
class Workflow:
    rules: list[Rule]
    otherwise: str

    def step(self, part: Part) -> str:
        for rule in self.rules:
            if rule.accepts(part):
                return rule.destination
        return self.otherwise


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

        # construct parts
        parts: list[Part] = list()
        for line in part_str.splitlines():
            # line = line[1:-1]
            parts.append(Part(*tuple(
                int(name_value.split('=')[1])
                for name_value in
                line[1:-1].split(','))))

    s = 0
    for part in parts:
        workflow_name = 'in'
        while workflow_name not in ['A', 'R']:
            workflow_name = workflows[workflow_name].step(part)
        if workflow_name == 'A':
            s += sum(dataclasses.astuple(part))
    print(s)


if __name__ == '__main__':
    main()
