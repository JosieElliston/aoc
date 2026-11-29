import os
with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    lines = f.read().splitlines()
    max_time = int(''.join(lines[0].split()[1:]))
    min_distance = int(''.join(lines[1].split()[1:]))

ways = 0
for hold_time in range(max_time+1):
    if min_distance < hold_time * (max_time - hold_time):
        ways += 1
print(f'ways: {ways}')