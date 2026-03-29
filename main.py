import pygame
import random
import sys

pygame.init()
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont("Comic Sans MS", 25)
BG_COLOR = (255, 240, 245)
SNAKE_COLOR = (255, 105, 180)  
FOOD_COLOR = (186, 85, 211)   
GRID_COLOR = (255, 182, 193) 
TEXT_COLOR = (199, 21, 133)
MENU = "menu"
PLAYING = "playing"
GAME_OVER = "game_over"
game_state = MENU
snake = [(100, 100)]
direction = (CELL_SIZE, 0)

food = (
    random.randrange(0, WIDTH, CELL_SIZE),
    random.randrange(0, HEIGHT, CELL_SIZE),
)

score = 0

def draw_snake():
    for segment in snake:
        rect = pygame.Rect(*segment, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, SNAKE_COLOR, rect, border_radius=8)

def draw_food():
    rect = pygame.Rect(*food, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, FOOD_COLOR, rect, border_radius=10)

def move_snake():
    global food, score

    head = snake[0]
    new_head = (head[0] + direction[0], head[1] + direction[1])
    if (
        new_head[0] < 0 or new_head[0] >= WIDTH or
        new_head[1] < 0 or new_head[1] >= HEIGHT
    ):
        game_over()
    if new_head in snake:
        game_over()

    snake.insert(0, new_head)
    if new_head == food:
        score += 1
        food = (
            random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE),
        )
    else:
        snake.pop()

def game_over():
    global game_state
    game_state = GAME_OVER

def draw_score():
    text = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(text, (10, 10))

def draw_button(text, x, y, w, h):
    rect = pygame.Rect(x, y, w, h)
    pygame.draw.rect(screen, FOOD_COLOR, rect, border_radius=12)

    label = font.render(text, True, (255, 255, 255))
    screen.blit(label, (x + w//2 - label.get_width()//2, y + h//2 - label.get_height()//2))
    
    return rect

def menu_screen():
    screen.fill(BG_COLOR)

    title_font = pygame.font.SysFont("Comic Sans MS", 60)
    title = title_font.render("Snake :D", True, TEXT_COLOR)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 150))

    play_button = draw_button("Play", WIDTH//2 - 75, 300, 150, 50)

    return play_button

def game_over_screen():
    screen.fill(BG_COLOR)

    text = font.render(f"Game Over! Score: {score}", True, TEXT_COLOR)
    screen.blit(text, (WIDTH // 2 - text.get_width()//2, 200))

    restart_button = draw_button("Restart", WIDTH//2 - 75, 300, 150, 50)

    return restart_button

def reset_game():
    global snake, direction, food, score

    snake = [(100, 100)]
    direction = (CELL_SIZE, 0)
    food = (
        random.randrange(0, WIDTH, CELL_SIZE),
        random.randrange(0, HEIGHT, CELL_SIZE),
    )
    score = 0

while True:
    screen.fill(BG_COLOR)

    mouse_pos = pygame.mouse.get_pos()
    mouse_click = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_click = True

        if game_state == PLAYING and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                direction = (0, -CELL_SIZE)
            if event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                direction = (0, CELL_SIZE)
            if event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                direction = (-CELL_SIZE, 0)
            if event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                direction = (CELL_SIZE, 0)

    if game_state == MENU:
        play_button = menu_screen()

        if play_button.collidepoint(mouse_pos) and mouse_click:
            game_state = PLAYING
    elif game_state == PLAYING:
        move_snake()
        draw_snake()
        draw_food()
        draw_score()
    elif game_state == GAME_OVER:
        restart_button = game_over_screen()

        if restart_button.collidepoint(mouse_pos) and mouse_click:
            reset_game()
            game_state = PLAYING

    pygame.display.flip()
    clock.tick(10)