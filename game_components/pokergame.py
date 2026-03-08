from game_components.player import Player
from game_components.dealer import Dealer
from game_components.pot import Pot
from game_components.hand_eval import HandEvaluator
import random


class PokerGame:
    def __init__(self, players: list[Player],small_blind: int = 1, big_blind: int = 2):

        if len(players) != 2:
            raise ValueError("PokerGame currently only supports 2 players.")
        
        # initialize game components
        self.players = players
        self.dealer = Dealer()
        self.pot = Pot()
        self.acted = set()
        self.hand_number = 0


        self.small_blind = small_blind
        self.big_blind = big_blind


        self.dealer_position = 0
        self.current_bet = 0
    

    def get_sb_pos(self):
        return self.dealer_position


    def get_bb_pos(self):
        return 1 - self.dealer_position


    def post_blinds(self):
        '''Posts the small blind and big blind bets.'''

        # find the small blind and big blind players
        sb_player = self.players[self.get_sb_pos()]
        bb_player = self.players[self.get_bb_pos()]

        # post the blinds
        sb_player.bet(self.small_blind)
        self.pot.add_to_pot(self.small_blind)

        bb_player.bet(self.big_blind)
        self.pot.add_to_pot(self.big_blind)

        self.current_bet = self.big_blind



        print(f"{sb_player.name} posts small blind: {self.small_blind}")
        print(f"{bb_player.name} posts big blind: {self.big_blind}")
        print(f"Pot is now {self.pot.total}")


    def deal_cards(self):
        '''Deals two cards to each player.'''
        order = [
            self.players[self.get_sb_pos()],
            self.players[self.get_bb_pos()]
        ]

        self.dealer.deal_to_players(order)


    def preflop_action_order(self):
        return [
            self.players[self.get_sb_pos()],
            self.players[self.get_bb_pos()]
        ]
    

    def postflop_action_order(self):
        return [
            self.players[self.get_bb_pos()],
            self.players[self.get_sb_pos()]
        ]


    def rotate_dealer(self):
        '''Rotates the dealer position for the next hand.'''
        self.dealer_position = 1 - self.dealer_position


    def start_new_hand(self):
        '''Starts a new hand by resetting the pot, betting, and dealing new cards.'''
        self.pot.reset_pot()
        self.current_bet = 0
        

        
        self.dealer.reset_cards(self.players)

        self.acted = set()

        for player in self.players:
            player.reset_player_state()

        
        
        self.post_blinds()
        self.deal_cards()




    def get_available_actions(self, player: Player):
        ''' Return a list of actions the player can take based on their current state and the game state. '''

        if player.folded or player.all_in:
            return []  # no actions available if player has folded or is all-in
        
        actions = []

        # if the player is facing a bet
        if player.current_bet < self.current_bet:
            actions.extend(['fold', 'call'])

            call_amount = self.current_bet - player.current_bet
            raise_amount = self.current_bet
            total_raise_needed = call_amount + raise_amount

            if total_raise_needed <= player.stack:
                actions.append('raise')
            elif player.stack > call_amount:
                actions.append('all-in')

            return actions
        
        # if no bet happened on this street
        if self.current_bet == 0:
            actions.append('check')

            bet_amount = 2 * self.big_blind
            if bet_amount <= player.stack:
                actions.append('bet')
            elif player.stack > 0:
                actions.append('all-in')

            return actions
         
        
        # if the player already matched the bet
        return ["check"]



    def get_player_action(self, player: Player):
        '''Gets the player's action based on available actions.'''
        actions = self.get_available_actions(player)


        if not actions:
            return None  

        if player.is_user:
            while True:
                
                print(f'Available actions: {actions}')
                
                action = input('Your move > ').strip().lower()

                if action in actions:
                    return action
                else:
                    print(f"Invalid action. Please choose from: {actions}")
            
        else:       
            return random.choice(actions)
        

    def handle_player_action(self, player: Player, action: str):
        '''Handles the player's action and updates the game state accordingly.'''
        
        old_bet = player.current_bet

        # if player folds we mark them as folded
        if action == "fold":
            player.fold()
            self.acted.add(player)
            print(f"{player.name} folds")
            self.pause()
        
        # if the action is check then we can pass
        elif action == "check":
            self.acted.add(player)
            print(f"{player.name} checks")
            self.pause()
            pass   
        

        # if the action is call, then we get the player to call, and add the contribution to the pot
        elif action == "call":
            player.call(self.current_bet)
            contribution = player.current_bet - old_bet
            self.pot.add_to_pot(contribution)
            self.acted.add(player)
            
            print(f"{player.name} calls {contribution}")
            print(f"Pot is now {self.pot.total}")
            self.pause()


        elif action == "raise":
            raise_amount = self.current_bet  # for now, im just making the raise amount double the current bet

            player.raise_bet(raise_amount, self.current_bet) # calling the raise method where we take the raise amount and the current bet on the table

            # get the contribution to the pot from the raise and add it to the pot
            contribution = player.current_bet - old_bet
            self.pot.add_to_pot(contribution)

            # update the current bet on the table
            self.current_bet = player.current_bet
            
            self.acted = {player}


            print(f"{player.name} raises to {self.current_bet}")
            print(f"Pot is now {self.pot.total}")
            self.pause()

        elif action == 'bet':
            bet_amount = 2 * self.big_blind  # for now, im just making the bet 2 * the big blind, and in another version I can look at selecting sizes based on pot size or user inputs


            # making the bet
            player.bet(bet_amount)

            # get the contribution to the pot from the bet and add it to the pot
            contribution = player.current_bet - old_bet
            self.pot.add_to_pot(contribution)

            # update the current bet on the table
            self.current_bet = player.current_bet

            self.acted = {player}
            print(f"{player.name} bets {bet_amount}")
            print(f"Pot is now {self.pot.total}")
            self.pause()

        else:
            raise ValueError(f"Unknown action: {action}")


    def betting_round_stop(self):
        '''Checks if the betting round should stop based on conditions. The betting round should stop if:'''

        # players which are still in the hand
        active = [p for p in self.players if not p.folded]
        # players who can act 
        active_not_all_in = [p for p in active if not p.all_in]

        # condition that checks if there is only one active player left
        # we need to stop here because one player left means the player wins the pot
        if len(active) == 1:
            return  True
        
        # condition checking if there is no one left to act
        # if there is no one left to act then we dont want to continue the betting round
        if len(active_not_all_in) == 0:
            return True

        # condition checking if all active players have matched the current bet
        # if all active players have matched the current bet, then we can move on, we cant allow raises after a call for example
        bets_matched = all(p.current_bet == self.current_bet for p in active_not_all_in)
        everyone_acted = all(p in self.acted for p in active_not_all_in)
        
        return bets_matched and everyone_acted


    def betting_round(self):
        '''Conducts a betting round.'''

        if len(self.dealer.community_cards) < 3:
            order = self.preflop_action_order()
        else:
            order = self.postflop_action_order()

        while True:
            for player in order:

                if self.betting_round_stop():
                    print("\nBetting round complete.")
                    print(f"Board: {self.dealer.community_cards}")
                    print(f"Pot: {self.pot.total}")
                    for p in self.players:
                        print(f"{p.name} | Stack: {p.stack} | Bet: {p.current_bet} | Folded: {p.folded}")
                    self.pause()
                    return

                if player.folded or player.all_in:
                    continue

                self.print_prompt_header(player)
                action = self.get_player_action(player)

                if action is None:
                    continue

                self.handle_player_action(player, action)

                if self.betting_round_stop():
                    print("\nBetting round complete.")
                    print(f"Board: {self.dealer.community_cards}")
                    print(f"Pot: {self.pot.total}")
                    for p in self.players:
                        print(f"{p.name} | Stack: {p.stack} | Bet: {p.current_bet} | Folded: {p.folded}")
                    self.pause()
                    return



    def showdown(self):
        active = [p for p in self.players if not p.folded]


        if len(active) != 2:
            raise ValueError('Showdown Requires exactly 2 active players in heads up')
        
        p1,p2 = active
        board = self.dealer.community_cards


        p1_eval = HandEvaluator(p1.hand + board)
        p2_eval = HandEvaluator(p2.hand + board)

        p1_score = p1_eval.evaluate()
        p2_score = p2_eval.evaluate()

        print("\n--- SHOWDOWN ---")
        print(f"Board: {board}")
        print(f"Pot: {self.pot.total}")
        input('Press Enter to show the hands')

        print(f'{p1.name} has: {p1.hand} with {p1_eval.hand_name(p1_score)}')
        print(f'{p2.name} has: {p2.hand} with {p2_eval.hand_name(p2_score)}')

        if p1_score > p2_score:
            winner = p1
            amount = self.award_pot(winner)
            print(f'{winner.name} wins the pot of {amount} at showdown')
            self.pause()
            return winner, amount
        

        elif p1_score < p2_score:
            winner = p2
            amount = self.award_pot(winner)
            print(f'{winner.name} wins the pot of {amount} at showdown')
            self.pause()
            return winner, amount
        else:
            total = self.pot.total

            split_amount = total// len(active)

            p1.stack += split_amount
            p2.stack += split_amount
            self.pot.reset_pot()

            print(f'Showdown Tie. Pot of {total} is split')
            self.pause()
            return None, split_amount, 'showdown'
                




### make play



    def reset_betting(self):
        ''' resets the betting for a new street.'''
        self.current_bet = 0
        self.acted = set()
        for player in self.players:
            player.current_bet = 0


    def hand_is_over(self):
        '''Checks if the hand is over. This is the same logic as the showdown condition. 
        The hand is over if:'''

        # there is only one active player left, meaning everyone else folded.
        active = [p for p in self.players if not p.folded]
        return len(active) == 1
    

    def get_last_active_player(self):
        '''Returns the last active player in the hand. This is used to determine the winner if everyone else folds.'''
        active = [p for p in self.players if not p.folded]
        if len(active) == 1:
            return active[0]
        else:
            raise ValueError("There is more than one active player, cannot determine last active player.")
    

    def award_pot(self, winner: Player):
        '''Awards the pot to the winner.'''
        
        amount = self.pot.total
        winner.stack += amount
        
        
        self.pot.reset_pot()
        return amount
    

    def early_pot_award(self):
        '''Awards the pot to the last active player if everyone else folds.'''
        winner = self.get_last_active_player()
        amount = self.award_pot(winner)
        return winner, amount


    def play(self):
        '''Play a round of poker'''

        self.hand_number += 1

        # start a new hand
        self.start_new_hand()

                
        print("\n" + "=" * 50)
        print(f"HAND #{self.hand_number}")

        print(f"Dealer: {self.players[self.dealer_position].name}")

        for p in self.players:
            if p.is_user:
                print(f"{p.name} | Stack: {p.stack} | Hand: {p.hand}")
            else:
                print(f"{p.name} | Stack: {p.stack} | Hand: [??, ??]")

        print("=" * 50)
        self.pause()



        # preflop 
        self.betting_round()
        if self.hand_is_over():
            winner, amount = self.early_pot_award()
            print(f"{winner.name} wins the pot of {amount}")
            self.rotate_dealer()
            return winner, amount, 'fold'
        
        # flop
        self.reset_betting()
        self.dealer.deal_flop()
    
        print(f"Flop: {self.dealer.community_cards}")
        self.pause()
        
        self.betting_round()
        if self.hand_is_over():
            winner, amount = self.early_pot_award()
            print(f"{winner.name} wins the pot of {amount}")
            self.rotate_dealer()
            return winner, amount, 'fold'

        

        # turn + river
        for _ in range(2):
            self.reset_betting()
            self.dealer.deal_street()
            
            street_name = "Turn" if len(self.dealer.community_cards) == 4 else "River"
            print(f"{street_name}: {self.dealer.community_cards}")
            self.pause()
            
            
            self.betting_round()
            if self.hand_is_over():
                winner, amount = self.early_pot_award()
                print(f"{winner.name} wins the pot of {amount}")
                self.pause()
                self.rotate_dealer()
                return winner, amount, 'fold'
            
        
        # showdown
        winner, amount = self.showdown()
        self.rotate_dealer()
        return winner, amount, 'showdown'
        


    #UX
    def print_prompt_header(self, player):
        ''' Helper function used to improve UX by showing the game state'''
        to_call = max(0, self.current_bet - player.current_bet)
        street = ("PREFLOP" if len(self.dealer.community_cards) == 0 else
                "FLOP" if len(self.dealer.community_cards) == 3 else
                "TURN" if len(self.dealer.community_cards) == 4 else
                "RIVER")
        print(f"\n=== {street} ===")
        print(f"Board: {self.dealer.community_cards} | Pot: {self.pot.total} | To call: {to_call}")
        if player.is_user:
            print(f"Your hand: {player.hand} | Stack: {player.stack} | You put in: {player.current_bet}")
        else:
            print(f"{player.name} | Stack: {player.stack} | Put in: {player.current_bet}")


    # pause for users only
    def pause(self, message="Press Enter to continue..."):
        ''' gets user to press enter to allow them to follow easier'''
        if any(p.is_user for p in self.players):    
            input(f"\n{message}")