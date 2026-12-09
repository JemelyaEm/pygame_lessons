import pygame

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

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - player_width:
        player_x += player_speed

    screen.fill((0, 0, 30))

    pygame.draw.rect(
        screen,
        (0, 200, 255),
        (player_x, player_y, player_width, player_height)
    )

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
