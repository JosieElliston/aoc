with open("2022/day1/lines.txt", "r") as f:
    lines = f.read()

unsplit = lines.split("\n\n")
elves = [sum(int(a) for a in line.split("\n")) for line in unsplit]
print(max(elves))
# print(elves)


