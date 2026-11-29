
from typing import Final, Optional
import numpy as np
import timeit

def parse(line: str) -> tuple[np.ndarray, np.ndarray]:
    periods_unfiltered = [int(t) if t != "x" else None for t in line.split(",")]
    periods = np.array(list(filter(lambda t: t is not None, periods_unfiltered)), np.int64)
    goal_times: Final = np.array(list(filter(lambda i: periods_unfiltered[i] is not None, range(len(periods_unfiltered)))), np.int64)
    return periods, goal_times

def time_until(periods: np.ndarray, goal_times: np.ndarray) -> int:
    modulo_times = goal_times
    timestamp = 0
    delta = periods[0]
    nonzeros = set(range(1, len(periods)))
    start = timeit.default_timer()
    while len(nonzeros) != 0:
        modulo_times += delta
        modulo_times %= periods
        timestamp += delta
        for i in range(len(periods)):
            if i not in nonzeros:
                assert modulo_times[i] == 0
        for i in nonzeros:
            if modulo_times[i] == 0:
                delta *= periods[i]
                nonzeros.remove(i)
                # print("delta", delta)
                break
        
    end = timeit.default_timer()
    print("periods", periods)
    print("runtime", end-start)
    return timestamp

for line, oracle in {
    "7,13,x,x,59,x,31,19": 1068781,
    "17,x,13,19": 3417,
    "67,7,59,61": 754018,
    "67,x,7,59,61": 779210,
    "67,7,x,59,61": 1261476,
    "1789,37,47,1889": 1202161486,
    "41,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,37,x,x,x,x,x,659,x,x,x,x,x,x,x,23,x,x,x,x,13,x,x,x,x,x,19,x,x,x,x,x,x,x,x,x,29,x,937,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,17": None
}.items():
    timestamp = time_until(*parse(line))
    print(timestamp)
    print()
    assert oracle is None or timestamp == oracle
