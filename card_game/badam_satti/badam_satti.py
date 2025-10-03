import random

# --- Game State ---
game_state = {
    "players": 4,
    "hands": [],
    "table": {suit: [] for suit in ["hearts", "diamonds", "clubs", "spades"]},
    "turn": 0,
    "winner": None,
    "message": "Game started. First player must place 7 of diamonds!"
}

# --- Setup --- #
def init_game(players=4):
    game_state["players"] = players
    game_state["hands"] = []
    game_state["table"] = {suit: [] for suit in ["hearts", "diamonds", "clubs", "spades"]}
    game_state["turn"] = 0
    game_state["winner"] = None
    game_state["message"] = "Game started. First player must place 7 of diamonds!"

    ranks = ["ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"]
    suits = ["hearts", "diamonds", "clubs", "spades"]
    deck = [(r, s) for r in ranks for s in suits]
    random.shuffle(deck)

    # deal evenly (slice method is fine)
    for i in range(players):
        game_state["hands"].append(deck[i::players])

    # Ensure player with ('7', 'diamonds') starts first
    for i, hand in enumerate(game_state["hands"]):
        if ("7", "diamonds") in hand:
            game_state["turn"] = i
            break

def is_valid_move(card):
    # uses the current turn's hand internally (matches how your code calls it)
    global game_state
    rank, suit = card
    player_hand = game_state["hands"][game_state["turn"]]
    ranks = ["ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"]

    if card not in player_hand:
        game_state["message"] = "Invalid move: Card not in hand."
        return False

    # First move must be ('7', 'diamonds')
    if not game_state["table"]["diamonds"] and card != ("7", "diamonds"):
        game_state["message"] = "Invalid move: First move must be the 7 of diamonds."
        return False

    current_cards = game_state["table"][suit]  # this holds rank strings like "7", "6", etc.

    if not current_cards:
        if rank == "7":
            game_state["message"] = f"Valid move: {rank} of {suit} played."
            return True
        else:
            game_state["message"] = "Invalid move: The first card of a suit must be the 7."
            return False
    else:
        rank_idx = ranks.index(rank)
        existing_ranks_idx = [ranks.index(r) for r in current_cards]  # current_cards are rank strings
        min_idx = min(existing_ranks_idx)
        max_idx = max(existing_ranks_idx)

        if rank_idx == min_idx - 1 or rank_idx == max_idx + 1:
            game_state["message"] = f"Valid move: {rank} of {suit} played."
            return True
        else:
            game_state["message"] = "Invalid move: Card must be sequential."
            return False

def play_card(player, card):
    if game_state["winner"]:
        return "Game over!"

    if not is_valid_move(card):
        return "Invalid move!"

    rank, suit = card
    game_state["hands"][player].remove(card)
    # store only the rank string on the table (this matches how your interface uses seq)
    game_state["table"][suit].append(rank)

    if not game_state["hands"][player]:
        game_state["winner"] = player
        game_state["message"] = f"Player {player + 1} wins!"
        return game_state["message"]

    game_state["turn"] = (game_state["turn"] + 1) % game_state["players"]
    game_state["message"] = f"Player {player + 1} played {rank} of {suit}."
    return game_state["message"]

def pass_turn(player):
    if game_state["winner"]:
        return "Game over!"
    game_state["turn"] = (game_state["turn"] + 1) % game_state["players"]
    game_state["message"] = f"Player {player + 1} passed."
    return game_state["message"]

def ai_turn():
    if game_state["winner"] is not None:
        return

    player = game_state["turn"]
    hand = game_state["hands"][player]

    # is_valid_move takes a single card and checks against current turn's hand internally
    valid_cards = [card for card in hand if is_valid_move(card)]

    if valid_cards:
        ranks = ["ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king"]
        card_to_play = min(valid_cards, key=lambda c: ranks.index(c[0]))
        play_card(player, card_to_play)
        game_state["message"] = f"Player {player + 1} played {card_to_play[0]} of {card_to_play[1]}."
    else:
        pass_turn(player)
        game_state["message"] = f"Player {player + 1} passed their turn."
