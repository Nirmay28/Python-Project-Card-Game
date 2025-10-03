import pygame
import sys
import blackjack as bj

# --- Pygame setup ---
pygame.init()
WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Blackjack")
font = pygame.font.SysFont(None, 32)

# --- Load background ---
bg = pygame.image.load("card_game/assets/table.png")
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

# --- Card size ---
CARD_WIDTH, CARD_HEIGHT = 100, 145

# --- Load card images ---
card_images = {}
for suit in bj.suits:
    for rank in bj.ranks:
        path = f"card_game/assets/cards/{rank}_of_{suit}.png"
        img = pygame.image.load(path)
        img = pygame.transform.scale(img, (CARD_WIDTH, CARD_HEIGHT))
        card_images[(rank, suit)] = img

back_img = pygame.image.load("card_game/assets/cards/back.png")
back_img = pygame.transform.scale(back_img, (CARD_WIDTH, CARD_HEIGHT))


# --- Drawing functions ---
def draw_text(text, x, y, color=(255, 255, 255)):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))


def draw_cards(hand, x, y, hide_second=False):
    for i, card in enumerate(hand):
        pos_x = x + i * (CARD_WIDTH + 20)
        if i == 1 and hide_second and bj.game_state["round_active"]:
            screen.blit(back_img, (pos_x, y))
        else:
            screen.blit(card_images[card], (pos_x, y))


# --- Bet input state ---
bet_input_active = False
bet_input_text = ""


# --- Main loop ---
clock = pygame.time.Clock()
running = True

while running:
    screen.blit(bg, (0, 0))

    # --- Events ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if bet_input_active:
                if event.key == pygame.K_RETURN:
                    if bet_input_text.isdigit():
                        bet_value = int(bet_input_text)
                        if bet_value > 0:
                            bj.start_round(bet_value)
                    bet_input_active = False
                    bet_input_text = ""
                elif event.key == pygame.K_BACKSPACE:
                    bet_input_text = bet_input_text[:-1]
                elif event.unicode.isdigit():
                    bet_input_text += event.unicode

            else:
                if event.key == pygame.K_b and not bj.game_state["round_active"]:
                    bet_input_active = True
                    bj.game_state["message"] = "Enter your bet and press Enter..."
                elif event.key == pygame.K_h and bj.game_state["round_active"]:
                    bj.player_hit()
                elif event.key == pygame.K_s and bj.game_state["round_active"]:
                    bj.player_stand()
                elif event.key == pygame.K_p and not bj.game_state["round_active"]:
                    bj.reset_round()
                elif event.key == pygame.K_r:
                    bj.reset_game()

    # --- Draw UI ---
    draw_text(f"Balance: {bj.game_state['balance']}", 20, 20)
    draw_text(f"Current Bet: {bj.game_state['bet']}", 20, 50)
    draw_text(bj.game_state["message"], 20, 80)

    if bet_input_active:
        draw_text(f"Bet: {bet_input_text}", 20, 110, (255, 255, 0))

    draw_text("Dealer:", 20, 140)
    draw_cards(bj.game_state["dealer_hand"], 20, 170, hide_second=True)

    draw_text("Player:", 20, 340)
    draw_cards(bj.game_state["player_hand"], 20, 370)

    # --- Update ---
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()
