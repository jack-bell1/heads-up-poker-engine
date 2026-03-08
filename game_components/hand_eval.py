
from game_components.card import Card
from collections import Counter
import itertools


class HandEvaluator:

    # use ranking of the hand to assign the name for better ux
    HAND_NAMES = {
    8: "Straight Flush",
    7: "Four of a Kind",
    6: "Full House",
    5: "Flush",
    4: "Straight",
    3: "Three of a Kind",
    2: "Two Pair",
    1: "Pair",
    0: "High Card"
    }
     

    def __init__(self, cards : list[Card]):

        self.rank_values = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
        '8': 8, '9': 9, '10': 10, 'J': 11, 'Q': 12,
        'K': 13, 'A': 14}

        if len(cards) != 7:
            raise ValueError('7 Cards needed to evaluate hand')
    
        self.cards = cards


    def evaluate(self):
        ''' Evaluates hand'''
        best = None

        for combo in itertools.combinations(self.cards,5):
            score = self.score_five_card_hand(combo)

            if best is None or score > best:
                best = score

        return best
    
    def score_five_card_hand(self, cards):
        ranks = sorted([self.rank_values[c.rank] for c in cards], reverse=True)
        suits = [c.suit for c in cards]
        counts = Counter(ranks)


        is_flush = len(set(suits)) == 1
        is_straight, straight_high = self.is_straight(ranks)


        # straight flush
        if is_flush and is_straight:
            return (8, straight_high)
        

        # frequency patterns
        count_values = sorted(counts.values(),reverse=True)

        # four of a kind
        if count_values == [4,1]:
            four = max(rank for rank,cnt in counts.items() if cnt ==4)
            kicker = max(rank for rank,cnt in counts.items() if cnt ==1)
            return (7, four, kicker)


        # full house
        if count_values == [3,2]:
            trips = max(rank for rank,cnt in counts.items() if cnt ==3)
            pair = max(rank for rank,cnt in counts.items() if cnt ==2)
            return (6, trips, pair)
        

        # flush
        if is_flush:
            return (5,*ranks)

        # straight        
        if is_straight:
            return (4, straight_high)

        # 3 of a kind

        if count_values == [3,1,1]:
            trips = max(rank for rank,cnt in counts.items() if cnt ==3)
            kickers = sorted((rank for rank,cnt in counts.items() if cnt ==1), reverse=True)
            return (3,trips, *kickers)
        
        # 2 pair
        if count_values == [2,2,1]:
            pairs = sorted((rank for rank,cnt in counts.items() if cnt ==2), reverse=True)
            kicker = max(rank for rank,cnt in counts.items() if cnt ==1)
            return (2, *pairs, kicker)
        
        # pair
        if count_values == [2,1,1,1]:
            pair = max(rank for rank,cnt in counts.items() if cnt ==2)
            kickers = sorted((rank for rank,cnt in counts.items() if cnt ==1),reverse=True)
            return (1, pair, *kickers)
        
        # high card
        return (0, *ranks)

    def is_straight(self, ranks):
        ''' Checks if a hand has a straight'''
        unique = sorted(set(ranks), reverse=True)

        # wheel straight
        if set([14,5,4,3,2]).issubset(set(unique)):
            return True, 5

        for i in range(len(unique) - 4):
            window = unique[i:i+5]
            if window[0] - window[4] == 4 and len(window) == 5:
                return True, window[0] 


        return False, None           
    

   
    
    def hand_name(self,score):
        ''' Gets the name of the hand name based on the score'''
        return self.HAND_NAMES[score[0]]



