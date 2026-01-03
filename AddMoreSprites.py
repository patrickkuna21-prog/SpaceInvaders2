import pygame
import random
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Add More Sprites")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
clock = pygame.time.Clock()
score = 0
font = pygame.font.Font(None, 36)
player_size = 50
player = pygame.Rect(WIDTH//2, HEIGHT - 70 , player_size, player_size)
player_speed = 5
enemy_size = 40
enemies = []
for _ in range(7):
    x = random.randint(0, WIDTH - enemy_size)
    y = random.randint(0, HEIGHT//2)
    enemies.append(pygame.Rect(x, y, enemy_size, enemy_size))
running = True
while running:
    clock.tick(60)
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= player_speed
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += player_speed
    if keys[pygame.K_UP] and player.top > 0:
        player.y -= player_speed
    if keys[pygame.K_DOWN] and player.bottom < HEIGHT:
        player.y += player_speed
    pygame.draw.rect(screen, BLUE, player)
    for enemy in enemies:
        if player.colliderect(enemy):
            enemies.remove(enemy)
            score += 1
        pygame.draw.rect(screen, RED, enemy)
    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    pygame.display.flip()
    clock.tick(60)