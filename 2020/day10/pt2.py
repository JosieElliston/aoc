from __future__ import annotations

with open("2020/day10/lines.txt", "r") as f:
    adapters = sorted(int(n) for n in f.read().split("\n"))
# adapters.insert(0, 0)
adapters.append(adapters[-1]+3)

Arrangement = tuple[int, ...]

def extend(arr: Arrangement, n: int) -> set[Arrangement]:
    arrangements: set[Arrangement] = set()

    i = len(arr)-1
    while i >= 0 and n - arr[i] <= 3:
        arrangements.add(arr[:i+1] + (n,))
        i -= 1
    return arrangements

def validate(arr: Arrangement) -> None:
    assert arr[0] == 0
    assert arr[-1] <= adapters[-1]
    for i in range(len(arr)-1):
        delta = arr[i+1] - arr[i]
        assert 1 <= delta <= 3
        
arrangements: set[Arrangement] = {(0,)}
for n in adapters:
    new: set[Arrangement] = set()
    for arr in arrangements:
        extended = extend(arr, n)
        new.update(extended)
        # print(extended)
    arrangements = new
    # print(arrangements)

for arr in arrangements:
    assert arr[-1] == adapters[-1]
# print(arrangements)
print(len(arrangements))