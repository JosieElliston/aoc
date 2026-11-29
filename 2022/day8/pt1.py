with open("2022/day8/lines.txt", "r") as f:
    heights = [[int(h) for h in line] for line in f.read().split("\n")]

print("\n".join("".join(str(h) for h in line) for line in heights))

visible = [[False for i in range(len(heights[0]))] for j in range(len(heights))]

for row in range(len(heights)):
    max_height = heights[row][0]
    visible[row][0] = True
    for col in range(1, len(heights[0])):
        if heights[row][col] > max_height:
            visible[row][col] = True
            max_height = heights[row][col]

    max_height = heights[row][-1]
    visible[row][-1] = True   
    for col in range(len(heights[0])-1, 0, -1):
        if heights[row][col] > max_height:
            visible[row][col] = True
            max_height = heights[row][col]
            # print(row, col)
print("\n".join("".join("#" if h else "." for h in line) for line in visible))
print()

for col in range(len(heights[0])):
    max_height = heights[0][col]
    visible[0][col] = True
    for row in range(1, len(heights[0])):
        if heights[row][col] > max_height:
            visible[row][col] = True
            max_height = heights[row][col]

    max_height = heights[-1][col]
    visible[-1][col] = True   
    for row in range(len(heights[0])-1, 0, -1):
        if heights[row][col] > max_height:
            visible[row][col] = True
            max_height = heights[row][col]
            # print(row, col)
    

print("\n".join("".join("#" if h else "." for h in line) for line in visible))
print(sum(line.count(True) for line in visible))