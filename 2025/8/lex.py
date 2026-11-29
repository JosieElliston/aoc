import heapq
import os
import timeit

start_time = timeit.default_timer()
f = open(os.path.dirname(__file__) + '/input.txt', 'r')
data = f.read().split("\n")

# Read in each point and construct the disjoint sets so each point points at itself
points: list[tuple[int, int, int]] = []
disjoint_sets: list[int] = []
pq = []

for i, point in enumerate(data):
    x, y, z = point.split(",")
    p1 = (int(x), int(y), int(z))
    points.append(p1)
    disjoint_sets.append(i)

    # # Add each pair to the priority queue
    # for j in range(len(points)-1):
    #     p2 = points[j]
    #     d = (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2 + (p1[2]-p2[2])**2
    #     # heapq.heappush(pq, (d, [i, j]))
    #     # pairs.append((i, j))
    #     pq.append((d, (i, j)))

Point = tuple[int, int, int]


def dist2(a: Point, b: Point) -> int:
    return (
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2 +
        (a[2] - b[2]) ** 2
    )


pq = [
    (dist2(points[i], points[j]), (i, j))
    for i in range(len(points))
    for j in range(i + 1, len(points))
]
heapq.heapify(pq)


def find(x: int) -> int:
    if disjoint_sets[x] == x:
        return x
    y = find(disjoint_sets[x])
    disjoint_sets[x] = y
    return y


# Track how many total connected components there are and use union-find to check
# if we should/should not add an edge. If we do, reduce the connected component count
connected_components = len(points)
while len(pq) != 0:
    d, pair = heapq.heappop(pq)
# for pair in pairs:
    i, j = pair
    i2, j2 = find(i), find(j)
    if i2 != j2:
        disjoint_sets[j] = i2
        disjoint_sets[j2] = i2
        connected_components -= 1

    if connected_components == 1:
        print(points[i][0] * points[j][0])
        break
print(timeit.default_timer() - start_time)
