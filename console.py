import curses
from random import randrange
import time

width = 30
height = 20

snake = [(10, 10), (10, 9), (10, 8)]
apple = (randrange(1, height - 1), randrange(1, width - 1))
direction = (1, 0)


def main(stdscr):
  global apple, direction
  curses.curs_set(0)
  stdscr.nodelay(True)

  curses.init_pair(1, curses.COLOR_YELLOW, curses.COLOR_BLACK)
  curses.init_pair(2, curses.COLOR_RED, curses.COLOR_BLACK)

  TICK = 0.15
  last_tick = time.monotonic()

  while True:
    key = stdscr.getch()

    if key == ord('w') and direction != (1, 0):
      direction = (-1, 0)
    elif key == ord('s') and direction != (-1, 0):
      direction = (1, 0)
    elif key == ord('a') and direction != (0, 1):
      direction = (0, -1)
    elif key == ord('d') and direction != (0, -1):
      direction = (0, 1)

    now = time.monotonic()
    if now - last_tick < TICK:
      continue
    last_tick = now

    stdscr.erase()


    head_x, head_y = snake[0]
    dx, dy = direction
    new_head = (head_x + dx, head_y + dy)

    if (
      new_head[0] in (0, height-1)
      or new_head[1] in (0, width-1)
      or new_head in snake
    ):
      break

    snake.insert(0, new_head)

    if new_head == apple:
      apple = (randrange(1, height - 1), randrange(1, width - 1))
    else:
      snake.pop()

    for i in range(height):
      for j in range(width):
        if i == 0 or i == height-1 or j == 0 or j == width-1:
          stdscr.addstr(i+1, j*2, "##")
        elif (i, j) in snake[1:-1]:
          stdscr.addstr(i+1, j*2, "[]")
        elif (i, j) == snake[0]:
          stdscr.addstr(i+1, j*2, "{}", curses.color_pair(1))
        elif (i, j) == snake[-1]:
          stdscr.addstr(i+1, j*2, "||", curses.color_pair(1))
        elif (i, j) == apple:
          stdscr.addstr(i+1, j*2, "()", curses.color_pair(2) | curses.A_BOLD)
        else:
          stdscr.addstr(i+1, j*2, "  ")

    stdscr.noutrefresh()
    curses.doupdate()

while True:
    print("Что вы хотите сделать?\n1 - играть\n2 - выход")
    try:
      inp = int(input())
    except ValueError:
      print("Ошибка: введено не число!")
      continue

    if inp == 1:
      curses.wrapper(main)
    elif inp == 2:
        quit()
    else:
      print("Ошибка: введите 1 или 2!")