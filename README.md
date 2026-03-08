# Heads Up Poker in Python

A simple terminal-based **Heads Up Texas Hold’em Poker** game built in Python.  
This project was created for a Python game development assignment and focuses on core programming concepts such as functions, classes, input validation, error handling, and modular code design.

PERSONAL NOTE:
I wish to grow this in later versions to test different 'poker bots' in different poker scenarios, hence the reasoning behind building so much!
For example, I would love to test RL agents in this environment at some point, or try to uncover different playstyles using UL, or having a poker game containing the top frontier models. 
This project will allow me and perhaps others to create and test these ideas in the future. 



## Video Demos

[Link to the Video Demo of the game is here](https://www.loom.com/share/f66a8fff1e784821b5d9b951507c556f)

[Long Form code overview of how I built the game](https://www.loom.com/share/dc2c65f2c545444990ffe553b49249f7)

---

## Project Overview

In this game, one human player competes against a computer named 'Randotron' in a **1v1 poker match**.
Randotron is the first and most simple iteration in a potential long line of poker bots, its logic is very simple:
Every choice Randotron can make will be made completely at random. 

Each player starts with a chip stack, receives two private cards, and plays through the standard poker stages:

- Preflop
- Flop
- Turn
- River
- Showdown

The game continues until one player has all the chips.
If you are unfamiliar with Texas Hold'em rules then you can refer to the [Texas Hold'em Poker Rules Guide](https://bicyclecards.com/how-to-play/texas-holdem-poker).

---

## Features

- Terminal-based interactive gameplay
- Heads up poker format (2 players only)
- Small blind and big blind system
- Card dealing with a full 52-card deck
- Community cards:
  - Flop
  - Turn
  - River
- Betting actions:
  - Fold
  - Check
  - Call
  - Bet
  - Raise
- Hand evaluation at showdown
- Modular object-oriented code
- Input validation for player actions
- Error handling to prevent crashes
- Clear separation of game components into different files

---


## Limitations

- In this current version we can only accomodate 2 players only
- Betting is fixed to the blind size
- Raises are fixed to be 2x the original bet


## How to Run

1. Make sure Python 3 is installed.
2. Open the project folder in your terminal.
3. Run: python main.py

## Future Improvements

- Add support for more than 2 players
- Add better bot strategies
- Add game statistics tracking
- Allow custom bet sizing
- Add a GUI version
- Test reinforcement learning agents in the environment

## GITHUB LINK
[Link to my GitHub for external users](https://github.com/jack-bell1)

## Project Structure

```text
project_folder/
│
├── main.py
├── game_components/
│   ├── card.py
│   ├── deck.py
│   ├── dealer.py
│   ├── player.py
│   ├── pot.py
│   ├── hand_eval.py
│   └── pokergame.py
└── README.md



