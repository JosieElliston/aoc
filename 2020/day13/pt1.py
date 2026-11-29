

with open("2020/day13/lines.txt", "r") as f:
    first, second = f.read().split("\n")
    arrive = int(first)
    periods = [int(t) for t in filter(lambda bus: bus != "x", second.split(","))]

times: dict[int, int] = dict()
for bus in periods:
    time = (arrive // bus) * bus + bus
    times[bus] = time

best_bus = min(times, key=times.__getitem__)
time_until = times[best_bus]-arrive
print(best_bus)
print(time_until)
print(best_bus*time_until)
