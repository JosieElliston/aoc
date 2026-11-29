from __future__ import annotations
import collections
import functools
import itertools
import os

# its kinda slow, like .2s

card_types = ['A', 'K', 'Q', 'T', '9', '8', '7', '6', '5', '4', '3', '2', 'J']


class Line:
    def __init__(self, hand: str, bid: int) -> None:
        self.hand = hand
        self.bid = bid

    def __repr__(self) -> str:
        return str((self.hand, self.bid))

    @functools.cache
    @staticmethod
    def _rank(hand: str) -> int:
        if 'J' in hand:
            line_ranks: list[int] = list()
            i = hand.index('J')
            for card in card_types[:-1]:
                line_ranks.append(
                    Line._rank(
                        hand[:i] + card + hand[i+1:]
                    )
                )
            return max(line_ranks)

        num_kinds = len(set(hand))
        # Five of a kind, where all five cards have the same label: AAAAA
        if num_kinds == 1:
            return 7

        freq = sorted(
            (hand.count(card)
             for card in hand),
            reverse=True
        )
        # freq = sorted(
        #     collections.Counter(hand).values(),
        #     reverse=True
        # )

        if num_kinds == 2:
            # Four of a kind, where four cards have the same label and one card has a different label: AA8AA
            if freq[0] == 4:
                return 6
            # Full house, where three cards have the same label, and the remaining two cards share a different label: 23332
            if freq[0] == 3:
                return 5
        if num_kinds == 3:
            # Three of a kind, where three cards have the same label, and the remaining two cards are each different from any other card in the hand: TTT98
            if freq[0] == 3:
                return 4
            # Two pair, where two cards share one label, two other cards share a second label, and the remaining card has a third label: 23432
            if freq[0] == 2:
                return 3
        # One pair, where two cards share one label, and the other three cards have a different label from the pair and each other: A23A4
        if num_kinds == 4:
            return 2
        # High card, where all cards' labels are distinct: 23456
        if num_kinds == 5:
            return 1
        assert False

    def __lt__(self, other: Line) -> bool:
        if Line._rank(self.hand) == Line._rank(other.hand):
            for s, o in zip(self.hand, other.hand):
                if card_types.index(s) == card_types.index(o):
                    continue
                return card_types.index(s) > card_types.index(o)
        return Line._rank(self.hand) < Line._rank(other.hand)


with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
    # with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines: list[Line] = list()
    for line in f.read().splitlines():
        hand, bid_str = line.split()
        lines.append(Line(hand, int(bid_str)))


lines.sort(reverse=True)
print(lines)
print(sum(line.bid * (len(lines) - i) for i, line in enumerate(lines)))