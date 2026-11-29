from __future__ import annotations
from collections import Counter, defaultdict
import math
import functools
import os
import sys
import timeit
start = timeit.default_timer()


f = open(os.path.dirname(__file__) + '/input.txt', 'r')
stones = defaultdict(int)
for x in [int(x) for x in f.read().split("\n")[0].split(" ")]:
    if (x not in stones):
        stones[x] = 1
    else:
        stones[x] += 1

N = 3000
for i in range(N):
    new_stones = defaultdict(int)
    for x in stones:
        if x == 0:
            new_stones[1] += stones[0]
        else:
            l = int(math.log10(x)) + 1
            if (l % 2 == 0):
                z = pow(10, l//2)
                y = x % z
                new_stones[y] += stones[x]

                y = x // z
                new_stones[y] += stones[x]
            else:
                y = x * 2024
                new_stones[y] += stones[x]
    stones = new_stones
count = 0
for x in stones:
    count += stones[x]
print(count)
end = timeit.default_timer()
print('time:', end-start)
