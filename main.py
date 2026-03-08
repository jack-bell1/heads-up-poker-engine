from game_components.player import Player
from game_components.pokergame import PokerGame

# game statistics using counters
HANDS_PLAYED = 0
USER_WINS = 0
BOT_WINS = 0
FOLDS = 0
SHOWDOWNS = 0
USER_SHOWDOWN_WINS = 0
BOT_SHOWDOWN_WINS = 0
BIGGEST_POT_WON = 0



def print_stats(user_name: str, bot_name: str):
    '''Prints the overall game statistics.'''
    print("\n" + "=" * 50)
    print("GAME STATISTICS")
    print("=" * 50)
    print(f"Hands played: {HANDS_PLAYED}")
    print(f"{user_name} total wins: {USER_WINS}")
    print(f"{bot_name} total wins: {BOT_WINS}")
    print(f"Hands ended by fold: {FOLDS}")
    print(f"Showdowns reached: {SHOWDOWNS}")
    print(f"{user_name} showdown wins: {USER_SHOWDOWN_WINS}")
    print(f"{bot_name} showdown wins: {BOT_SHOWDOWN_WINS}")
    print(f"Biggest pot won: {BIGGEST_POT_WON}")
    print("=" * 50)




input('Welcome to Heads up Poker, press enter to continue...')
print('To begin I need to know your name!')

name = input('What is your name:\n> ')
opp_name = 'Randotron'

print(f'Hello {name}. You are going to start off playing as the SB (small blind)')
print(f'You will be playing against the mighty {opp_name}!')
input('Press enter to start the game...')
print("\n")
print('---\n')

p1 = Player(name, stack=100, is_user=True)
p2 = Player(opp_name, stack=100, is_user=False)

game = PokerGame([p1, p2])

# updating game stats
while p1.stack > 0 and p2.stack > 0:
    HANDS_PLAYED += 1

    winner, amount, end_type = game.play()

    if amount > BIGGEST_POT_WON:
        BIGGEST_POT_WON = amount

    if winner == p1:
        USER_WINS += 1
    elif winner == p2:
        BOT_WINS += 1

    if end_type == "fold":
        FOLDS += 1
    elif end_type == "showdown":
        SHOWDOWNS += 1
        if winner == p1:
            USER_SHOWDOWN_WINS += 1
        elif winner == p2:
            BOT_SHOWDOWN_WINS += 1

winner = p1 if p1.stack > 0 else p2
print(f"{winner.name} wins the match!")

print_stats(name, opp_name)