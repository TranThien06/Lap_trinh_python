import pygame
import random
from enemy_bullet import BossBullet

class BossChicken(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("assets/images/boss.png").convert_alpha()
        # FIX: Added line to fix Boss image size
        self.image = pygame.transform.scale(self.image, (150, 150)) 
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 1.8
        self.health = 100
        self.max_health = 100
        self.shoot_cooldown = 100

    def update(self):
        # horizontal movement
        self.rect.x += self.speed
        if self.rect.right >= 780 or self.rect.left <= 20:
            self.speed *= -1

        # shooting
        if self.shoot_cooldown <= 0:
            bullets = self.shoot()
            self.shoot_cooldown = 100
            return bullets
        else:
            self.shoot_cooldown -= 1
            return []

    def shoot(self):
        bullets = []
        # 1 straight shot
        bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, 0, 5))

        # Multiple diagonal shots
        for i in range(1, 4):
            dx = -i
            dy = random.randint(3,5)
            bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy))
        for i in range(1, 4):
            dx = i
            dy = random.randint(3,5)
            bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy))

        # Random spread shots
        for _ in range(3):
            dx = random.choice([-3, -2, -1, 1, 2, 3])
            dy = random.randint(4,6)
            bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy))

        # Zigzag shot
        dx = random.choice([-2, 2])
        dy = random.randint(4,5)
        bullets.append(BossBullet(self.rect.centerx, self.rect.bottom, dx, dy, zigzag=True))

        return bullets