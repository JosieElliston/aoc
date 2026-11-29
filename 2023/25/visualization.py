from __future__ import annotations
from ast import mod
from copy import deepcopy
import dataclasses
import itertools
import os
from re import M
from typing import Iterable
from collections import defaultdict, deque
import pydot
import graphviz
from pyvis.network import Network
from scoping import scoping
import networkx
import pyvis

PATH = os.path.dirname(__file__) + '/graphs/graph'


def pyvis_render(connections: dict[str, list[str]]):

    # graph = pyvis_graph(modules)
    graph = pyvis.network.Network()
    # for source in connections:
    for source in connections:
        graph.add_node(source)
        for target in connections[source]:
            graph.add_node(target)
    for source in connections:
        for target in connections[source]:
            graph.add_edge(source, target)
    # print(graph)
    graph.toggle_physics(True)
    graph.show_buttons(filter_=['physics'])
    graph.show(PATH+'.html', notebook=False)
    # print(PATH+'.html')
    # graph.show('graph.html', notebook)


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]
        connections: dict[str, list[str]] = defaultdict(list)
        for line in f.read().splitlines():
            source, target_str = line.split(': ')
            for target in target_str.split(' '):
                connections[source].append(
                    target)
        connections = dict(connections)

    pyvis_render(connections)


if __name__ == '__main__':
    main()
