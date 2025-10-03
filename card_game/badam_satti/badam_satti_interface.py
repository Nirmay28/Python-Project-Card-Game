import pygame, sys, time
import badam_satti as bs

pygame.init()
pygame.font.init()

# --- Setup ---
WIDTH, HEIGHT = 1200, 768
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Badam Satti")
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("times new roman", 24, bold = True)

CARD_W, CARD_H = 70, 105
SPACING = 5  # gap between cards (matches your original code's use of +5)

# Load background image
background = pygame.image.load("card_game/assets/table.png")  # <-- put your jpg path here
background = pygame.transform.scale(background, (WIDTH, HEIGHT))

# Load cards
def load_cards():
    ranks = ["ace","2","3","4","5","6","7","8","9","10","jack","queen","king"]
    suits = ["hearts","diamonds","clubs","spades"]
    images = {}
    for s in suits:
        for r in ranks:
            img = pygame.image.load(f"card_game/assets/cards/{r}_of_{s}.png")
            img = pygame.transform.scale(img, (CARD_W, CARD_H))
            images[(r,s)] = img
    return images

cards_img = load_cards()

# Draw text helper
def draw_text(text, x, y, color=(255,255,255)):
    surf = FONT.render(text, True, color)
    screen.blit(surf, (x, y))

def draw_table():
    ranks = ["ace","2","3","4","5","6","7","8","9","10","jack","queen","king"]
    y_offset = 100
    center_x = WIDTH // 2

    for suit, seq in bs.game_state["table"].items():
        draw_text(suit.capitalize()+":", 20, y_offset)

        if not seq:
            y_offset += CARD_H + 40
            continue

        left = [r for r in seq if ranks.index(r) < ranks.index("7")]
        right = [r for r in seq if ranks.index(r) > ranks.index("7")]
        center_present = ("7" in seq)

        left_sorted = sorted(left, key=lambda r: ranks.index(r))
        right_sorted = sorted(right, key=lambda r: ranks.index(r))

        total_slots = len(left_sorted) + (1 if center_present else 0) + len(right_sorted)
        if total_slots == 0:
            y_offset += CARD_H + 40
            continue
        total_width = total_slots * CARD_W + (total_slots - 1) * SPACING
        start_x = center_x - total_width // 2

        x = start_x
        for r in left_sorted:
            img = cards_img[(r, suit)]
            screen.blit(img, (x, y_offset))
            x += CARD_W + SPACING

        if center_present:
            img = cards_img[("7", suit)]
            screen.blit(img, (x, y_offset))
            x += CARD_W + SPACING

        for r in right_sorted:
            img = cards_img[(r, suit)]
            screen.blit(img, (x, y_offset))
            x += CARD_W + SPACING

        y_offset += CARD_H + 40

def draw_hand(player):
    if player != 0:
        return
    hand = bs.game_state["hands"][player]
    y = HEIGHT - CARD_H - 20
    for i, card in enumerate(hand):
        img = cards_img[card]
        rect = screen.blit(img, (50 + i*(CARD_W+SPACING), y))
        if bs.game_state["turn"] == 0:
            if rect.collidepoint(pygame.mouse.get_pos()):
                pygame.draw.rect(screen, (0,255,0), rect, 3)
            if pygame.mouse.get_pressed()[0] and rect.collidepoint(pygame.mouse.get_pos()):
                bs.play_card(0, card)
                time.sleep(0.12)

def main():
    bs.init_game(4)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p and bs.game_state["turn"] == 0:
                    bs.pass_turn(0)

        if bs.game_state["turn"] != 0 and not bs.game_state["winner"]:
            bs.ai_turn()
            time.sleep(0.4)

        # --- Draw ---
        screen.blit(background, (0, 0))  # background image
        draw_table()
        draw_hand(0)
        draw_text(bs.game_state["message"], WIDTH/2, 0)
        if bs.game_state["winner"] is not None:
            draw_text(f"Game Over! Player {bs.game_state['winner']+1} wins!", 50, 500, (255,215,0))
        pygame.display.flip()
        clock.tick(30)

if __name__ == "__main__":
    main()
