from collections import defaultdict


with open("2020/day24/lines.txt", "r") as f:
    moves: list[str] = f.read().split("\n")

# class Move:
#     def __init__(self) -> None:
#         self.ne = 0
#         self.e = 0
    
#     def __hash__(self) -> int:
#         return hash((self.ne, self.e))
    
#     def __repr__(self) -> str:
#         return f"(ne: {self.ne}, e: {self.e})"

def parse_move(move_text: list[str]) -> tuple[int, int]:
    ne = 0
    e = 0
    while len(move_text) != 0:
        first = move_text.pop(0)
        east = (first == "e") - (first == "w")
        if east == 0:
            second = move_text.pop(0)
            assert first in ["n", "s"]
            assert second in ["e", "w"]
            pair = first + second
            northeast = (pair == "ne") - (pair == "sw")
            southeast = (pair == "se") - (pair == "nw")
            assert northeast != southeast
            ne += northeast
            e += southeast
            ne -= southeast
        else:
            e += east
    return (ne, e)

counts: dict[tuple[int, int], int] = defaultdict(int)
for move_text in moves:
    counts[parse_move(list(move_text))] += 1


for key in counts:
    print(key, counts[key])

print(list(filter(lambda pos: counts[pos]%2, counts.keys())))
print(sum(count%2 for count in counts.values()))