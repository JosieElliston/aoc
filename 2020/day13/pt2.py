

from typing import Final, Optional
import numpy as np
import timeit

# with open("2020/day13/lines.txt", "r") as f:
#     second = f.read().split("\n")[1]
#     periods_unfiltered: list[Optional[int]] = 



# def valid(time: int) -> bool:
#     for delay, bus in enumerate(periods):
#         if bus is None:
#             continue
#         if time % bus != delay:
#             return False
#     return True

# time = 0
# while True:
#     if valid(time):
#         print(time)
#         break
#     time += 1

# t mod bus = n
# t mod 7 = 0
# t mod 13 = 1
# # t mod * = 2
# # t mod * = 3
# t mod 59 = 4


# def step() -> None:
    
    
    # for i in range(1, len(times)):
    #     times[i] += 1
    #     times[i] %= period


# def correct_portion(times: list[int]) -> bool:
#     for delay, modulo in enumerate(periods):
#         if modulo is None:
#             continue
#         if times[delay] % modulo != delay:
#             return False
#     return True

# def print_stuff():
#     print("periods", periods)
#     # print("goal_times", goal_times)
#     print("modulo_times", modulo_times)
#     print("global_time", time)
    
    # print()

def parse(line: str) -> tuple[np.ndarray, np.ndarray]:
    periods_unfiltered = [int(t) if t != "x" else None for t in line.split(",")]
    periods = np.array(list(filter(lambda t: t is not None, periods_unfiltered)), np.int32)
    goal_times: Final = np.array(list(filter(lambda i: periods_unfiltered[i] is not None, range(len(periods_unfiltered)))), np.int32)
    return periods, goal_times

def time_until(periods: np.ndarray, goal_times: np.ndarray) -> int:
    modulo_times = goal_times
    time = 0
    zero = np.zeros(len(goal_times), np.int32)
    start = timeit.default_timer()
    while not np.array_equal(modulo_times, zero):
        # print_stuff()
        # modulo_times += periods[0]
        # modulo_times %= periods
        # global_time += periods[0]
        # modulo_times += 1
        # modulo_times %= periods
        time += periods[0]
        modulo_times += periods[0]
        modulo_times %= periods
    end = timeit.default_timer()
    print(f"{len(periods)}, {end-start}")
    return time

for line, oracle in {
    "7,13,x,x,59,x,31,19": 1068781,
    "17,x,13,19": 3417,
    "67,7,59,61": 754018,
    "67,x,7,59,61": 779210,
    "67,7,x,59,61": 1261476,
    "1789,37,47,1889": 1202161486
}.items():
    time = time_until(*parse(line))
    print(time)
    assert time == oracle

print(time_until(*parse("41,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,37,x,x,x,x,x,659,x,x,x,x,x,x,x,23,x,x,x,x,13,x,x,x,x,x,19,x,x,x,x,x,x,x,x,x,29,x,937,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,x,17")))

