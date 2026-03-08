class Card:
    def __init__(self, rank: str, suit: str):
        '''Initializes a card with a rank and suit.'''
        self.rank = rank
        self.suit = suit

    def __str__(self):
        '''Returns a string representation of the card.'''
        return f"{self.rank}{self.suit}"
    
    def __repr__(self):
        '''Returns a detailed string representation of the card.'''
        return f"{self.rank}{self.suit}"