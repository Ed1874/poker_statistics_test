from card import Card
from deck import Deck


class Table:
    def __init__(self):
        self.flop1: Card | None = None
        self.flop2: Card | None = None
        self.flop3: Card | None = None
        self.turn: Card | None = None
        self.river: Card | None = None

    def __str__(self):
        if isinstance(self.river, Card):
            return f'{self.flop1} {self.flop2} {self.flop3} {self.turn} {self.river}'
        elif isinstance(self.turn, Card):
            return f'{self.flop1} {self.flop2} {self.flop3} {self.turn}'
        elif isinstance(self.flop1, Card) and isinstance(self.flop2, Card) and isinstance(self.flop3, Card):
            return f'{self.flop1} {self.flop2} {self.flop3}'
        else:
            return ""

    def __repr__(self):
        if isinstance(self.river, Card):
            return f'{self.flop1} {self.flop2} {self.flop3} {self.turn} {self.river}'
        elif isinstance(self.turn, Card):
            return f'{self.flop1} {self.flop2} {self.flop3} {self.turn}'
        elif isinstance(self.flop1, Card) and isinstance(self.flop2, Card) and isinstance(self.flop3, Card):
            return f'{self.flop1} {self.flop2} {self.flop3}'
        else:
            return ""

    def get_cards(self):
        table = [self.flop1, self.flop2, self.flop3, self.turn, self.river]
        return [card.value + card.suit for card in table]
