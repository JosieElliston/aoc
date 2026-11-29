from __future__ import annotations
from typing import Optional
# import sys
# sys.setrecursionlimit(10000) 

with open("2020/day19/lines.txt", "r") as f:
    rules_text, messages_text = f.read().split("\n\n")
    messages: list[str] = messages_text.split("\n")


# to verify whether a number applies, you can only test it on the first bit

class Rule:    
    @staticmethod
    def init(rule: str) -> Root|Leaf:
        if '"' in rule:
            return Root(rule[1])
        else:
            # print(case for case in rule.split("|"))
            # print([Case([i for i in case.split(" ")]) for case in rule.split("|")])
            return Leaf([Case([int(i) for i in case.split(" ")]) for case in rule.split(" | ")])

class Root(Rule):
    def __init__(self, letter: str) -> None:
        self.letter = letter
    
    def valid(self, message: str) -> Optional[str]:
        if message[0] == self.letter:
            return message[1:]
        else:
            return None
    
    def __repr__(self) -> str:
        return self.letter

class Leaf(Rule):
    def __init__(self, cases: list[Case]) -> None:
        self.cases = cases
    
    def valid(self, message: str) -> Optional[str]:
        for case in self.cases:
            validated = case.valid(message)
            if validated is not None:
                return validated
        return None
    
    def __repr__(self) -> str:
        return str(self.cases)

class Case:
    def __init__(self, pointers: list[int]) -> None:
        self.pointers = pointers
    
    def valid(self, message: str) -> Optional[str]:
        cur: Optional[str] = message
        for pointer in self.pointers:
            if cur is None:
                return None
            cur = mapping[pointer].valid(cur)
        return cur
    
    def __repr__(self) -> str:
        return str(self.pointers)

mapping: dict[int, Root|Leaf] = dict()

for line in rules_text.split("\n"):
    # line = line.replace(" ", "")

    index, rule = line.split(": ")
    mapping[int(index)] = Rule.init(rule)

# for i in sorted(mapping.keys()):
#     print(i, mapping[i])

# print(mapping)
# raise NotImplemented
count = 0
for i, message in enumerate(messages):
    valid = mapping[0].valid(message) == ""
    if valid:
        count += 1
        
    # print(f"{message} {valid}")
    # if [True, False, True, False, False][i] == valid:
    #     print("\033[92mtest passed\033[0m")
    # else:
    #     print("\033[91mtest failed\033[0m")
    # print()

print("count", count)