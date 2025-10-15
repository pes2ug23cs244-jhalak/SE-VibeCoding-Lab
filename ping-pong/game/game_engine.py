import pygame
import os
from .paddle import Paddle
from .ball import Ball

# Initialize mixer safely
if not pygame.mixer.get_init():
    pygame.mixer.pre_init(44100, -16, 2, 512)
    pygame.mixer.init()
    pygame.mixer.set_num_channels(16)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        # Game objects
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)

        # Sounds path
        self.sounds_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "assets")

        # Sounds
        self.sound_paddle_hit = pygame.mixer.Sound(os.path.join(self.sounds_path, "paddle_hit.wav"))
        self.sound_score = pygame.mixer.Sound(os.path.join(self.sounds_path, "score.wav"))
        self.sound_wall_bounce = pygame.mixer.Sound(os.path.join(self.sounds_path, "wall_bounce.wav"))

        # Volume setup
        self.sound_paddle_hit.set_volume(0.6)
        self.sound_wall_bounce.set_volume(0.6)
        self.sound_score.set_volume(0.6)

        # Aliases so Ball class can access them (fixes sound not playing)
        self.sound_paddle = self.sound_paddle_hit
        self.sound_wall = self.sound_wall_bounce
        self.sound_score = self.sound_score

        # Create ball with game engine reference
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height, self)

        # Scores
        self.player_score = 0
        self.ai_score = 0

        # Winning score target
        self.winning_score = 5

        # Font setup
        self.font = pygame.font.SysFont("Arial", 30)
        self.large_font = pygame.font.SysFont("Arial", 60)

        # Game over flag
        self.game_over = False
        self.winner_text = ""

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.game_over:
            return  # Skip updates if game is over

        # Move ball and handle collisions
        self.ball.move(self.player, self.ai)

        # Check scoring conditions
        if self.ball.x <= 0:
            self.ai_score += 1
            self.sound_score.play()
            self.ball.reset()
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            self.sound_score.play()
            self.ball.reset()

        # Move AI paddle
        self.ai.auto_track(self.ball, self.height)

        # Check for game over
        self.check_game_over()

    def check_game_over(self):
        if self.player_score >= self.winning_score:
            self.winner_text = "Player Wins!"
            self.game_over = True
        elif self.ai_score >= self.winning_score:
            self.winner_text = "AI Wins!"
            self.game_over = True

        if self.game_over:
            self.sound_score.play()  # Optional: sound when game ends
            self.show_game_over_menu()

    def show_game_over_menu(self):
        screen = pygame.display.get_surface()
        clock = pygame.time.Clock()
        selecting = True

        while selecting:
            screen.fill(BLACK)
            
            # Draw winner message
            winner_surface = self.large_font.render(self.winner_text, True, WHITE)
            winner_rect = winner_surface.get_rect(center=(self.width // 2, self.height // 3))
            screen.blit(winner_surface, winner_rect)

            # Draw replay options
            menu_surface = self.font.render(
                "Press 3, 5, 7 for Best of 3,5,7 or ESC to Exit", True, WHITE
            )
            menu_rect = menu_surface.get_rect(center=(self.width // 2, self.height // 2))
            screen.blit(menu_surface, menu_rect)

            pygame.display.flip()
            clock.tick(60)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.start_new_game(2)  # Best of 3 → first to 2
                        selecting = False
                    elif event.key == pygame.K_5:
                        self.start_new_game(3)  # Best of 5 → first to 3
                        selecting = False
                    elif event.key == pygame.K_7:
                        self.start_new_game(4)  # Best of 7 → first to 4
                        selecting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        quit()

    def start_new_game(self, winning_score):
        # Reset scores, ball, and set winning target
        self.player_score = 0
        self.ai_score = 0
        self.winning_score = winning_score
        self.ball.reset()
        self.game_over = False
        self.winner_text = ""

    def render(self, screen):
        # Clear screen
        screen.fill(BLACK)

        # Draw paddles, ball, and midline
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Draw scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))