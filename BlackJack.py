import random

class Deck:
    def __init__(self, num_decks=1):
        self.cards = []
        for _ in range(num_decks):
            for i in range(1, 10):
                self.cards.extend([i] * 4)
            self.cards.extend([10] * 16)
        random.shuffle(self.cards)
    
    def draw(self):
        if not self.cards:
            raise ValueError("No more cards!")
        return self.cards.pop()

def calculate_score(hand):
    score = sum(hand)
    if 1 in hand and score + 10 <= 21:
        score += 10
    return score

def is_blackjack(hand):

    return len(hand) == 2 and calculate_score(hand) == 21

def is_bust(hand):

    return calculate_score(hand) > 21

def five_card_charlie(hand):

    return len(hand) >= 5 and calculate_score(hand) <= 21

def can_split(hand):

    if len(hand) != 2:
        return False
    return hand[0] == hand[1]
