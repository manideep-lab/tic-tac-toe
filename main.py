
import pygame

pygame.init()

# Screen settings
screen = pygame.display.set_mode((600, 700))
pygame.display.set_caption("Tic Tac Toe")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 200)
RED = (255, 70, 70)
GREEN = (50, 180, 80)

# Fonts
font = pygame.font.SysFont(None, 100)
small_font = pygame.font.SysFont(None, 40)

# Game variables
board = [""] * 9
player = "X"
winner = ""
game_over = False

# Winning combinations
wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

# Reset game
def reset_game():
    global board, player, winner, game_over

    board = [""] * 9
    player = "X"
    winner = ""
    game_over = False

# Check winner
def check_winner():

    global winner, game_over

    for a, b, c in wins:

        if board[a] == board[b] == board[c] != "":
            winner = board[a]
            game_over = True
            return

    if "" not in board:
        winner = "Draw"
        game_over = True

# Main game loop
running = True

while running:

    screen.fill(WHITE)

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                running = False

            if event.key == pygame.K_r:
                reset_game()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if not game_over:

                x, y = pygame.mouse.get_pos()

                if 0 <= x < 600 and 0 <= y < 600:

                    col = x // 200
                    row = y // 200
                    index = row * 3 + col

                    if board[index] == "":

                        board[index] = player
                        check_winner()

                        if not game_over:
                            if player == "X":
                                player = "O"
                            else:
                                player = "X"

    # Draw grid
    for i in range(1, 3):

        pygame.draw.line(
            screen, BLACK,
            (i * 200, 0), (i * 200, 600), 5
        )

        pygame.draw.line(
            screen, BLACK,
            (0, i * 200), (600, i * 200), 5
        )

    # Draw X and O
    for i in range(9):

        if board[i] != "":

            row = i // 3
            col = i % 3

            color = BLUE if board[i] == "X" else RED

            text = font.render(board[i], True, color)

            rect = text.get_rect(
                center=(col * 200 + 100,
                        row * 200 + 100)
            )

            screen.blit(text, rect)

    # Display message
    if game_over:

        if winner == "Draw":
            message = "Game Draw!"
        else:
            message = "Player " + winner + " Wins!"

        color = GREEN

    else:
        message = "Player " + player + "'s Turn"
        color = BLUE

    status = small_font.render(message, True, color)
    screen.blit(status, (190, 615))

    instructions = small_font.render(
        "R: Restart   ESC: Exit", True, BLACK
    )

    screen.blit(instructions, (155, 660))

    pygame.display.update()

pygame.quit()
