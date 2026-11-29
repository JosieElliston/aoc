Coord = tuple[int, int]
Sensor = tuple[int, int, int]

def distance(a: Coord, b: Coord) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

sensors: list[Sensor] = list()
ROW = 10
beacons: set[int] = set() # the x values of beacons in the ROW
with open('2022/day15/lines.txt', 'r') as f:
    for line in f.read().split('\n'):
        s, b = line.split(':')
        s_x, s_y = (int(a) for a in s[s.index('=')+1:].split(', y='))
        b_x, b_y = (int(a) for a in b[b.index('=')+1:].split(', y='))
        sensors.append(
            (s_x, s_y,
            distance((s_x, s_y), (b_x, b_y)))
        )
        if b_y == ROW:
            beacons.add(b_x)
range_max = max(s[2] for s in sensors)
x_min = min(s[0] for s in sensors) - range_max
x_max = max(s[0] for s in sensors) + range_max
print('range max', range_max)
print('x min', x_min)
print('x max', x_max)
print('\n'.join(str(s) for s in sensors))
# visible = [False for x in range(x_min, x_max+1)]
# visible: set[int] = set()
ranges: set[tuple[int, int]] = set()
for sensor in sensors:
    d = abs(ROW-sensor[1])
    r = sensor[2]-d
    if r >= 0:
        ranges.add((sensor[0]-r, sensor[0]+r))

    # for x in range(x_min, x_max+1):
    #     if distance((sensor[0], sensor[1]), (x, ROW)) <= sensor[2]:
    #         # visible.add(x)
    #         visible[x-x_min] = True
    #         print('count', visible.count(True)-1)
# print('ranges', ranges)
# visible: set[int] = set()
# for index in ranges:
#     visible.update(range(index[0], index[1]+1))
# visible -= beacons
# print(visible)
# # print(' '.join('#' if v else '.' for v in visible))
# print('ranges count', len(visible))

def merge(ranges) -> list[tuple[int, int]]:
    merged: list[tuple[int, int]] = [ranges.pop()]
    while ranges:
        new = ranges.pop()
        for i, old in enumerate(merged):
            if old[0] <= new[0] <= old[1] <= new[1]:
                merged[i] = old[0], new[1]
                break
            if new[0] <= old[0] <= new[1] <= old[1]:
                merged[i] = new[0], old[1]
                break
            if old[0] <= new[0] <= new[1] <= old[1]:
                break
        else:
            merged.append(new)
    return merged

merged0 = list(ranges)
print('not merged', merged0)
while True:
    merged1 = merge(merged0.copy())
    if len(merged0) == len(merged1):
        break
    merged0 = merged1

print('merged', merged0)
count = sum(index[1]-index[0]+1 for index in merged0) - len(beacons)
print('count', count)

# visible: set[int] = set()
# for index in merged0:
#     visible.update(range(index[0], index[1]+1))
# visible -= beacons
# print('visible', visible)
# # print(' '.join('#' if v else '.' for v in visible))
# print('merged count', len(visible))

