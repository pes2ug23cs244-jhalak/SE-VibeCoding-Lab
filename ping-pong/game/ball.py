import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height, game_engine=None):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        
        # Reference to GameEngine to access sounds
        self.engine = game_engine

    def move(self, player, ai):
        # Move ball
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Wall collision (top/bottom)
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            if self.engine and self.engine.sound_wall:
                self.engine.sound_wall.play()

        # Paddle collision
        ball_rect = self.rect()
        player_rect = player.rect()
        ai_rect = ai.rect()

        if ball_rect.colliderect(player_rect):
            self.x = player_rect.right
            self.velocity_x *= -1
            if self.engine and self.engine.sound_paddle:
                self.engine.sound_paddle.play()

        elif ball_rect.colliderect(ai_rect):
            self.x = ai_rect.left - self.width
            self.velocity_x *= -1
            if self.engine and self.engine.sound_paddle:
                self.engine.sound_paddle.play()

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        if self.engine and self.engine.sound_score:
            self.engine.sound_score.play()

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)