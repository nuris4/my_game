import pygame
import random
import sys

# 1. Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 1000, 800
BLOCK_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Моя Змейка")
clock = pygame.time.Clock()

# Цвета
BLACK = (0, 0, 0)
GREEN = (250, 0, 250)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Начальные настройки
snake_pos = [[100, 50], [80, 50], [60, 50]]
direction = [BLOCK_SIZE, 0]
food_pos = [random.randrange(1, (WIDTH//BLOCK_SIZE)) * BLOCK_SIZE,
            random.randrange(1, (HEIGHT//BLOCK_SIZE)) * BLOCK_SIZE]
food_spawn = True

score = 0
font = pygame.font.SysFont('Arial', 25)

def show_score():
    score_surface = font.render(f'Счет: {score}', True, WHITE)
    screen.blit(score_surface, (10, 10))

def show_game_over():
    game_over_font = pygame.font.SysFont('Arial', 50, True)
    game_over_surface = game_over_font.render("GAME OVER", True, RED)
    text_rect = game_over_surface.get_rect(center=(WIDTH/2, HEIGHT/2))
    screen.blit(game_over_surface, text_rect)
    pygame.display.flip()

# 2. Главный игровой цикл
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != [0, BLOCK_SIZE]:
                direction = [0, -BLOCK_SIZE]
            if event.key == pygame.K_DOWN and direction != [0, -BLOCK_SIZE]:
                direction = [0, BLOCK_SIZE]
            if event.key == pygame.K_LEFT and direction != [BLOCK_SIZE, 0]:
                direction = [-BLOCK_SIZE, 0]
            if event.key == pygame.K_RIGHT and direction != [-BLOCK_SIZE, 0]:
                direction = [BLOCK_SIZE, 0]

    new_head = [snake_pos[0][0] + direction[0], snake_pos[0][1] + direction[1]]

    if new_head[0] < 0 or new_head[0] >=WIDTH or new_head[1] < 0 or new_head[1] >= HEIGHT:
        show_game_over()
        pygame.time.wait(2000)
        pygame.quit()
        sys.exit()

    if new_head in snake_pos[1:]:
        show_game_over()
        pygame.time.wait(2000)
        sys.exit()

    snake_pos.insert(0, new_head)

    if new_head == food_pos:
        score += 1
        food_spawn = False
    else:
        snake_pos.pop()

    print(f"Голова змеи: {new_head}, Яблоко: {food_pos}")

    if not food_spawn:
        food_pos = [random.randrange(1, (WIDTH//BLOCK_SIZE)) * BLOCK_SIZE,
                    random.randrange(1, (HEIGHT//BLOCK_SIZE)) * BLOCK_SIZE]
        food_spawn = True

    screen.fill(BLACK)
    pygame.draw.rect(screen, RED, pygame.Rect(food_pos[0], food_pos[1], BLOCK_SIZE, BLOCK_SIZE))
    
    for pos in snake_pos:
        pygame.draw.rect(screen, GREEN, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))

    show_score()
    pygame.display.flip()
    clock.tick(20)