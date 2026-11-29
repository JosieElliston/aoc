from typing import Callable, Optional


with open("2020/day19/lines.txt", "r") as f:
    rules_text, messages_text = f.read().split("\n\n")
    messages: list[str] = messages_text.split("\n")

# class Rule:
#     def __init__(self, text: str) -> None:
#         self
#         pass
    
#     def apply(self, message: str) -> Optional[str]:
#         # returns None if the message is invalid
#         # returns the message without the starting bit which the rule applies to
#         pass

#     def __repr__(self) -> str:
#         pass

def apply_case(case: list[int], message: Optional[str]) -> Optional[str]:
    if message is None:
        return None
    for rule in case:
        if rule in bases:
            if message[0] != bases[rule]:
                return None
            message = message[1:]
        else:
            applied = apply_rule(rules[rule], message)
            if applied is None:
                return None
            message = applied
    assert message is not None
    return message

def apply_rule(rule: list[list[int]], message: Optional[str]) -> Optional[str]:
    # returns None if the message is found to be invalid
    # returns the message without the starting bit which the rule applies to
    print("apply_rule")
    print("rule", rule)
    print("message", message)
    print()

    if message is None:
        return None
    for case in rule:
        applied = apply_case(case, message)
        if applied is not None:
            return applied
    return None

bases: dict[int, str] = dict()
rules: dict[int, list[list[int]]] = dict()
for line in rules_text.split("\n"):
    line = line.replace(" ", "")
    index, rule = line.split(":")
    if '"' in rule:
        bases[int(index)] = rule[1]
    else:
        parsed: list[list[int]] = list()
        # print(rule.split("|"))
        for case in rule.split("|"):
            # print(case)
            parsed.append([int(i) for i in case])
        rules[int(index)] = parsed

def print_rule(rule_i: int, depth: int) -> None:
    print("    "*depth, end="")
    if rule_i in bases:
        print(bases[rule_i])
    else:
        print(rules[rule_i])
        for case in rules[rule_i]:
            for rule in case:
                print_rule(rule, depth+1)
            print()

def get_messages(rule_i: int, messages: list[str]) -> list[str]:
    print("get_messages")
    print("rule_i", rule_i)
    print("messages", messages)
    if rule_i in bases:
        return [message + bases[rule_i] for message in messages]
        # print(bases[rule_i])
    else:
        # print(rules[rule_i])
        rule_messages: list[str] = list()
        for case in rules[rule_i]:
            case_messages: list[str]
            case_message
            for rule in case:
                case_messages += get_messages(rule, messages)
            rule_messages += case_messages
            rule_messages.append([])
        return rule_messages

print("bases", bases)
print("rules", rules)

print_rule(0, 0)
print(get_messages(0, [""]))

# count = 0
# for message in messages[:1]:
#     print("new message", message)
#     after = apply_rule(rules[0], message)
#     print("after", after)
#     if after is not None:
#         assert after == ""
#         count += 1
        

# print("count", count)