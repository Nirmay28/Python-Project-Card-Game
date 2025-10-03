import random

# --- Game constants ---
suits = ["hearts", "diamonds", "clubs", "spades"]
ranks = ["ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"]

# --- Game state ---
game_state = {
    "balance": 1000,
    "bet": 0,
    "player_hand": [],
    "dealer_hand": [],
    "deck": [],
    "round_active": False,
    "message": "Press B to enter bet",
}


def create_deck():
    #Creates a shuffled deck of 52 cards
    d = [(rank, suit) for suit in suits for rank in ranks]
    random.shuffle(d)
    return d

def hand_value(hand):
    #Calculate blackjack value of a hand
    value = 0
    aces = 0
    for rank, suit in hand:
        if rank in ["jack", "queen", "king"]:
            value += 10
        elif rank == "ace":
            value += 11
            aces += 1
        else:
            value += int(rank)
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value


def start_round(bet):
    #Start a new round with a given bet
    if bet > game_state["balance"]:
        game_state["message"] = "Not enough balance!"
        return

    game_state["deck"] = create_deck()
    game_state["bet"] = bet
    game_state["balance"] -= bet
    game_state["player_hand"] = [game_state["deck"].pop(), game_state["deck"].pop()]
    game_state["dealer_hand"] = [game_state["deck"].pop(), game_state["deck"].pop()]
    game_state["round_active"] = True
    game_state["message"] = f"Round started with bet {bet}! H = Hit, S = Stand"


def player_hit():
    #Give player another card
    game_state["player_hand"].append(game_state["deck"].pop())
    if hand_value(game_state["player_hand"]) > 21:
        game_state["message"] = "You bust! Dealer wins."
        game_state["round_active"] = False


def player_stand():
    #End player's turn, dealer plays
    while hand_value(game_state["dealer_hand"]) < 17:
        game_state["dealer_hand"].append(game_state["deck"].pop())

    player_val = hand_value(game_state["player_hand"])
    dealer_val = hand_value(game_state["dealer_hand"])

    if dealer_val > 21 or player_val > dealer_val:
        game_state["message"] = "You win!"
        game_state["balance"] += game_state["bet"] * 2
    elif dealer_val == player_val:
        game_state["message"] = "Push! Bet returned."
        game_state["balance"] += game_state["bet"]
    else:
        game_state["message"] = "Dealer wins."

    game_state["round_active"] = False


def reset_round():
    #Clears hands but keeps the balance
    game_state["player_hand"] = []
    game_state["dealer_hand"] = []
    game_state["bet"] = 0
    game_state["round_active"] = False
    game_state["message"] = "Press B to enter bet"


def reset_game():
    #Reset everything including the balance
    game_state["balance"] = 500
    reset_round()
