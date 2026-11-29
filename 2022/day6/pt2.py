with open("2022/day6/lines.txt", "r") as f:
    stream = f.read().strip()    

print(stream)
length = 14

for i in range(len(stream)):
    lo = i
    hi = i+length
    assert hi < len(stream)
    l = list(stream[lo:hi])
    print(l)
    assert len(l) == length
    s = set(stream[lo:hi])
    print(s)
    if len(s) == length:
        print(hi)
        break