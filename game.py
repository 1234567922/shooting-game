# import pygame
# import sys

# # Initialize pygame
# pygame.init()

# # Screen dimensions
# WIDTH, HEIGHT = 800, 600
# screen = pygame.display.set_mode((WIDTH, HEIGHT))
# pygame.display.set_caption("Iron Man Game")

# # Colors
# BLACK = (0, 0, 0)
# RED = (255, 0, 0)
# YELLOW = (255, 255, 0)
# WHITE = (255, 255, 255)
# BLUE = (0, 150, 255)

# # Iron Man properties
# ironman_width, ironman_height = 60, 80
# ironman_x, ironman_y = WIDTH // 2, HEIGHT - ironman_height - 10
# ironman_speed = 5

# # Repulsor blast
# blast_width, blast_height = 10, 20
# blast_speed = -7
# blasts = []

# clock = pygame.time.Clock()

# def draw_ironman(x, y):
#     # Body
#     pygame.draw.rect(screen, RED, (x, y, ironman_width, ironman_height))
#     # Face
#     pygame.draw.rect(screen, YELLOW, (x + 15, y + 10, 30, 30))
#     # Arc reactor
#     pygame.draw.circle(screen, BLUE, (x + ironman_width // 2, y + 60), 10)

# def draw_blasts(blasts):
#     for bx, by in blasts:
#         pygame.draw.rect(screen, WHITE, (bx, by, blast_width, blast_height))

# running = True
# while running:
#     screen.fill(BLACK)

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT:
#             running = False

#     keys = pygame.key.get_pressed()
#     if keys[pygame.K_LEFT] and ironman_x > 0:
#         ironman_x -= ironman_speed
#     if keys[pygame.K_RIGHT] and ironman_x < WIDTH - ironman_width:
#         ironman_x += ironman_speed
#     if keys[pygame.K_UP] and ironman_y > 0:
#         ironman_y -= ironman_speed
#     if keys[pygame.K_DOWN] and ironman_y < HEIGHT - ironman_height:
#         ironman_y += ironman_speed
#     if keys[pygame.K_SPACE]:
#         # Fire a repulsor blast
#         blasts.append([ironman_x + ironman_width // 2 - blast_width // 2, ironman_y])

#     # Move blasts
#     blasts = [[bx, by + blast_speed] for bx, by in blasts if by + blast_speed > 0]

#     draw_ironman(ironman_x, ironman_y)
#     draw_blasts(blasts)

#     pygame.display.flip()
#     clock.tick(60)

# pygame.quit()
# sys.exit()




import pygame
import sys
import random

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Iron Man vs Enemies")

# Colors
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)
BLUE = (0, 150, 255)
GREEN = (0, 255, 0)

# Iron Man properties
ironman_width, ironman_height = 60, 80
ironman_x, ironman_y = WIDTH // 2, HEIGHT - ironman_height - 10
ironman_speed = 5

# Repulsor blast
blast_width, blast_height = 10, 20
blast_speed = -7
blasts = []

# Enemy properties
enemy_width, enemy_height = 50, 50
enemy_speed = 3
enemy_spawn_delay = 50  # frames
enemies = []

score = 0

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 36)

def draw_ironman(x, y):
    pygame.draw.rect(screen, RED, (x, y, ironman_width, ironman_height))
    pygame.draw.rect(screen, YELLOW, (x + 15, y + 10, 30, 30))
    pygame.draw.circle(screen, BLUE, (x + ironman_width // 2, y + 60), 10)

def draw_blasts(blasts):
    for bx, by in blasts:
        pygame.draw.rect(screen, WHITE, (bx, by, blast_width, blast_height))

def draw_enemies(enemies):
    for ex, ey in enemies:
        pygame.draw.rect(screen, GREEN, (ex, ey, enemy_width, enemy_height))

def show_score(score):
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

def check_collision(rect1, rect2):
    return (
        rect1[0] < rect2[0] + rect2[2] and
        rect1[0] + rect1[2] > rect2[0] and
        rect1[1] < rect2[1] + rect2[3] and
        rect1[1] + rect1[3] > rect2[1]
    )

frame_count = 0
running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and ironman_x > 0:
        ironman_x -= ironman_speed
    if keys[pygame.K_RIGHT] and ironman_x < WIDTH - ironman_width:
        ironman_x += ironman_speed
    if keys[pygame.K_UP] and ironman_y > 0:
        ironman_y -= ironman_speed
    if keys[pygame.K_DOWN] and ironman_y < HEIGHT - ironman_height:
        ironman_y += ironman_speed
    if keys[pygame.K_SPACE]:
        if not blasts or blasts[-1][1] < ironman_y - 100:  # fire restriction
            blasts.append([ironman_x + ironman_width // 2 - blast_width // 2, ironman_y])

    # Move blasts
    blasts = [[bx, by + blast_speed] for bx, by in blasts if by + blast_speed > 0]

    # Spawn enemies
    frame_count += 1
    if frame_count % enemy_spawn_delay == 0:
        enemy_x = random.randint(0, WIDTH - enemy_width)
        enemies.append([enemy_x, 0])

    # Move enemies
    new_enemies = []
    for ex, ey in enemies:
        ey += enemy_speed
        if ey < HEIGHT:
            new_enemies.append([ex, ey])
    enemies = new_enemies

    # Check collisions (blast vs enemy)
    new_blasts = []
    new_enemies = []
    for ex, ey in enemies:
        enemy_rect = (ex, ey, enemy_width, enemy_height)
        hit = False
        for bx, by in blasts:
            blast_rect = (bx, by, blast_width, blast_height)
            if check_collision(blast_rect, enemy_rect):
                score += 1
                hit = True
                break
        if not hit:
            new_enemies.append([ex, ey])
    # Remove blasts that hit enemies
    for bx, by in blasts:
        blast_rect = (bx, by, blast_width, blast_height)
        blast_hit = False
        for ex, ey in enemies:
            enemy_rect = (ex, ey, enemy_width, enemy_height)
            if check_collision(blast_rect, enemy_rect):
                blast_hit = True
                break
        if not blast_hit:
            new_blasts.append([bx, by])
    blasts = new_blasts
    enemies = new_enemies

    draw_ironman(ironman_x, ironman_y)
    draw_blasts(blasts)
    draw_enemies(enemies)
    show_score(score)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()