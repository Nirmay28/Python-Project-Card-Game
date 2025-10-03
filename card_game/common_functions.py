import random

def deck_deal(players, card_per_player):

    total_cards = players*card_per_player
    
    #Error Checking
    if total_cards > 52:
        raise(ValueError("Not enough cards in deck...."))
    
    #Creating a deck of cards
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    deck = []
    for suit in suits:
        for rank in ranks:
            card = (rank , suit)
            deck.append(card)
    random.shuffle(deck)
    
    #Distributing cards to each player and storing data in a list called hands
    hands = []
    for i in range(players):
        hand = deck[card_per_player*i:card_per_player*(i+1)]
        hands.append(hand)
    return hands

def main():
    players = int(input("Enter no. of players: "))
    card_per_player = int(input("Enter card per player: "))
    print(deck_deal(players, card_per_player))


if __name__ == "__main__":
    main()