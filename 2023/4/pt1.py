import os
with open(os.path.dirname(__file__) + '/data.txt', 'r') as f:
    lines = f.read().splitlines()

s = 0
for line in lines:
    line = line.split(': ')[1]
    winning_str, has_str = line.split(' | ')
    winning = {int(numbers) for numbers in winning_str.split()}
    has = {int(numbers) for numbers in has_str.split()}
    intersection = len(winning & has)
    if intersection >= 1:
        s += 2**(intersection-1)
print(s)