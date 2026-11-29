Coord = tuple[int, int]
Sensor = tuple[int, int, int]

def distance(a: Coord, b: Coord) -> int:
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

sensors: list[Sensor] = list()
MAX = 4000000
# beacons: set[int] = set() # the x values of beacons in the ROW
with open('2022/day15/lines.txt', 'r') as f:
    for line in f.read().split('\n'):
        s, b = line.split(':')
        s_x, s_y = (int(a) for a in s[s.index('=')+1:].split(', y='))
        b_x, b_y = (int(a) for a in b[b.index('=')+1:].split(', y='))
        sensors.append(
            (s_x, s_y,
            distance((s_x, s_y), (b_x, b_y)))
        )
        # if b_y == ROW:
        #     beacons.add(b_x)
# range_max = max(s[2] for s in sensors)
x_min = 0
x_max = MAX
# print('range max', range_max)
# print('x min', x_min)
# print('x max', x_max)
# print('\n'.join(str(s) for s in sensors))
# visible = [False for x in range(x_min, x_max+1)]
# visible: set[int] = set()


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

def clip(n: int) -> int:
    if n < 0:
        return 0
    elif n > MAX:
        return MAX
    else:
        return n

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
            if new[0] <= old[0] <= old[1] <= new[1]:
                merged[i] = new
                break
            if old[1]+1 == new[0]:
                merged[i] = old[0], new[1]
                break
        else:
            merged.append(new)
    return merged

for row in range(MAX):
    merged0: list[tuple[int, int]] = list()
    for sensor in sensors:
        d = abs(row-sensor[1])
        r = sensor[2]-d
        if r >= 0:
            merged0.append((
                clip(sensor[0]-r),
                clip(sensor[0]+r)
            ))

    # print('not merged', merged0)
    while True:
        merged1 = merge(merged0.copy())
        if len(merged0) == len(merged1):
            break
        merged0 = merged1

    # print('merged', merged0)
    if len(merged0) > 1:
        print('weird merged', merged0)
        gap = min(a[1] for a in merged0), max(a[0] for a in merged0)
        assert gap[1]-gap[0] == 2
        print('pos', gap[0]+1, row)
        print('tuning frequency', 4000000*(gap[0]+1)+row)
        # break

# visible: set[int] = set()
# for index in merged0:
#     visible.update(range(index[0], index[1]+1))
# visible -= beacons
# print('visible', visible)
# # print(' '.join('#' if v else '.' for v in visible))
# print('merged count', len(visible))

