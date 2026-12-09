import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Космический захватчик")
clock = pygame.time.Clock()

# --- Корабль игрока ---
player_width = 60
player_height = 40
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 60
player_speed = 6

# --- Враги ---
enemies = []            # список врагов, каждый враг — [x, y]
ENEMY_SIZE = 50         # ширина и высота квадрата-врага
ENEMY_SPEED = 3         # пикселей за кадр
SPAWN_DELAY = 60        # 60 кадров = 1 секунда при 60 FPS
spawn_timer = 0         # счётчик кадров до следующего появления

running = True
while running:

    # --- 1. События ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- 2. Управление кораблём ---
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
        player_x += player_speed

    # --- 3. Появление врагов ---
    spawn_timer += 1
    if spawn_timer >= SPAWN_DELAY:
        spawn_timer = 0
        enemy_x = random.randint(0, WIDTH - ENEMY_SIZE)
        enemies.append([enemy_x, -ENEMY_SIZE])   # стартуем над экраном

    # --- 4. Движение врагов вниз ---
    for enemy in enemies:
        enemy[1] += ENEMY_SPEED

    # --- 5. Удаляем врагов, ушедших за нижний край ---
    enemies = [e for e in enemies if e[1] < HEIGHT]

    # --- 6. Отрисовка ---
    screen.fill((0, 0, 30))

    # корабль
    pygame.draw.rect(
        screen, (0, 200, 255),
        (player_x, player_y, player_width, player_height)
    )

    # враги
    for enemy in enemies:
        pygame.draw.rect(
            screen, (255, 100, 100),
            (enemy[0], enemy[1], ENEMY_SIZE, ENEMY_SIZE)
        )

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
