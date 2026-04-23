from random import shuffle
from card import Card


values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K']
suits = ['\u2663', '\u2665', '\u2666', '\u2660']


class Deck:
    def __init__(self):
        self.cards: list[Card] = [Card(suit, value) for value in values for suit in suits]
        self.remaining_cards: list[Card] = self.cards.copy()
        shuffle(self.remaining_cards)

    def deal_card(self):
        return self.remaining_cards.pop()

    def renew(self):
        self.remaining_cards = self.cards.copy()
        shuffle(self.remaining_cards)
