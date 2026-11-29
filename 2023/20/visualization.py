from __future__ import annotations
from ast import mod
from copy import deepcopy
import dataclasses
import itertools
import os
from re import M
from typing import Iterable
from collections import deque
import pydot
import graphviz
from pyvis.network import Network
from scoping import scoping
import networkx
import pyvis

from module_classes import Module, FlipFlop, Conjunction, Broadcast, Untyped

PATH = os.path.dirname(__file__) + '/graphs/graph'


# @dataclasses.dataclass
# class Module:
#     name: str
#     destination_names: list[str]


# @dataclasses.dataclass
# class FlipFlop(Module):
#     pass


# @dataclasses.dataclass
# class Conjunction(Module):
#     pass


# @dataclasses.dataclass
# class Broadcast(Module):
#     pass


# @dataclasses.dataclass
# class Untyped(Module):
#     pass


def graphviz_graph(modules: dict[str, Module]) -> graphviz.Digraph:
    dot = graphviz.Digraph()
    for name, module in modules.items():
        # print(type(module))
        if isinstance(module, FlipFlop):
            color = 'red'
        elif isinstance(module, Conjunction):
            color = 'blue'
        elif isinstance(module, Broadcast):
            color = 'grey'
        elif isinstance(module, Untyped):
            color = 'black'
        else:
            assert False
        dot.node(name, color=color)
    for source_name, source in modules.items():
        for destination_name in source.destination_names:
            dot.edge(
                source_name, destination_name, color="black")
    return dot


def graphviz_render(modules: dict[str, Module]) -> None:
    dot = graphviz_graph(modules)
    dot.render(PATH, view=True)
    # dot.render(os.path.dirname(__file__) + '/graphs/graph.gv', view=True)


def save_dot(modules: dict[str, Module]) -> None:
    dot = graphviz_graph(modules)
    dot.save(PATH)


def pydot_graph(modules: dict[str, Module]) -> pydot.Dot:
    save_dot(modules)
    # graph = pydot.Dot("my_graph", graph_type="graph", bgcolor="white")
    # for name, module in modules.items():
    #     if module.t == 'flip_flop':
    #         color = 'red'
    #     elif module.t == 'conjunction':
    #         color = 'blue'
    #     elif module.t == 'broadcaster':
    #         color = 'grey'
    #     elif module.t == 'untyped':
    #         color = 'black'
    #     else:
    #         assert False
    #     graph.add_node(pydot.Node(name, shape="circle", color=color))
    # for source_name, source in modules.items():
    #     for destination_name in source.destination_names:
    #         graph.add_edge(pydot.Edge(
    #             source_name, destination_name, color="black"))
    # graph.write_png(os.path.dirname(__file__) + '/graph.png')
    return pydot.graph_from_dot_file(
        PATH)[0]  # type: ignore


def pydot_render(modules: dict[str, Module]) -> None:
    pydot_graph(modules).create(PATH)


def networkx_graph(modules: dict[str, Module]):
    return networkx.drawing.nx_pydot.from_pydot(pydot_graph(modules))


# def networkx_render(modules: dict[str, Module]) -> None:
#     raise NotImplemented


def pyvis_graph(modules: dict[str, Module]) -> pyvis.network.Network:
    graph = pyvis.network.Network(height='700px', directed=True)
    # graph.from_DOT(PATH)
    graph.from_nx(networkx_graph(modules))
    return graph


def pyvis_render(modules: dict[str, Module]):
    graph = pyvis_graph(modules)
    # print(graph)
    graph.toggle_physics(True)
    graph.show_buttons(filter_=['physics'])
    graph.show(PATH+'.html', notebook=False)
    # print(PATH+'.html')
    # graph.show('graph.html', notebook)


def main():
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
        # with open(os.path.dirname(__file__) + '/test1.txt', 'r') as f:  # 32000000
        # with open(os.path.dirname(__file__) + '/test2.txt', 'r') as f:  # 11687500
        # lines: list[int] = [int(line) for line in f.readlines()]
        # lines: list[list[int]] = [[int(c) for c in line]
        #                           for line in f.read().splitlines()]

        modules: dict[str, Module] = dict()
        with scoping():
            for line in f.read().splitlines():
                type_name, destinations_str = line.split(' -> ')
                destinations = destinations_str.split(', ')
                if type_name == 'broadcaster':
                    modules[type_name] = Broadcast(
                        type_name, destinations)
                elif type_name[0] == '%':
                    modules[type_name[1:]] = FlipFlop(
                        type_name[1:], destinations, False)
                elif type_name[0] == '&':
                    modules[type_name[1:]] = Conjunction(
                        type_name[1:], destinations, dict())
                # else:
                    # assert type_name == 'output'
                    # modules[type_name] = Untyped(type_name, [])

        with scoping():
            # create untyped modules
            untyped_names: set[str] = set()
            for source in modules.values():
                for destination_name in source.destination_names:
                    if destination_name not in modules:
                        assert destination_name == 'output' or destination_name == 'rx'
                        untyped_names.add(destination_name)
            for untyped_name in untyped_names:
                modules[untyped_name] = Untyped(untyped_name, [])

    # graphviz_render(modules)
    # pydot_render(modules)
    pyvis_render(modules)


if __name__ == '__main__':
    main()
