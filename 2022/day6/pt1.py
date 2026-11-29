with open("2022/day6/lines.txt", "r") as f:
    stream = f.read().strip()

for i in range(len(stream)):
    if len(set(stream[i:i+4])) == 4:
        print(i+4)
        break
