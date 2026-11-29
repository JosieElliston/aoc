with open("2020/day10/lines.txt", "r") as f:
    adapters = sorted(int(n) for n in f.read().split("\n"))
adapters.insert(0, 0)
adapters.append(adapters[-1]+3)
deltas: dict[int, int] = {1: 0, 2: 0, 3: 0}
for i in range(len(adapters)-1):
    deltas[adapters[i+1]-adapters[i]] += 1

print(deltas)
print(deltas[1]*deltas[3])
