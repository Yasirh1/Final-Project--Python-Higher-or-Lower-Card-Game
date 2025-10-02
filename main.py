import random

# ----- globals the whole program shares -----
deck = {}          # suit -> list of remaining values
suits = []         # active suits (empties get removed)
P_SCORE = 0        # player total cards won
D_SCORE = 0        # dealer total cards won
DISCARDED = 0      # tie pile (nobody gets these)
ROUNDS_WON = 0     # counts only non-tie rounds (cap at 25)

# value ladder (top to bottom). we’ll map these to ints to compare
RANK_ORDER = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
RANK_MAP = {v:i for i, v in enumerate(RANK_ORDER)}  # small number == weaker card


"""
@params  = none
@return  = None

Creates a full deck of 52 cards split by suit, and shuffles values
*inside* each suit. Suits list is also tracked globally so we can
remove a suit when it runs out of cards.
"""
def createDeck():
    global deck
    global suits
    deck = dict()
    suits = ['Clubs','Diamonds','Hearts','Spades']
    # shuffle inside each suit (keeps it simple)
    for item in suits:
        baseList = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
        random.shuffle(baseList)
        deck[item] = baseList  # suits point to their shuffled values


## This function determines which of the 2 cards is the winner for the round
## simple compare using our RANK_MAP, higher rank wins both cards
"""
@params  = (p_val:str, p_suit:str, d_val:str, d_suit:str)
@return  = 'player' | 'dealer' | 'tie'

Compares the pulled cards and decides who wins this round. If same value,
it’s a tie and both cards are discarded (also, ties don’t count as a round).
"""
def determineWinner(p_val, p_suit, d_val, d_suit):
    print(f"  you pulled: {p_val} of {p_suit}")
    print(f"  dealer pulled: {d_val} of {d_suit}")
    pv = RANK_MAP[p_val]
    dv = RANK_MAP[d_val]
    if pv > dv:   # remember our map uses low = weak, high idx = strong
        print("  -> you win this pull, you take both cards.\n")
        return 'player'
    elif dv > pv:
        print("  -> dealer wins this pull, they take both cards.\n")
        return 'dealer'
    else:
        print("  -> tie, both cards get tossed. no round counted.\n")
        return 'tie'


# describe what this function does in relation to the overall program.
# it pulls a valid random card from the remaining deck and removes it.
"""
@params  = none
@return  = (value:str, suit:str)

Randomly chooses a suit and a value from that suit, removes it from the
deck so it can’t be drawn again, and returns the card.
"""
def pullCard():
    cardSuit = random.choice(suits)
    cardValue = random.choice(deck[cardSuit])
    removeCardAndSuit(cardValue, cardSuit)
    return cardValue, cardSuit


# helper that actually pops the chosen card + drops the suit if it’s empty now
"""
@params  = value:str, suit:str
@return  = None

Removes the chosen card from the suit list. If the suit becomes empty,
delete the suit from the deck and from the suits list (so we don’t try
to pull from it later).
"""
def removeCardAndSuit(value, suit):
    index = deck[suit].index(value)
    deck[suit].pop(index)
    if len(deck[suit]) == 0:
        del deck[suit]
        badSuit = suits.index(suit)
        suits.pop(badSuit)

import random

# ----- globals -----
deck = {}          # suit -> list of remaining values
suits = []         # active suits
P_SCORE = 0        # player cards won
D_SCORE = 0        # dealer cards won
DISCARDED = 0      # tie pile
ROUNDS_WON = 0     # only non-tie rounds count

# rank ladder (low to high)
RANK_ORDER = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
RANK_MAP = {v:i for i, v in enumerate(RANK_ORDER)}  # index means strength


"""
@params  = none
@return  = None

Creates a full deck of 52 cards split by suit, and shuffles values
*inside* each suit.
"""
def createDeck():
    global deck, suits
    deck = {}
    suits = ['Clubs','Diamonds','Hearts','Spades']
    for s in suits:
        baseList = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
        random.shuffle(baseList)
        deck[s] = baseList


"""
@params  = (p_val, p_suit, d_val, d_suit)
@return  = 'player' | 'dealer' | 'tie'

Compares player and dealer cards. Higher rank wins. Tie = discard.
"""
def determineWinner(p_val, p_suit, d_val, d_suit):
    print(f"  you pulled: {p_val} of {p_suit}")
    print(f"  dealer pulled: {d_val} of {d_suit}")
    pv, dv = RANK_MAP[p_val], RANK_MAP[d_val]
    if pv > dv:
        print("  -> you win this pull!\n")
        return 'player'
    elif dv > pv:
        print("  -> dealer wins this pull!\n")
        return 'dealer'
    else:
        print("  -> tie, both cards get tossed.\n")
        return 'tie'


"""
@params  = none
@return  = (value, suit)

Pulls a random card from the current deck and removes it.
"""
def pullCard():
    cardSuit = random.choice(suits)
    cardValue = random.choice(deck[cardSuit])
    removeCardAndSuit(cardValue, cardSuit)
    return cardValue, cardSuit


"""
@params  = value, suit
@return  = None

Removes the chosen card. Deletes suit if it runs out.
"""
def removeCardAndSuit(value, suit):
    deck[suit].remove(value)
    if not deck[suit]:
        del deck[suit]
        suits.remove(suit)


"""
@params  = player_total, dealer_total, rounds, discarded
@return  = None

Prints scoreboard and declares final winner.
"""
def chooseFinalWinner(player_total, dealer_total, rounds, discarded):
    print("-"*40)
    print("final results:")
    print(f"  rounds counted (max 25, ties don’t count): {rounds}")
    print(f"  your cards:   {player_total}")
    print(f"  dealer cards: {dealer_total}")
    print(f"  discarded:    {discarded}")
    print("-"*40)
    if player_total > dealer_total:
        print("you win the game 🎉")
    elif dealer_total > player_total:
        print("dealer wins the game 😐")
    else:
        print("it’s a draw. gg 🤝")


"""
@params  = none
@return  = None

Prints out game instructions.
"""
def instructions():
    print()
    x = '-'
    print(x*30)
    print('Welcome to the High Card Wins Game!')
    print(x*30)
    print()
    print('In this game, the goal is to beat the dealer’s card.')
    print('You pull a card and the dealer pulls a card.')
    print('Higher card wins both cards.')
    print()
    print('Game ends when deck is empty or after 25 non-tie rounds.')
    print('Tie = discard cards, does NOT count as a round.')
    print()
    print('Card ranks (low -> high): 2 3 4 5 6 7 8 9 10 J Q K A')
    print()


# main driver
def main():
    global P_SCORE, D_SCORE, DISCARDED, ROUNDS_WON

    random.seed()
    createDeck()
    instructions()

    print("starting game...\n")
    while ROUNDS_WON < 25 and sum(len(v) for v in deck.values()) >= 2 and len(suits) > 0:
        # wait for user before next pull
        user_input = input("press ENTER for next round (q to quit): ")
        if user_input.lower() == "q":
            print("you quit early, final tally below:")
            break

        # draw cards
        p_val, p_suit = pullCard()
        d_val, d_suit = pullCard()

        outcome = determineWinner(p_val, p_suit, d_val, d_suit)

        if outcome == 'player':
            P_SCORE += 2
            ROUNDS_WON += 1
        elif outcome == 'dealer':
            D_SCORE += 2
            ROUNDS_WON += 1
        else:
            DISCARDED += 2   # tie

        # running tally
        print(f"score -> you: {P_SCORE}, dealer: {D_SCORE}, discarded: {DISCARDED}")
        print(f"rounds counted: {ROUNDS_WON}/25")
        print()

    chooseFinalWinner(P_SCORE, D_SCORE, ROUNDS_WON, DISCARDED)


if __name__ == "__main__":
    main()

        
