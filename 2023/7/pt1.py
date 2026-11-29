from __future__ import annotations
import os

card_types = ['A', 'K', 'Q', 'J', 'T', '9', '8', '7', '6', '5', '4', '3', '2']


class Line:
    def __init__(self, hand: str, bid: int) -> None:
        self.hand = hand
        self.bid = bid
    
    def __repr__(self) -> str:
        return str((self.hand, self.bid))
        
    def rank(self) -> int:
        # Five of a kind, where all five cards have the same label: AAAAA
        if len(set(self.hand)) == 1:
            return 7
        # freq = {
        #     card: self.hand.count(card)
        #     for card in self.hand
        # }
        freq = list(reversed(sorted(
            self.hand.count(card)
            for card in self.hand
        )))
        
        if len(set(self.hand)) == 2:
            # Four of a kind, where four cards have the same label and one card has a different label: AA8AA
            if freq[0] == 4:
                return 6
            # Full house, where three cards have the same label, and the remaining two cards share a different label: 23332
            if freq[0] == 3:
                return 5
        if len(set(self.hand)) == 3:
            # Three of a kind, where three cards have the same label, and the remaining two cards are each different from any other card in the hand: TTT98
            if freq[0] == 3:
                return 4
            # Two pair, where two cards share one label, two other cards share a second label, and the remaining card has a third label: 23432
            if freq[0] == 2:
                return 3
        # One pair, where two cards share one label, and the other three cards have a different label from the pair and each other: A23A4
        if len(set(self.hand)) == 4:
            return 2
        # High card, where all cards' labels are distinct: 23456
        if len(set(self.hand)) == 5:
            return 1
        assert False
    
    def __lt__(self, other: Line) -> bool:
        if self.rank() == other.rank():
            for s, o in zip(self.hand, other.hand):
                if card_types.index(s) == card_types.index(o):
                    continue
                return card_types.index(s) > card_types.index(o)
        return self.rank() < other.rank()

with open(os.path.dirname(__file__) + '/input.txt', 'r') as f:
# with open(os.path.dirname(__file__) + '/test.txt', 'r') as f:
    # lines: list[int] = [int(line) for line in f.readlines()]
    lines: list[Line] = list()
    for line in  f.read().splitlines():
        hand, bid_str = line.split()
        lines.append(Line(hand, int(bid_str)))

# print(f'lines: {lines}')


lines.sort()
lines = list(reversed(lines))
# print(reversed(lines))

print(sum(line.bid * (len(lines) - i) for i, line in enumerate(lines)))