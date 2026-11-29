from __future__ import annotations
from collections import defaultdict
import os
import timeit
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

        planet_of_moon: dict[str, str] = dict()
        for planet, moon in lines:
            planet_of_moon[moon] = planet
    # print(moons_of_planet)

    # a transitive moon can be either a direct or indirect moon
    def count_orbits(moon: str) -> int:
        if moon == 'COM':
            return 0
        return 1 + count_orbits(planet_of_moon[moon])
        # if planet not in moons_of_planet:
        #     return 0
        # else:
        #     return len(moons_of_planet[planet]) + sum(map(count_orbits, moons_of_planet[planet]))

    print(sum(map(count_orbits, planet_of_moon)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
