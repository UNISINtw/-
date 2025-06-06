import random
import curses

# Initialize the screen
stdscr = curses.initscr()
curses.curs_set(0)
h, w = stdscr.getmaxyx()
win = curses.newwin(h, w, 0, 0)
win.keypad(1)
win.timeout(100)

snk_x = w//4
snk_y = h//2
snake = [
    [snk_y, snk_x],
    [snk_y, snk_x-1],
    [snk_y, snk_x-2]
]

food = [h//2, w//2]
win.addch(food[0], food[1], curses.ACS_PI)

key = curses.KEY_RIGHT

score = 0

try:
    while True:
        next_key = win.getch()
        if next_key == -1:
            pass
        else:
            if next_key in [curses.KEY_RIGHT, curses.KEY_LEFT, curses.KEY_UP, curses.KEY_DOWN]:
                # Prevent the snake from reversing
                opposite = {curses.KEY_RIGHT: curses.KEY_LEFT,
                            curses.KEY_LEFT: curses.KEY_RIGHT,
                            curses.KEY_UP: curses.KEY_DOWN,
                            curses.KEY_DOWN: curses.KEY_UP}
                if opposite.get(next_key) != key:
                    key = next_key
        head = snake[0]
        if key == curses.KEY_RIGHT:
            new_head = [head[0], head[1]+1]
        elif key == curses.KEY_LEFT:
            new_head = [head[0], head[1]-1]
        elif key == curses.KEY_UP:
            new_head = [head[0]-1, head[1]]
        elif key == curses.KEY_DOWN:
            new_head = [head[0]+1, head[1]]
        snake.insert(0, new_head)

        # Check collisions with boundaries
        if new_head[0] in [0, h] or new_head[1] in [0, w] or new_head in snake[1:]:
            curses.endwin()
            print(f"Game Over! Final score: {score}")
            break

        if new_head == food:
            score += 1
            food = None
            while food is None:
                nf = [
                    random.randint(1, h-2),
                    random.randint(1, w-2)
                ]
                if nf not in snake:
                    food = nf
            win.addch(food[0], food[1], curses.ACS_PI)
        else:
            tail = snake.pop()
            win.addch(tail[0], tail[1], ' ')

        win.addch(snake[0][0], snake[0][1], '#')

except KeyboardInterrupt:
    pass
finally:
    curses.endwin()
