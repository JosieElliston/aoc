from __future__ import annotations
import os
import timeit
from utils import Graph
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


def main() -> None:
    with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
        lines: list[tuple[str, str]] = [
            tuple(line.split(')'))
            for line in f.read().splitlines()]  # type: ignore

        # moons_of_planet: dict[str, set[str]] = defaultdict(set)
        # for planet, moon in lines:
        #     moons_of_planet[planet].add(moon)
        graph = Graph()
        for planet, moon in lines:
            graph.insert_symmetric_edge(planet, moon, 1)
    
    print(graph.dijkstra('YOU')['SAN']-2)
    


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
