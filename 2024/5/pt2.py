from __future__ import annotations
from collections import defaultdict
from email.policy import default
import itertools
import os


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def is_valid(update: list[int]) -> bool:
    for i in range(len(update)):
        l = update[i]
        for r in rules[l]:
            if r in update and not i < update.index(r):
                return False
    return True


with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    # lines: list[list[int]] = [[int(c) for c in line]
    #                           for line in f.read().splitlines()]
    rules_str, updates_str = f.read().split('\n\n')
    rules_list: list[tuple[int, int]] = [
        tuple(map(int, line.split('|')))
        for line in rules_str.splitlines()]  # type: ignore
    rules = defaultdict(list)
    for rule in rules_list:
        rules[rule[0]].append(rule[1])
    updates = [
        list(map(int, line.split(',')))
        for line in updates_str.splitlines()]

# print(rules)
# print(updates)

ret = 0
for update in updates:
    # print(update)
    if not is_valid(update):
        while not is_valid(update):
            for i in range(len(update)):
                l = update[i]
                for j in range(i+1, len(update)):
                    r = update[j]
                    if l in rules[r]:
                        update[i], update[j] = update[j], update[i]
        assert is_valid(update)
        ret += update[len(update)//2]
        
        # for update_prime in itertools.permutations(update):
        #     if is_valid(update_prime):
        #         ret += update_prime[len(update_prime)//2]
print(ret)
