from card import Card


class Hand:
    def __init__(self, number):
        self.number: int = number
        self.first_card: Card | None = None
        self.second_card: Card | None = None
        self.rank: int = 0

    def __str__(self):
        return f'{self.first_card} {self.second_card}'

    def get_hand_card_list(self):
        return [card.value + card.suit for card in [self.first_card, self.second_card]]
