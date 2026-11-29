from __future__ import annotations
from collections import defaultdict
from typing import *

# class Node:
#     def __init__(self, name: str, flow: int) -> None:
#         self.name: Final = name
#         self.flow: Final = flow


nodes: dict[str, int] = dict()

# valves: dict[str, int] = dict()
# opened: dict[str, int] = dict()
# targets: dict[str, int] = dict() # unopened, nonzero valves


graph: dict[str, dict[str, int]] = defaultdict(dict) # name, name -> distance
with open('2022/day16/lines.txt', 'r') as f:
    for line in f.read().split('\n'):
        first, second = line.split("; ")
        name = first.split(" ")[1]
        flow = int(first.split("=")[-1])
        nodes[name] = flow
        tokens = second.split(", ")
        neighbors = [tokens[0].split(" ")[-1]] + tokens[1:]
        for neighbor in neighbors:
            graph[name][neighbor] = 1

def print_graph(graph) -> None:
    print('   ', end='')
    for a in nodes:
        print(a, end=' ')
    print()
    for a in nodes:
        print(a, end=' ')
        for b in nodes:
            val = graph[a].get(b)
            if val is None:
                val = ''
            print(str(val).ljust(2), end=' ')
        print()


print(graph)
print_graph(graph)


# pressure: int = 0
# def pressure_tick() -> None:
#     # changes pressure
#     pressure += sum(opened.values())

# optimization: make nodes with (0 flow) or (already open) not part of the main graph, and instead just as a edge, change the graph every time we open a valve and dissolve it from the graph. distance between each node is unchanged, there just is 1 less node


# class Edge:
#     def __init__(self, nodes: tuple[Node, Node]) -> None:
#         if nodes[0].name > nodes[1].name:
#             nodes = nodes[1], nodes[0]
#         self.nodes: Final = nodes
    
#     def __hash__(self) -> int:
#         return hash(self.nodes)

# class Graph:
#     def __init__(self, nodes: set[Node], edges: dict[Edge, int]) -> None:
#         self.nodes = nodes
#         self.edges = edges
    
#     def compact(self) -> None:



