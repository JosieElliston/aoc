import os
# with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    lines = f.read().splitlines()
    times = [int(time) for time in lines[0].split()[1:]]
    distances = [int(distance) for distance in lines[1].split()[1:]]

print(f'lines: {lines}')
print(times)
print(distances)

s = 1
for (max_time, min_distance) in zip(times, distances):
    ways = 0
    for hold_time in range(max_time+1):
        if min_distance < hold_time * (max_time - hold_time):
            ways += 1
    # print(f'ways: {ways}')
    s *= ways
print(s)