import functools
import itertools
import math
from tkinter.messagebox import RETRY
# import sympy
import numpy
import colorama


def test(a: int, b: int) -> None:
    if a == b:
        print(f'{colorama.Fore.GREEN}{a}{colorama.Fore.RESET}')
    else:
        print(f'{colorama.Fore.RED}{a}, {b}{colorama.Fore.RESET}')


def combinations_with_replacement(n: int, k: int) -> int:
    return math.comb(n+k-1, k)
    # math.factorial(n-1+k) / (math.factorial(n-1)*math.factorial(k))

# test(combinations_with_replacement(2, 1), 1)
# test(combinations_with_replacement(2, 2), 3)
# test(combinations_with_replacement(2, 3), 9)
# test(combinations_with_replacement(3, 1), 1)
# test(combinations_with_replacement(3, 2), 4)


def p11():
    a = 0
    b = 0
    c = 0
    d = 0
    for n in range(1000, 10000):
        a += n % 2 == 0
        b += n % 7 == 0
        c += n % 5 == 0 and n % 7 == 0
        d += n % 5 == 0 and n % 7 != 0
    print(a, b, c, d)
# p11()


def p13_oracle(size: int, types: int) -> int:
    assert size >= 0 and types >= 0
    bags = {
        tuple(sorted(bag))
        for bag in itertools.product(range(types), repeat=size)}
    return len(list(filter(
        lambda bag: all(bag.count(t) <= 2 for t in bag),
        bags)))


@functools.cache
def p13(size: int, types: int) -> int:
    assert size >= 0 and types >= 0
    if size <= 4 and types <= 4:
        return p13_oracle(size, types)

    if types == 0:
        return int(size == 0)

    if size <= 2:
        return p13_oracle(size, types)
        # return combinations_with_replacement(types, size)

    # if size == 0:
    #     return 1
    #     # return int(types == 0)
    # if size == 1:
    #     return types
    # if size == 2:
    #     # return math.comb(types, size)
    #     return types * (types-1) + types +

    return p13(size, types-1)+p13(size-1, types-1)+p13(size-2, types-1)


# test(p13(1, 1), 1)
# test(p13(1, 2), 2)
# test(p13(2, 1), 1)
# test(p13(2, 3), 9)
# print(p13(15, 22))
# print(p13_oracle(15, 22))


@functools.cache
def p19_a(cards_n: int, envelopes_n: int) -> int:
    assert cards_n >= 0 and envelopes_n >= 0
    if cards_n == 0:
        # all the cards have been used
        return 1
    # this base case doesn't get called but it's still correct
    if envelopes_n == 0:
        # all the cards must be used
        return int(cards_n == 0)
    if envelopes_n == 1:
        # put all the cards into the current envelope
        return int(cards_n != 0)

    # put cards_n-n cards into the current envelope
    return sum(math.comb(cards_n, cards_n-n) * p19_a(n, envelopes_n-1) for n in range(cards_n+1))


# test(p19_a(2, 1), 1)
# test(p19_a(2, 2), 4)
# test(p19_a(2, 3), 9)
# print(p19_a(28, 8))


@functools.cache
def p19_b(cards_n: int, envelopes_n: int) -> int:
    assert cards_n >= 0 and envelopes_n >= 0
    if cards_n == 0:
        # all the cards have been used
        return 1
    # this base case doesn't get called but it's still correct
    if envelopes_n == 0:
        # all the cards must be used
        return int(cards_n == 0)
    if envelopes_n == 1:
        # put all the cards into the current envelope
        return int(cards_n != 0)

    # put cards_n-n cards into the current envelope
    # l = list(p19_b(n, envelopes_n-1) for n in range(cards_n+1))
    # coefficients = list(numpy.polyfit(range(len(l)), l, 7))
    # print([0.0 if abs(c) < 0.0001 else c for c in coefficients])
    return sum(p19_b(n, envelopes_n-1) for n in range(cards_n+1))

# test(p19_b(2, 1), 1)
# test(p19_b(2, 2), 3)
# test(p19_b(2, 3), 6)
# print(p19_b(28, 8))

# (number of decr sorted lists of len 8 that sum to 28) * (permutations of those = 8!)
# (number of lists of len 8 that sum to 28)
# 1, card_n+1,


@functools.cache
def p19_c(cards_n: int, envelopes_n: int) -> int:
    assert cards_n >= 0 and envelopes_n >= 0
    if cards_n == 0:
        # all the cards have been used
        return envelopes_n == 0
    if envelopes_n == 0:
        return int(cards_n == 0)

    # put cards_n-n+1 cards into the current envelope
    return sum(p19_c(n-1, envelopes_n-1) for n in range(1, cards_n+1))


# test(p19_c(2, 1), 1)
# test(p19_c(2, 2), 1)
# test(p19_c(2, 3), 0)
# test(p19_c(3, 1), 1)
# test(p19_c(3, 2), 2)
# test(p19_c(3, 3), 1)
# print(p19_c(28, 8))


def latex2():
    done = set()
    pairs = list()
    for n in range(2, 32):
        for m in range(n+1, 32):
            if n in done:
                continue
            if m in done:
                continue
            if math.gcd(n, m) == 1:
                # print(f'({n}, {m}), ', end='')
                done.add(n)
                done.add(m)
                pairs.append((n, m))
    print(pairs)
    print(len(pairs))
# latex2()

def latex3i():
    s=0
    for word in itertools.product(range(5), repeat=5):
        word = list(word)
        if word == list(reversed(word)):
            s += 1
    print(s)
# latex3i()

def latex3ii():
    s=0
    for word in itertools.product(range(5), repeat=5):
        word = list(word)
        if word == list(reversed(word)) and all(word.count(c) <= 2 for c in word):
            s += 1
    print(s)
latex3ii()