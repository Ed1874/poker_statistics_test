from deck import Deck
from community_cards import Table
from hand import Hand
from evaluate_pokerhand import evaluate_players_hands, evaluate_hand, hand_ranks


class PokerRound:
    def __init__(self, number_of_players=5, number_of_rounds=1):
        self.number_of_players = number_of_players
        if number_of_players > 22:
            self.number_of_players = 22
        self.number_of_rounds = number_of_rounds
        self.deck = Deck()
        self.player_cards = [Hand(i+1) for i in range(self.number_of_players)]
        self.community_cards = Table()
        self.round_winning_type = []

    def __str__(self):
        returned_string = ''
        for hand in self.player_cards:
            returned_string = returned_string + f'player {hand.number}: {hand.first_card} {hand.second_card}\n'
        return returned_string + f'{self.community_cards}'

    def deal_player_cards(self, number=1):
        for hand in self.player_cards:
            if number == 1:
                hand.first_card = self.deck.deal_card()
            if number == 2:
                hand.second_card = self.deck.deal_card()

    def burn_card(self):
        burn_card = self.deck.deal_card()

    def reset_game(self):
        self.deck.renew()
        self.player_cards = []
        self.round_winning_type = []

    def deal_flop(self):
        self.community_cards.flop1 = self.deck.deal_card()
        self.community_cards.flop2 = self.deck.deal_card()
        self.community_cards.flop3 = self.deck.deal_card()

    def deal_turn(self):
        self.community_cards.turn = self.deck.deal_card()

    def deal_river(self):
        self.community_cards.river = self.deck.deal_card()

    def get_player_hand_dict(self):
        return {f'Player {hand.number}': hand.get_hand_card_list() for hand in self.player_cards}

    def determine_winner(self, round_results: dict):
        """Evalueer de pokerhanden van alle spelers."""
        best_rank = 0

        for data in round_results:
            hand_type = evaluate_hand(data[1][1])
            if hand_type > best_rank:
                best_rank = hand_type
                winning_type = data[1][0]

        self.round_winning_type.append(hand_ranks[best_rank])

    def play(self):
        for _ in range(self.number_of_rounds):
            self.deal_player_cards()
            self.deal_player_cards(2)
            self.burn_card()
            self.deal_flop()
            self.burn_card()
            self.deal_turn()
            self.burn_card()
            self.deal_river()
            self.determine_winner(evaluate_players_hands(self.get_player_hand_dict(), self.community_cards.get_cards()).items())
            self.deck.renew()
        for hand in hand_ranks.values():
            print(f'{hand}: {self.round_winning_type.count(hand)/len(self.round_winning_type)}')
        self.reset_game()


