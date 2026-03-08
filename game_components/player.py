
from game_components.card import Card


class Player:
    def __init__(self, name: str, stack: int = 100, is_user: bool = False):
        '''Initializes a player with a name, an empty hand, and a stack of chips.'''
        self.name = name
        self.hand = []
        self.stack = stack
        self.current_bet = 0
        self.folded = False
        self.all_in = False
        self.is_user = is_user


    def receive_card(self, card: Card):
        '''Adds a card to the player's hand.'''
        self.hand.append(card)

   

    def bet(self, amount: int):
        ''' Handles a player's bet.'''

        ### checks the bet is valid

        self.standard_checks()

        if amount <= 0:
            raise ValueError("Bet amount must be greater than zero.")
        if amount > self.stack:
            raise ValueError(f"{self.name} does not have enough chips to bet {amount}.")
        
    
        
        ## If the player is betting all their chips, mark them as all-in
        if amount == self.stack:
            self.all_in = True

        self.stack -= amount
        self.current_bet += amount


    def fold(self):
        '''Change player state to folded.'''
        self.folded = True


    def call(self, table_bet: int):
        '''Handles a player's call.'''
        
        
        # calculate the call amount and check if the player has enough chips to call
        call_amount = table_bet - self.current_bet

        if call_amount <= 0:
            raise ValueError(f"{self.name} has already matched the current bet.")

        
        if call_amount >= self.stack:
            call_amount = self.stack
        
        self.bet(call_amount)


    def raise_bet(self, raise_amount: int, table_bet: int):
        '''Player makes a raise.'''

        # make sure raise is possible
        self.standard_checks()
        if raise_amount <= 0:
            raise ValueError("Raise amount must be greater than zero.")
        
        
        # calculate the total amount needed to call and raise, and check if the player has enough chips
        call_amount = table_bet - self.current_bet
        total_amount = call_amount + raise_amount

        if total_amount > self.stack:
            raise ValueError(f"{self.name} does not have enough chips to raise by {raise_amount}.")
        
        # apply the raise
        self.bet(total_amount)


    def reset_player_state(self):
        '''Resets the player's state for a new round.'''
        self.hand = []
        self.current_bet = 0
        self.folded = False
        self.all_in = False

    def standard_checks(self):
        '''Performs standard checks for player actions.'''
        # make sure the player can check
        if self.folded:
            raise ValueError(f"{self.name} has already folded.")
        if self.all_in:
            raise ValueError(f"{self.name} is already all-in.")