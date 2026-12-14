
import pygame
import random

pygame.init()

WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (20, 20, 20)
GREEN = (30, 150, 50)
RED = (220, 30, 30)
YELLOW = (255, 220, 0)
BLUE = (30, 100, 230)

font = pygame.font.SysFont(None, 40)

player = pygame.Rect(220, 570, 50, 90)
enemy = pygame.Rect(random.randint(130, 320), -100, 50, 90)

speed = 5
score = 0
game_over = False
road_line_y = 0

running = True

while running:
    screen.fill(GREEN)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                player.x = 220
                enemy.y = -100
                score = 0
                speed = 5
                game_over = False

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and player.left > 110:
            player.x -= 6

        if keys[pygame.K_RIGHT] and player.right < 390:
            player.x += 6

        enemy.y += speed

        if enemy.y > HEIGHT:
            enemy.y = -100
            enemy.x = random.randint(130, 320)
            score += 1
            speed += 0.3

        if player.colliderect(enemy):
            game_over = True

    pygame.draw.rect(screen, BLACK, (100, 0, 300, HEIGHT))

    for y in range(-40, HEIGHT, 120):
        pygame.draw.rect(
            screen, WHITE,
            (245, (y + road_line_y) % HEIGHT, 10, 60)
        )

    road_line_y += speed

    pygame.draw.rect(screen, BLUE, player, border_radius=8)
    pygame.draw.rect(screen, RED, enemy, border_radius=8)

    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (10, 10))

    if game_over:
        message = font.render("GAME OVER", True, YELLOW)
        restart = font.render("Press R to Restart", True, WHITE)

        screen.blit(message, (145, 300))
        screen.blit(restart, (115, 360))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
