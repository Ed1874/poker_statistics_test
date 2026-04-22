

class Card:
    def __init__(self, suit: str, value: str):
        self.suit: str = suit
        self.value: str = value

    def __str__(self):
        return self.suit + self.value

    def __repr__(self):
        return self.suit + self.value

    def __get__(self):
        return self.value + self.suit

