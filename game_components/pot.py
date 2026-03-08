

class Pot:
    def __init__(self):
        
        self.total = 0

    
    def add_to_pot(self, amount: int):
        '''Adds a specified amount to the pot.'''
        if amount < 0:
            raise ValueError("Amount to add to pot must be non-negative.")
        
        self.total += amount


    def reset_pot(self):
        '''Resets the pot for a new round.'''
        self.total = 0