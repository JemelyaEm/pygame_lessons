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
enemies = []
ENEMY_SIZE = 50
ENEMY_SPEED = 3
SPAWN_DELAY = 60
spawn_timer = 0

# --- Пули ---
bullets = []
BULLET_WIDTH = 4
BULLET_HEIGHT = 15
BULLET_SPEED = 10
shoot_cooldown = 0
SHOOT_COOLDOWN_MAX = 15   # 15 кадров = 0.25 сек при 60 FPS

running = True
while running:

    # --- 1. События ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and shoot_cooldown <= 0:
                bullet_x = player_x + player_width // 2 - BULLET_WIDTH // 2
                bullets.append([bullet_x, player_y])
                shoot_cooldown = SHOOT_COOLDOWN_MAX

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
        enemies.append([enemy_x, -ENEMY_SIZE])

    # --- 4. Движение врагов вниз ---
    for enemy in enemies:
        enemy[1] += ENEMY_SPEED

    # --- 5. Удаляем врагов за нижним краем ---
    enemies = [e for e in enemies if e[1] < HEIGHT]

    # --- 6. Движение пуль вверх ---
    for bullet in bullets:
        bullet[1] -= BULLET_SPEED

    # --- 7. Удаляем пули за верхним краем ---
    bullets = [b for b in bullets if b[1] + BULLET_HEIGHT > 0]

    # --- 8. Уменьшаем кулдаун стрельбы ---
    if shoot_cooldown > 0:
        shoot_cooldown -= 1

    # --- 9. Отрисовка ---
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

    # пули
    for bullet in bullets:
        pygame.draw.rect(
            screen, (255, 255, 0),
            (bullet[0], bullet[1], BULLET_WIDTH, BULLET_HEIGHT)
        )

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
