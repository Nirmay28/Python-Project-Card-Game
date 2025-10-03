import random

def deck_deal(players, card_per_player):
    total_cards = players * card_per_player
    if total_cards > 52:
        raise ValueError("Not enough cards in deck....")

    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
    deck = [(r, s) for s in suits for r in ranks]
    random.shuffle(deck)

    hands = [deck[i*card_per_player:(i+1)*card_per_player] for i in range(players)]
    stock, discard = deck[total_cards:-1], [deck[-1]]
    return hands, stock, discard

def show(hand): return ', '.join(f"{r} of {s}" for r, s in hand)

def player_turn(hand, stock, discard):
    print("\nYour hand:", show(hand))
    print("Top discard:", f"{discard[-1][0]} of {discard[-1][1]}")
    drawn = discard.pop() if input("Draw (1=stock,2=discard): ")=="2" and discard else (stock.pop() if stock else discard.pop())
    hand.append(drawn); print("You drew:", f"{drawn[0]} of {drawn[1]}")
    idx = int(input(f"Discard which card (1-{len(hand)}): ")) - 1
    discard.append(hand.pop(idx)); return hand, stock, discard

def comp_turn(hand, stock, discard, n):
    drawn = stock.pop() if stock else discard.pop()
    hand.append(drawn); d = random.choice(hand); hand.remove(d); discard.append(d)
    print(f"Computer {n} discarded {d[0]} of {d[1]}"); return hand, stock, discard

def main():
    hands, stock, discard = deck_deal(4, 13)
    names, turn = ["You","C1","C2","C3"], 0
    while True:
        if turn==0: hands[0],stock,discard=player_turn(hands[0],stock,discard)
        else: hands[turn],stock,discard=comp_turn(hands[turn],stock,discard,turn)
        if not hands[turn]: print(f"\n:tada: {names[turn]} wins!"); break
        turn=(turn+1)%4

if __name__== "main": main()