import pygame
from random import randrange

pygame.init()

WIDTH = 595
HEIGHT = 525
CELL = 35

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True

snake = [
  (140, 245),
  (105, 245),
  (70, 245)
]
dx, dy = CELL, 0
apple = randrange(0, WIDTH, CELL), randrange(0, HEIGHT, CELL)
score = 0
font = pygame.font.SysFont(None, 36)
loose = False

FOREST_GREEN = (46, 111, 64)
DARK_GREEN = (6, 64, 43)
BLUE = (30, 144, 255)
RED = (250, 80, 83)
WHITE = (255, 255, 255)

def draw_snake(snake):
  for x, y in snake:
    pygame.draw.rect(screen, BLUE, (x, y, CELL, CELL))

def draw_bg():
  colors = [FOREST_GREEN, DARK_GREEN]
  for x in range(0, WIDTH, CELL):
    for y in range(0, HEIGHT, CELL):
      color = colors[((x // CELL) + (y // CELL)) % 2]
      pygame.draw.rect(screen, color, (x, y, CELL, CELL))

def draw_text():
  text = font.render(f"Очков: {score}", True, WHITE)

  screen.blit(text, (0, 0))

def draw_death_screen():
  screen.fill((0, 0, 0))

  text = font.render(f"Вы проиграли!", True, WHITE)
  text2 = font.render(f"Нажмите R для продолжения", True, WHITE)
  
  key = pygame.key.get_pressed()
  if key[pygame.K_r]:
    global snake, dx, dy, apple, score, loose
    snake = [
      (140, 245),
      (105, 245),
      (70, 245)
    ]
    dx, dy = CELL, 0
    apple = randrange(0, WIDTH, CELL), randrange(0, HEIGHT, CELL)
    score = 0
    loose = False
  
  screen.blit(text, (0, 0))
  screen.blit(text2, (0, 100))

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_w and dy == 0:
        dx, dy = 0, -CELL
      if event.key == pygame.K_s and dy == 0:
        dx, dy = 0, CELL
      if event.key == pygame.K_a and dx == 0:
        dx, dy = -CELL, 0
      if event.key == pygame.K_d and dx == 0:
        dx, dy = CELL, 0


  draw_bg()
  draw_snake(snake)
  draw_text()

  pygame.draw.rect(screen, RED, (*apple, CELL, CELL))

  if loose:
    draw_death_screen()

  head_x = snake[0][0] + dx
  head_y = snake[0][1] + dy

  new_head = (head_x, head_y)
  snake.insert(0, new_head)

  if new_head in snake[1:]:
    loose = True

  if head_x >= WIDTH or head_y >= HEIGHT or head_x < 0 or head_y < 0:
    loose = True

  if new_head == apple:
      score += 1
      apple = randrange(0, WIDTH, CELL), randrange(0, HEIGHT, CELL)
  else:
      snake.pop()

  pygame.display.flip()

  clock.tick(10)

pygame.quit()