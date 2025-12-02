# File: create_assets.py
import os
import pygame

# Create folder structure
if not os.path.exists("assets/images"):
    os.makedirs("assets/images")
if not os.path.exists("assets/sounds"):
    os.makedirs("assets/sounds")

pygame.init()

# 1. Create Chicken image (Yellow)
surf = pygame.Surface((50, 50))
surf.fill((255, 255, 0)) 
pygame.draw.circle(surf, (255, 0, 0), (15, 15), 5) # Eyes
pygame.draw.circle(surf, (255, 0, 0), (35, 15), 5)
pygame.draw.polygon(surf, (255, 100, 0), [(25, 40), (15, 25), (35, 25)]) # Beak
pygame.image.save(surf, "assets/images/chicken.png")

# 2. Create Player image (Blue Spaceship)
surf = pygame.Surface((50, 50), pygame.SRCALPHA)
pygame.draw.polygon(surf, (0, 100, 255), [(25, 0), (50, 50), (25, 40), (0, 50)])
pygame.image.save(surf, "assets/images/player.png")

# 3. Create Boss image (Large Purple)
surf = pygame.Surface((150, 150))
surf.fill((150, 0, 150))
pygame.draw.rect(surf, (0, 0, 0), (30, 30, 30, 30)) # Eyes
pygame.draw.rect(surf, (0, 0, 0), (90, 30, 30, 30))
pygame.draw.rect(surf, (255, 0, 0), (40, 100, 70, 20)) # Mouth
pygame.image.save(surf, "assets/images/boss.png")

# 4. Create Bullet image (Red)
surf = pygame.Surface((10, 20))
surf.fill((255, 50, 50))
pygame.image.save(surf, "assets/images/bullet.png")

# 5. Create Background image (Starry Black Space)
surf = pygame.Surface((800, 600))
surf.fill((10, 10, 30))
import random
for _ in range(100):
    x = random.randint(0, 800)
    y = random.randint(0, 600)
    pygame.draw.circle(surf, (255, 255, 255), (x, y), random.randint(1, 2))
pygame.image.save(surf, "assets/images/background.png")

print("Finished creating images in assets/images folder!")
print("Note: You still need to find your own sound files (.wav/.mp3) and place them in assets/sounds if you want sound effects.")
pygame.quit()