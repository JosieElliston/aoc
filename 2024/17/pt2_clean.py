from __future__ import annotations
import timeit
start = timeit.default_timer()


target = [2, 4, 1, 3, 7, 5, 4, 0, 1, 3, 0, 3, 5, 5, 3, 0]


def octets_to_int(octets: tuple[int, ...]) -> int:
    ret = 0
    for octet in octets:
        assert 0 <= octet < 8
        ret *= 8
        ret += octet
    return ret


# decompilation of the program
def get_output(a: int) -> list[int]:
    out = list()
    while a != 0:
        b = (a % 8) ^ 3
        c = a >> b
        out.append((b ^ c ^ 3) % 8)
        a >>= 3
    return out


def main() -> None:
    possible_octets: set[tuple[int, ...]] = {tuple()}
    for _ in range(len(target)):
        assert len(possible_octets) > 0
        new_possible_octets: set[tuple[int, ...]] = set()
        for octets in possible_octets:
            for octet in range(8):
                new_octets: tuple[int, ...] = octets + (octet,)
                out: list[int] = get_output(octets_to_int(new_octets))
                suffix: list[int] = target[len(target)-len(out):]
                assert len(suffix) == len(out)
                if suffix == out:
                    new_possible_octets.add(new_octets)
        possible_octets = new_possible_octets
    # enure that the output ends correctly
    possible_octets = set(filter(
        lambda octets: get_output(octets_to_int(octets)) == target, possible_octets))
    print('possible_octets:', possible_octets)
    print('min:', min(map(octets_to_int, possible_octets)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
