# top 651 for part 2

from __future__ import annotations
import os
import timeit
start = timeit.default_timer()


f = open(os.path.dirname(__file__) + '/input.txt', 'r')
data = f.read().split("\n")
count = 0
for l in data:
    for w in l.split(","):
        if w == "":
            continue
        x, y = w.split("-")
        for id_int in range(int(x), int(y)+1):
            id = str(id_int)
            k = 2
            while True:
                t = id[:len(id)//k]
                if (len(t) == 0 or len(t)*k > len(id)):
                    break
                if (id == t*k):
                    count += id_int
                    break
                k += 1
print(count)

end = timeit.default_timer()
print('time:', end-start)
