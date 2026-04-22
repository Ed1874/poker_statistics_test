from random import choice
from card import Card


values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', 'T', 'J', 'Q', 'K']
suits = ['\u2663', '\u2665', '\u2666', '\u2660']


class Deck:
    def __init__(self):
        self.cards: list[Card] = [Card(suit, value) for value in values for suit in suits]
        self.remaining_cards: list[Card] = self.cards.copy()

    def deal_card(self):
        card = choice(self.remaining_cards)
        dealt_card = self.remaining_cards.pop(self.remaining_cards.index(card))
        return dealt_card

    def renew(self):
        self.remaining_cards = self.cards.copy()
