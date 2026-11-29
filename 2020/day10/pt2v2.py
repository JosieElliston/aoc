from collections import defaultdict


with open("2020/day10/lines.txt", "r") as f:
    adapters = sorted(int(n) for n in f.read().split("\n"))
adapters.insert(0, 0)
adapters.append(adapters[-1]+3)

Arrangement = tuple[int, ...]

def popped(arr: Arrangement, i: int) -> Arrangement:
    return arr[:i] + arr[i+1:]

def variations(arr: Arrangement) -> set[Arrangement]:
    new: set[Arrangement] = set()
    for i in range(1, len(arr)-1):
        if arr[i+1] - arr[i-1] <= 3:
            # new.update(variations(popped(arr, i)))
            new.add(popped(arr, i))
    return new

# def full(arr: Arrangement) -> set[Arrangement]:
#     print("full")
#     extended = variations(arr)
#     print("extended", extended)
#     new: set[Arrangement] = {arr}
#     if len(extended) != 0:
#         for a in extended:
#             new.update(variations(a))
#         # recurse more here?????
#     return new

def count(adapters: Arrangement) -> int:
    print("adapters", adapters)
    arrs: dict[int, set[Arrangement]] = defaultdict(set) # from length to arrangements
    arrs[len(adapters)] = {adapters}
    length = len(adapters)
    while len(arrs[length]) != 0:
        print("length", length, "len", len(arrs[length]))
        for arr in arrs[length]:
            arrs[length-1].update(variations(arr))
        length -= 1
    assert len(arrs[len(adapters)]) == 1
    # print(arrs)
    return sum(len(arr) for arr in arrs.values())

def section(adapters: Arrangement) -> int:
    # break apart adapters into sections who's endpoints cannot be modified (this is true for gaps of three)
    # compute the individual counts, then multiply them
    # print("section", adapters)
    if len(adapters) == 0:
        raise ValueError
    if len(adapters) == 1:
        return 1
    i = 0
    while adapters[i+1] - adapters[i] != 3:
        i += 1
    return count(adapters[:i+1]) * section(adapters[i+1:])


print(section(tuple(adapters)))