from collections import defaultdict

starting = [int(n) for n in "0,3,1,6,7,5".split(",")]
# spoken: list[int] = list()

last_spoken: dict[int, int] = dict()
for i, n in enumerate(starting):
    last_spoken[n] = i+1
    # spoken.append(n)

print(last_spoken)


prev = int(starting[-1])
for turn in range(len(starting), 30000000):
    # print(f"turn {turn}")
    # print(f"prev {prev}")
    # print(f"last_spoken.get(prev) {last_spoken.get(prev)}")
    if last_spoken.get(prev) is None:
        cur = 0
    else:
        # print(turn, prev, last_spoken[prev])
        cur = turn - last_spoken[prev]
    # print(f"cur {cur}")
    # spoken.append(cur)
    last_spoken[prev] = turn
    prev = cur
    # print()

# print(spoken)
print(cur)