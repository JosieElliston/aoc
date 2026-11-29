from __future__ import annotations

with open("2022/day7/lines.txt", "r") as f:
    lines = f.read().split("\n")


class Directory:
    def __init__(self, name: str) -> None:
        self.name = name
        self.children: dict[str, Directory] = dict()
        self.files: dict[str, File] = dict()

class File:
    def __init__(self, name: str, size: int) -> None:
        self.name = name
        self.size = size

root = Directory("/")
cur = root
for line in lines:
    if line[0] == "$":
        if line[2] == "c":
            cur = cur.children[line.split(" ")[-1]]
        elif line[2] == "l":
        else:
            raise ValueError