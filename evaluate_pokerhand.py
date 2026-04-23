import itertools
from collections import Counter

# Definieer de rang van pokerhanden
hand_ranks = {
    1: "High Card",
    2: "One Pair",
    3: "Two Pair",
    4: "Three of a Kind",
    5: "Straight",
    6: "Flush",
    7: "Full House",
    8: "Four of a Kind",
    9: "Straight Flush",
    10: "Royal Flush"
}

values = '23456789TJQKA'
low_values = 'A23456789TJQK'
suits = '\u2663\u2666\u2665\u2660'
value_map = {v: i for i, v in enumerate(values, start=2)}
low_value_map = {v_low: i_low for i_low, v_low in enumerate(low_values, start=1)}


def evaluate_hand(hand):
    """Evalueer een pokerhand en retourneer de handrang."""
    hand_values = [value_map[card.value] for card in hand]
    hand_suits = [card.suit for card in hand]
    hand_low_values = sorted(low_value_map[card.value] for card in hand)

    value_counts = Counter(hand_values)
    suit_counts = Counter(hand_suits)
    counts = list(value_counts.values())

    is_flush = any(count >= 5 for count in suit_counts.values())

    unique_values = set(hand_values)
    is_straight = False
    straight_high_card = 0

    if hand_low_values[:5] == [1, 2, 3, 4, 5]:
        is_straight = True
        straight_high_card = 5

    for start in range(2, 11):
        if {start, start + 1, start + 2, start + 3, start + 4}.issubset(unique_values):
            is_straight = True
            straight_high_card = start + 4

    if is_flush and is_straight:
        if straight_high_card == 14:  # Ace high
            return 10
        return 9

    if 4 in counts:
        return 8

    if 3 in counts and 2 in counts:
        return 7

    if is_flush:
        return 6

    if is_straight:
        return 5

    if 3 in counts:
        return 4

    if counts.count(2) >= 2:
        return 3

    if 2 in counts:
        return 2

    return 1


def best_hand(player_cards, community_cards):
    """Bepaal de beste pokerhand voor een speler gegeven zijn kaarten en de gemeenschapskaarten."""
    all_cards = sorted(player_cards + community_cards, reverse=True, key=lambda x: value_map[x.value])
    best = None
    best_rank = 0

    for comb in itertools.combinations(all_cards, 5):
        hand_type = evaluate_hand(comb)
        if hand_type > best_rank:
            best_rank = hand_type
            best = comb

    return best, best_rank


def evaluate_players_hands(players_hands, community_cards):
    """Evalueer de pokerhanden van alle spelers."""
    results = {}
    for player, hand in players_hands.items():
        best, hand_type = best_hand(hand, community_cards)
        results[player] = (hand_type, hand_ranks[hand_type], best)
    return results
