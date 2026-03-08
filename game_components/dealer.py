from game_components.deck import Deck
from game_components.player import Player


class Dealer:
    def __init__(self):
        '''Initializes the dealer with an empty list of players, a new deck, and empty lists for community and burn cards.'''

        self.deck = Deck()
        self.community_cards = []
        self.burn_cards = []



    def reset_cards(self, players: list[Player]):
        '''Collects the cards and rebuilds the deck.'''

        collected_cards = []

        # collect remaining cards in the deck
        collected_cards.extend(self.deck.cards)

        # collect cards from the players
        for player in players:
            collected_cards.extend(player.hand)
            player.hand.clear()


        # collect community cards   
        collected_cards.extend(self.community_cards)

        # collect burn cards
        collected_cards.extend(self.burn_cards)

        if len(collected_cards) != 52:
            raise ValueError(f"Expected to collect 52 cards, but collected {len(collected_cards)} cards.")
        
        # rebuild the deck
        self.deck.cards = collected_cards

        # empty the community and burn cards
        self.community_cards = []
        self.burn_cards = []

        # shuffle the deck for the next round
        self.deck.shuffle()
    








    # DEALING CARDS

    def deal_to_players(self,players: list[Player]):
        '''Deals two cards to each player which has a stack.'''
        

        # only deal to players who have chips in their stack
        active_players = [p for p in players if p.stack > 0]

        # make sure we have at least 2 active players
        if len(active_players) < 2:
            raise ValueError("At least two players with chips are required to start a round.")
        
        
        # deal two cards to each active player
        for _ in range(2):
            for player in active_players:
                player.receive_card(self.deck.deal())



    def burn_card(self):
        '''Burns a card from the deck.'''
        self.burn_cards.append(self.deck.deal())


    def deal_flop(self):
            
        '''Deals the flop (first three community cards).'''
        # make sure there are 0 cards
        if len(self.community_cards) != 0:
            raise ValueError("Flop can only be dealt if there are no community cards.")

        # burn a card before dealing the flop
        self.burn_card()
        
        # deal the three community cards
        for _ in range(3):
            self.community_cards.append(self.deck.deal())



    def deal_street(self):
        '''Burns a card and deals a community card.'''
        self.burn_card()
        self.community_cards.append(self.deck.deal())
        