import pygame
import random
import sys
from player import Player
from player_bullet import Bullet
from monster import Chicken
from boss import BossChicken
from enemy_bullet import BossBullet

# Initialize Pygame
pygame.init()
pygame.mixer.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Chicken Invaders - Professional Edition")
clock = pygame.time.Clock()

# --- COLORS ---
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

# --- LOAD ASSETS ---
try:
    bg_img = pygame.image.load("assets/images/background.png")
    bg_img = pygame.transform.scale(bg_img, (SCREEN_WIDTH, SCREEN_HEIGHT))
except:
    bg_img = None

sounds = {}
try:
    # FIX: Matching the background music file name
    pygame.mixer.music.load("assets/sounds/space-133254.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

    # FIX: Matching the laser sound file name and extension
    sounds["laser"] = pygame.mixer.Sound("assets/sounds/laser-312360.mp3")
    sounds["laser"].set_volume(0.4)
    
    # FIX: Matching the explosion sound file name and extension
    sounds["explosion"] = pygame.mixer.Sound("assets/sounds/pixel-explosion-319166.mp3")
    sounds["explosion"].set_volume(0.6)
except Exception as e:
    # FIX: Use English to avoid UnicodeEncodeError
    print(f"Error: Sound files not found. ({e})")

def play_sound(name):
    if name in sounds:
        sounds[name].play()

# --- GROUPS ---
player_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()
chicken_group = pygame.sprite.Group()
boss_group = pygame.sprite.Group()
boss_bullet_group = pygame.sprite.Group()

# --- VARIABLES ---
score = 0
level = 1
base_chickens = 10
total_chickens = base_chickens
chickens_spawned = 0
boss_fight = False

player = Player(400, 550)
player_group.add(player)

# --- UI FUNCTIONS ---
def draw_text_with_shadow(text, font, color, x, y, center=True):
    shadow = font.render(text, True, BLACK)
    surface = font.render(text, True, color)
    if center:
        rect = surface.get_rect(center=(x, y))
        shadow_rect = shadow.get_rect(center=(x + 3, y + 3))
    else:
        rect = surface.get_rect(topleft=(x, y))
        shadow_rect = shadow.get_rect(topleft=(x + 3, y + 3))
    screen.blit(shadow, shadow_rect)
    screen.blit(surface, rect)

def draw_button(text, x, y, w, h, base_color, hover_color):
    mouse = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()
    is_hovered = x < mouse[0] < x + w and y < mouse[1] < y + h

    if is_hovered:
        pygame.draw.rect(screen, hover_color, (x - 2, y - 2, w + 4, h + 4), border_radius=15)
        pygame.draw.rect(screen, WHITE, (x - 2, y - 2, w + 4, h + 4), 3, border_radius=15)
    else:
        pygame.draw.rect(screen, base_color, (x, y, w, h), border_radius=15)
        pygame.draw.rect(screen, (200, 200, 200), (x, y, w, h), 2, border_radius=15)

    font = pygame.font.Font(None, 40)
    text_surf = font.render(text, True, WHITE)
    text_rect = text_surf.get_rect(center=(x + w//2, y + h//2))
    screen.blit(text_surf, text_rect)

    if is_hovered and click[0] == 1:
        pygame.time.delay(150)
        return True
    return False

def show_menu():
    title_font = pygame.font.SysFont("Arial", 70, bold=True)
    small_font = pygame.font.Font(None, 30)
    
    while True:
        if bg_img: screen.blit(bg_img, (0, 0))
        else: screen.fill(BLACK)

        draw_text_with_shadow("CHICKEN INVADERS", title_font, (255, 200, 0), SCREEN_WIDTH//2, 150)
        draw_text_with_shadow("Python Edition", small_font, WHITE, SCREEN_WIDTH//2, 210)

        if draw_button("START GAME", 300, 300, 200, 60, (0, 150, 0), (0, 255, 0)):
            return
        if draw_button("EXIT", 300, 380, 200, 60, (150, 0, 0), (255, 50, 50)):
            pygame.quit(); sys.exit()

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()

def show_game_over(score):
    title_font = pygame.font.SysFont("Arial", 80, bold=True)
    score_font = pygame.font.Font(None, 50)
    
    if pygame.mixer.get_init():
        pygame.mixer.music.pause()
    
    while True:
        if bg_img: screen.blit(bg_img, (0, 0))
        else: screen.fill(BLACK)

        draw_text_with_shadow("GAME OVER", title_font, RED, SCREEN_WIDTH//2, 150)
        draw_text_with_shadow(f"Final Score: {score}", score_font, WHITE, SCREEN_WIDTH//2, 250)

        if draw_button("REPLAY", 300, 350, 200, 60, (0, 150, 0), (0, 255, 0)):
            if pygame.mixer.get_init():
                pygame.mixer.music.unpause()
            return True
        if draw_button("EXIT", 300, 430, 200, 60, (150, 0, 0), (255, 50, 50)):
            return False

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT: pygame.quit(); sys.exit()

# --- LOGIC ---

def spawn_chicken():
    x = random.randint(50, 750)
    y = random.randint(-100, -40)
    chicken_group.add(Chicken(x, y))

def spawn_boss():
    boss_group.add(BossChicken(400, 50))

def boss_warning():
    font = pygame.font.SysFont("Arial", 60, bold=True)
    for _ in range(6):
        # FIX: Added line to prevent "Not Responding" status
        pygame.event.pump() 
        
        screen.fill(BLACK)
        draw_text_with_shadow("BOSS INCOMING!", font, RED, SCREEN_WIDTH//2, SCREEN_HEIGHT//2)
        pygame.display.flip()
        pygame.time.delay(300)
        screen.fill(BLACK)
        pygame.display.flip()
        pygame.time.delay(100)
    spawn_boss()

show_menu()

# --- GAME LOOP ---
running = True
while running:
    keys = pygame.key.get_pressed()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and player.shoot_cooldown == 0:
                bullet_group.add(Bullet(player.rect.centerx, player.rect.top))
                player.shoot_cooldown = 15
                play_sound("laser")

    # Update
    player_group.update(keys, SCREEN_WIDTH)
    bullet_group.update()
    chicken_group.update()
    boss_bullet_group.update()

    new_bullets = []
    for boss in boss_group:
        bullets = boss.update()
        if bullets: new_bullets.extend(bullets)
    for b in new_bullets: boss_bullet_group.add(b)

    if not boss_fight and chickens_spawned < total_chickens:
        if len(chicken_group) < 10:
            spawn_chicken()
            chickens_spawned += 1

    if not boss_fight and chickens_spawned >= total_chickens and len(chicken_group) == 0:
        level += 1
        total_chickens = base_chickens + (level - 1) * 5
        chickens_spawned = 0
        if level % 2 == 0:
            boss_fight = True
            boss_warning()

    # Collisions
    hits = pygame.sprite.groupcollide(chicken_group, bullet_group, True, True)
    for hit in hits:
        score += 10
        play_sound("explosion")

    for bullet in bullet_group:
        hit_boss = pygame.sprite.spritecollide(bullet, boss_group, False)
        for boss in hit_boss:
            bullet.kill()
            boss.health -= 5
            score += 5
            play_sound("explosion")
            
            # (Original logic: bullet hits boss, destroy nearby boss bullets)
            for b in boss_bullet_group:
                if abs(b.rect.centerx - boss.rect.centerx) < 50 and abs(b.rect.centery - boss.rect.centery) < 50:
                    b.kill()
            
            if boss.health <= 0:
                boss.kill()
                boss_fight = False
                chickens_spawned = 0
                play_sound("explosion")

    if pygame.sprite.spritecollide(player, boss_bullet_group, True):
        player.lives -= 1
        play_sound("explosion")

    if pygame.sprite.spritecollide(player, chicken_group, True):
        player.lives -= 1
        play_sound("explosion")

    if pygame.sprite.spritecollide(player, boss_group, False):
        player.lives -= 1
        player.rect.y += 100
        play_sound("explosion")

    if player.lives <= 0:
        if show_game_over(score):
            score = 0
            level = 1
            total_chickens = base_chickens
            chickens_spawned = 0
            boss_fight = False
            chicken_group.empty()
            bullet_group.empty()
            boss_group.empty()
            boss_bullet_group.empty()
            player.lives = 3
            player.rect.center = (400, 550)
            show_menu()
        else:
            running = False

    # Draw
    if bg_img: screen.blit(bg_img, (0, 0))
    else: screen.fill(BLACK)

    player_group.draw(screen)
    bullet_group.draw(screen)
    chicken_group.draw(screen)
    boss_group.draw(screen)
    boss_bullet_group.draw(screen)

    font = pygame.font.Font(None, 36)
    screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
    screen.blit(font.render(f"Level: {level}", True, WHITE), (350, 10))
    screen.blit(font.render(f"Lives: {player.lives}", True, WHITE), (700, 10))

    for boss in boss_group:
        pygame.draw.rect(screen, RED, (SCREEN_WIDTH - 40, 50, 20, 200))
        health_height = 200 * (boss.health / boss.max_health)
        pygame.draw.rect(screen, GREEN, (SCREEN_WIDTH - 40, 50 + (200 - health_height), 20, health_height))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()