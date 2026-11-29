import os

Box = list[tuple[str, int]]

with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines = f.read().replace('\n', '').split(',')

print(f'lines: {lines}')

def has(line: str) -> int:
    s = 0
    for c in line:
        s += ord(c)
        s *= 17
    s %= 256
    return s

def main():
    boxes: list[Box] = [list() for _ in range(256)]
    for line in lines:
        # print()
        # print(boxes)
        if '-' in line:
            label = line[:-1]
            box_i = has(label)
            # print(boxes[box_i])
            for lens_i in range(len(boxes[box_i])):
                if boxes[box_i][lens_i][0] == label:
                    boxes[box_i].pop(lens_i)
                    break
            assert label not in (lens[0] for lens in boxes[box_i])
        elif '=' in line:
            label = line[:-2]
            focal_length = int(line[-1])
            box_i = has(label)
            try:
                lens_i= [lens[0] for lens in boxes[box_i]].index(label)
                boxes[box_i][lens_i] = boxes[box_i][lens_i][0], focal_length
            except ValueError:
                boxes[box_i].append((label, focal_length))
        else:
            assert False
    s = 0
    for box_i, box in enumerate(boxes):
        for lens_i, lens in enumerate(box):
            s += (box_i + 1) * (lens_i + 1) * (lens[1])
    print(s)
main()