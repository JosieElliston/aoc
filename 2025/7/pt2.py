from __future__ import annotations
from collections import Counter
import os
import timeit
start = timeit.default_timer()


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines = f.read().splitlines()
    beams = Counter([lines[0].index('S')])
    ret = 0
    for line in lines[1:]:
        # if '^' not in line:
        #     continue
        new_beams = Counter()
        for i, count in beams.items():
            if line[i] == '.':
                new_beams[i] += count
            elif line[i] == '^':
                new_beams[i-1] += count
                new_beams[i+1] += count
                ret += count
            else:
                raise ValueError
        beams = new_beams
    print(ret+1)


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
