import functools
import os
# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    lines = f.read().splitlines()

intersections: list[int] = [-1]
# intersections: dict[int, int] = dict()
for line in lines:
    id, numbers = line.split(': ')
    winning_str, has_str = numbers.split(' | ')
    intersections.append(len(
        {int(card) for card in winning_str.split()} &
        {int(card) for card in has_str.split()}
    ))
    # intersections[int(id.split(' ')[-1])] = len(
    #     {int(card) for card in winning_str.split(' ') if card != ''} &
    #     {int(card) for card in has_str.split(' ') if card != ''}
    # )

# print(intersections)

# s = 0
# stack = list(range(1, len(intersections)))
# while len(stack) != 0:
#     s += 1
#     id = stack.pop(-1)
#     for i in range(intersections[id]):
#         stack.append(id + i + 1)
# print(s)

@functools.cache
def num_cards(id: int) -> int:
    return 1 + sum(num_cards(id + i + 1) for i in range(intersections[id]))
print(sum(num_cards(id) for id in range(1, len(intersections))))