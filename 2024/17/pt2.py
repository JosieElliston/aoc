from __future__ import annotations
import functools
import itertools
import os
import timeit
start = timeit.default_timer()


def print_lines(lines) -> None:
    print('\n'.join(''.join(str(c) for c in line) for line in lines))


target_list = [2, 4, 1, 3, 7, 5, 4, 0, 1, 3, 0, 3, 5, 5, 3, 0]
# target = [0, 3, 5, 4, 3, 0]
# target_tuple = tuple(target_list)

# def run_bool(a: int) -> bool:
#     out_i = 0
#     while a != 0:
#         b = a % 8
#         b = b ^ 3
#         c = a // 2**b
#         b = b ^ c
#         b = b ^ 3
#         a = a // 2**3
#         if out_i >= len(target) or target[out_i] != b % 8:
#             return False
#         out_i += 1
#     return out_i == len(target)


def run_list(a: int) -> list[int]:
    out = list()
    while a != 0:
        b = a % 8
        b = b ^ 3
        c = a // 2**b
        b = b ^ c
        b = b ^ 3
        a = a // 2**3
        out.append(b % 8)
    return out


# @functools.cache
# def f_oracle(a: int) -> tuple[int, ...]:
#     if a == 0:
#         return tuple()
#     b = a % 8
#     b = b ^ 3
#     c = a // 2**b
#     b = b ^ c
#     b = b ^ 3
#     a = a // 2**3
#     return (b % 8,) + f_oracle(a)


# @functools.cache
# def f(a: int) -> tuple[int, ...]:
#     if a == 0:
#         return tuple()
#     b = (a % 8) ^ 3
#     c = a >> b
#     b = b ^ c ^ 3
#     a = a >> 3
#     return (b % 8,) + f_oracle(a)

def octets_to_int(octets: tuple[int, ...]) -> int:
    ret = 0
    for octet in octets:
        ret *= 8
        ret += octet
    return ret


# def f(a_octets: tuple[int, ...], b: int, c: int) -> tuple[int, ...]:
#     a = octets_to_int(a_octets)
#     if a == 0:
#         return tuple()
#     b = a % 8
#     b = b ^ 3
#     c = a // 2**b
#     b = b ^ c
#     b = b ^ 3
#     a = a // 2**3
#     assert octets_to_int(a_octets[:-1]) == a
#     return (b % 8,) + f(a_octets[:-1], b, c)

def could_these_be_the_msb_of_a(bits: int) -> bool:
    p = 8
    # easing = 1
    easing = 3
    for lsb in range(2**p):
        a = (bits << p) + lsb
        out = run_list(a)
        suffix = target_list[len(target_list)-len(out):]
        assert len(suffix) == len(out)

        if suffix[easing:] == out[easing:]:
            return True
    return False


def main() -> None:
    # print(run_list(0))
    # print(run_list(3))

    # for octets in itertools.product(range(8), repeat=3):
    #     print(f(octets, 0, 0))
    #     print(tuple(run_list(octets_to_int(octets))))
    #     assert f(octets, 0, 0) == tuple(run_list(octets_to_int(octets)))
    # return

    # for msb in range(100, 110):
    #     print()
    #     for pow in range(4):
    #         a = msb * 8**pow
    #         print(a, run_list(a))
    # return

    # for msb in range(100):
    #     print()
    #     for lsb in range(8):
    #         a = msb * 8 + lsb
    #         print(a, run_list(a))
    # return

    # pow = 2
    # for a in range(8**pow):
    #     # a = a*8
    #     print(a, run_list(a))
    #     if 2 in run_list(a):
    #         print('2 in run_list(a)')
    #     # if run_list(a) == target_list[len(target_tuple)-pow:]:
    #     #     print(a)
    #     #     print(run_list(a))
    #     # if run_list(a) == target_list[:pow]:
    #     #     print(a)
    #     #     print(run_list(a))
    # return

    # working_bits = set()
    # # possible_bits = set(filter(could_these_be_the_msb_of_a, [0, 1]))
    # possible_bits = {1}
    # while len(possible_bits) > 0:
    #     print('possible_bits:', possible_bits)
    #     print('len(possible_bits):', len(possible_bits))
    #     new_possible_bits = set()
    #     for bits in possible_bits:
    #         if run_list(bits) == target_list:
    #             working_bits.add(bits)
    #         for new_bit in [0, 1]:
    #             new_bits: int = (bits<<1) + new_bit
    #             if could_these_be_the_msb_of_a(new_bits):
    #                 new_possible_bits.add(new_bits)
    #     possible_bits = new_possible_bits
    # print(working_bits)
    # print(min(working_bits))

    easing = 1
    possible_a_octets: set[tuple[int, ...]] = {tuple()}
    for out_len in range(1, len(target_list)+1):
        print()
        print()
        print('possible_a_octets:', possible_a_octets)
        assert len(possible_a_octets) > 0
        suffix: list[int] = target_list[len(target_list)-out_len:]
        assert len(suffix) == out_len
        new_possible_a_octets: set[tuple[int, ...]] = set()
        for a_octets in possible_a_octets:
            # TODO: ensure it is the case that one new output digit is correct, and that the previous output digits are correct
            for a_octet in range(8):
                # new_octets: tuple[int, ...] = (a_octet,) + a_octets
                new_octets: tuple[int, ...] = a_octets + (a_octet,)
                out = run_list(octets_to_int(new_octets))
                # assert len(out) == out_len or octets_to_int(new_octets) == 0
                # if suffix == out:
                if suffix[easing:] == out[easing:]:
                    # a_octets = new_octets
                    print('working octet:', new_octets)
                    new_possible_a_octets.add(new_octets)
        possible_a_octets = new_possible_a_octets
    # enure that the output ends correctly
    possible_a_octets = set(filter(
        lambda a_octets: run_list(octets_to_int(a_octets)) == target_list, possible_a_octets))
    print('possible_a_octets:', possible_a_octets)
    print('min:', min(map(octets_to_int, possible_a_octets)))


if __name__ == '__main__':
    main()

end = timeit.default_timer()
print('time:', end-start)
