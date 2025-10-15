import pygame
from game.game_engine import GameEngine

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Game engine
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        SCREEN.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not engine.game_over:
            # Normal gameplay
            engine.handle_input()
            engine.update()
        else:
            # Game over menu input
            keys = pygame.key.get_pressed()
            if keys[pygame.K_3]:
                engine.start_new_game(2)  # Best of 3
            elif keys[pygame.K_5]:
                engine.start_new_game(3)  # Best of 5
            elif keys[pygame.K_7]:
                engine.start_new_game(4)  # Best of 7
            elif keys[pygame.K_ESCAPE]:
                running = False

        # Render everything
        engine.render(SCREEN)

        # If game is over, overlay the menu
        if engine.game_over:
            font = pygame.font.SysFont("Arial", 60)
            small_font = pygame.font.SysFont("Arial", 30)

            # Winner text
            winner_surface = font.render(engine.winner_text, True, WHITE)
            winner_rect = winner_surface.get_rect(center=(WIDTH // 2, HEIGHT // 3))
            SCREEN.blit(winner_surface, winner_rect)

            # Replay options
            menu_surface = small_font.render(
                "Press 3,5,7 for Best of 3,5,7 or ESC to Exit", True, WHITE
            )
            menu_rect = menu_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            SCREEN.blit(menu_surface, menu_rect)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()