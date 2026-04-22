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
    """Evalueer een pokerhand en retourneer de handrang en de kaarten."""
    # Haal waarden en kleuren uit de hand
    hand_values = [value_map[card[0]] for card in hand]
    hand_suits = [card[1] for card in hand]
    hand_low_values = [low_value_map[card[0]] for card in hand]

    value_counts = Counter(hand_values)
    suit_counts = Counter(hand_suits)

    # Controleer op Flush
    is_flush = any(count >= 5 for count in suit_counts.values())

    # Controleer op Straight
    sorted_values = sorted(hand_values)
    is_straight = False
    if hand_low_values[:5] == [1, 2, 3, 4, 5]:
        is_straight = True
        straight_high_card = 5
    for i in sorted_values[:-4]:
        if all([i + 1 in sorted_values, i + 2 in sorted_values, i + 3 in sorted_values, i + 4 in sorted_values]):
            is_straight = True
            straight_high_card = sorted_values[sorted_values.index(i) + 4]
            break

    if is_flush and is_straight:
        # Controleer op Straight Flush
        if straight_high_card == 14:  # Ace high
            return 10
        else:
            return 9

    # Controleer op Four of a Kind
    if 4 in value_counts.values():
        return 8

    # Controleer op Full House
    if 3 in value_counts.values() and 2 in value_counts.values():
        return 7

    if is_flush:
        return 6

    if is_straight:
        return 5

    # Controleer op Three of a Kind
    if 3 in value_counts.values():
        return 4

    # Controleer op Two Pair
    if list(value_counts.values()).count(2) >= 2:
        return 3

    # Controleer op One Pair
    if 2 in value_counts.values():
        return 2

    # Anders, High Card
    return 1


def best_hand(player_cards, community_cards):
    """Bepaal de beste pokerhand voor een speler gegeven zijn kaarten en de gemeenschapskaarten."""
    all_cards = sorted(player_cards + community_cards, reverse=True, key=lambda x: values.index(x[0]))
    all_combinations = list(itertools.combinations(all_cards, 5))
    best = None
    best_rank = 0

    for comb in all_combinations:
        hand_type = evaluate_hand(comb)
        if hand_type > best_rank:
            best_rank = hand_type
            best = comb

    return best


def evaluate_players_hands(players_hands, community_cards):
    """Evalueer de pokerhanden van alle spelers."""
    results = {}
    for player, hand in players_hands.items():
        best = best_hand(hand, community_cards)
        hand_type = evaluate_hand(best)
        results[player] = (hand_ranks[hand_type], best)
    return results
