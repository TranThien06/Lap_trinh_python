import pygame

class BossBullet(pygame.sprite.Sprite):
    # FIX: Add zigzag=False parameter to match the call from boss.py
    def __init__(self, x, y, dx, dy, zigzag=False):
        super().__init__()
        self.image = pygame.Surface((8, 12))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect(center=(x, y))
        self.dx = dx
        self.dy = dy
        
        # New parameters
        self.zigzag = zigzag 
        self.zigzag_dir = 1  
        self.zigzag_speed = 2

    def update(self):
        # Straight movement
        self.rect.x += self.dx
        self.rect.y += self.dy

        # Zigzag movement if active
        if self.zigzag:
            self.rect.x += self.zigzag_dir * self.zigzag_speed
            # reverse direction at screen edges
            if self.rect.left <= 0 or self.rect.right >= 800:
                self.zigzag_dir *= -1

        # kill bullet if off-screen
        if self.rect.top > 600 or self.rect.left > 800 or self.rect.right < 0:
            self.kill()