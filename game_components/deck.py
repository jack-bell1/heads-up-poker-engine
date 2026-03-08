import random
from game_components.card import Card

class Deck:
    def __init__(self):
        '''Initializes a standard 52-card deck.'''
        suits = ["♠","♥","♦","♣"]
        ranks = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
        self.cards = [Card(r,s) for s in suits for r in ranks]
        
        # shuffle the deck when it's created
        random.shuffle(self.cards)
        
    def shuffle(self):
        '''Shuffles the deck.'''
        random.shuffle(self.cards)

    def deal(self):
        '''Deals a card from the deck.'''
        
        # check if there are cards left in the deck
        if not self.cards:
            raise ValueError("No more cards in the deck.")
        
        return self.cards.pop()
    
