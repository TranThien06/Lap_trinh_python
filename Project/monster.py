import pygame
import random

class Chicken(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("assets/images/chicken.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.rect = self.image.get_rect(topleft=(x, y))

        # movement speed
        self.speed_y = random.uniform(0.5, 1.2)  # slow down
        self.speed_x = random.uniform(0.5, 1.2)  # slow horizontal

        # initial horizontal direction (1 = right, -1 = left)
        self.direction_x = random.choice([1, -1])

        # horizontal boundaries
        self.min_x = 20
        self.max_x = 780

    def update(self):
        # move down
        self.rect.y += self.speed_y

        # move horizontal
        self.rect.x += self.speed_x * self.direction_x

        # reverse direction at boundary
        if self.rect.right >= self.max_x or self.rect.left <= self.min_x:
            self.direction_x *= -1

        # kill if off bottom edge
        if self.rect.top > 600:
            self.kill()