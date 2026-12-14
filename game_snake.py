
import turtle
import random

# ==================================================
# 1. KONFIGURASI GAME
# ==================================================

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 750

GRID = 20
BOUND_X = 340
BOUND_Y = 240

INITIAL_SPEED = 130
MIN_SPEED = 55

score = 0
high_score = 0
lives = 3
speed = INITIAL_SPEED

direction = "stop"
next_direction = "stop"
game_state = "menu"

snake = []
body_parts = []

# ==================================================
# 2. MEMBUAT LAYAR
# ==================================================

screen = turtle.Screen()
screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)
screen.title("SNAKE GAME - PYTHON")
screen.bgcolor("#111827")
screen.tracer(0)

# ==================================================
# 3. OBJEK TAMPILAN
# ==================================================

ui = turtle.Turtle()
ui.hideturtle()
ui.penup()
ui.speed(0)

def write_text(x, y, text, size=16, color="white"):
    ui.penup()
    ui.goto(x, y)
    ui.color(color)
    ui.write(
        text,
        align="center",
        font=("Arial", size, "bold")
    )

def draw_line(x1, y1, x2, y2, color="#334155"):
    ui.penup()
    ui.goto(x1, y1)
    ui.pendown()
    ui.color(color)
    ui.pensize(2)
    ui.goto(x2, y2)
    ui.penup()

# ==================================================
# 4. MEMBUAT KEPALA ULAR
# ==================================================

head = turtle.Turtle()
head.shape("circle")
head.color("#22c55e")
head.shapesize(1.0)
head.penup()
head.speed(0)

# Mata ular
eyes = []

for i in range(2):
    eye = turtle.Turtle()
    eye.shape("circle")
    eye.color("white")
    eye.shapesize(0.23)
    eye.penup()
    eye.speed(0)
    eyes.append(eye)

# Pupil
pupils = []

for i in range(2):
    pupil = turtle.Turtle()
    pupil.shape("circle")
    pupil.color("#111827")
    pupil.shapesize(0.11)
    pupil.penup()
    pupil.speed(0)
    pupils.append(pupil)

# ==================================================
# 5. MAKANAN
# ==================================================

food = turtle.Turtle()
food.shape("circle")
food.color("#fb7185")
food.shapesize(0.85)
food.penup()
food.speed(0)

# ==================================================
# 6. MEMBUAT TUBUH ULAR
# ==================================================

def create_body():
    part = turtle.Turtle()
    part.shape("circle")
    part.color("#86efac")
    part.shapesize(0.85)
    part.penup()
    part.speed(0)

    body_parts.append(part)

def draw_snake():

    while len(body_parts) < len(snake) - 1:
        create_body()

    head.goto(snake[0])
    head.showturtle()

    for i, part in enumerate(body_parts):

        if i < len(snake) - 1:
            part.goto(snake[i + 1])
            part.showturtle()
        else:
            part.hideturtle()

    update_eyes()

def update_eyes():

    x, y = snake[0]

    if direction == "up":
        positions = [(-5, 5), (5, 5)]

    elif direction == "down":
        positions = [(-5, -5), (5, -5)]

    elif direction == "left":
        positions = [(-5, 5), (-5, -5)]

    elif direction == "right":
        positions = [(5, 5), (5, -5)]

    else:
        positions = [(-5, 5), (5, 5)]

    for i in range(2):

        px = x + positions[i][0]
        py = y + positions[i][1]

        eyes[i].goto(px, py)
        pupils[i].goto(px, py)

        eyes[i].showturtle()
        pupils[i].showturtle()

# ==================================================
# 7. RESET ULAR
# ==================================================

def reset_snake():

    global snake, direction, next_direction

    snake = [
        (0, 0),
        (-20, 0),
        (-40, 0)
    ]

    direction = "stop"
    next_direction = "stop"

    for part in body_parts:
        part.hideturtle()

    for eye in eyes:
        eye.hideturtle()

    for pupil in pupils:
        pupil.hideturtle()

    head.showturtle()
    draw_snake()

# ==================================================
# 8. POSISI MAKANAN ACAK
# ==================================================

def move_food():

    available = []

    for x in range(-16, 17):
        for y in range(-11, 12):

            position = (x * GRID, y * GRID)

            if position not in snake:
                available.append(position)

    if available:
        food.goto(random.choice(available))
        food.showturtle()

# ==================================================
# 9. PAPAN SKOR
# ==================================================

def draw_scoreboard():

    ui.clear()

    write_text(
        0, 320,
        "S N A K E   G A M E",
        23, "#86efac"
    )

    write_text(
        -225, 275,
        f"SCORE: {score}",
        16, "#facc15"
    )

    write_text(
        0, 275,
        f"BEST: {high_score}",
        16, "#60a5fa"
    )

    write_text(
        225, 275,
        f"LIVES: {lives}",
        16, "#fb7185"
    )

    # Area permainan
    draw_line(-360, 250, 360, 250)
    draw_line(-350, -260, 350, -260)
    draw_line(-350, 240, -350, -260)
    draw_line(350, 240, 350, -260)

    # Petunjuk kontrol
    write_text(
        -220, -315,
        "SPACE: PAUSE",
        12, "#93c5fd"
    )

    write_text(
        0, -315,
        "R: RESTART",
        12, "#93c5fd"
    )

    write_text(
        220, -315,
        "M: MENU",
        12, "#93c5fd"
    )

# ==================================================
# 10. MEMBERSIHKAN TAMPILAN
# ==================================================

def hide_game_objects():

    head.hideturtle()
    food.hideturtle()

    for part in body_parts:
        part.hideturtle()

    for eye in eyes:
        eye.hideturtle()

    for pupil in pupils:
        pupil.hideturtle()

# ==================================================
# 11. MENU UTAMA
# ==================================================

def show_menu():

    global game_state

    game_state = "menu"

    hide_game_objects()
    ui.clear()

    write_text(
        0, 140,
        "SNAKE GAME",
        40, "#86efac"
    )

    write_text(
        0, 85,
        "CLASSIC ARCADE GAME",
        15, "#93c5fd"
    )

    write_text(
        0, 0,
        "▶  MULAI GAME",
        26, "#facc15"
    )

    write_text(
        0, -65,
        "Kumpulkan makanan dan hindari tabrakan!",
        14
    )

    write_text(
        0, -115,
        "WASD / TOMBOL PANAH",
        14, "#86efac"
    )

    write_text(
        0, -185,
        "Klik MULAI atau tekan ENTER",
        15, "#facc15"
    )

    screen.update()

# ==================================================
# 12. MEMULAI GAME
# ==================================================

def start_game():

    global score, lives, speed
    global game_state

    if game_state == "playing":
        return

    score = 0
    lives = 3
    speed = INITIAL_SPEED

    game_state = "playing"

    reset_snake()
    move_food()
    food.showturtle()

    draw_scoreboard()
    screen.update()

    # Mulai satu loop permainan
    screen.ontimer(game_loop, speed)

# ==================================================
# 13. KONTROL ARAH
# ==================================================

def set_direction(new_direction):

    global next_direction

    if game_state != "playing":
        return

    opposites = {
        "up": "down",
        "down": "up",
        "left": "right",
        "right": "left"
    }

    if new_direction == opposites.get(direction):
        return

    if new_direction == opposites.get(next_direction):
        return

    next_direction = new_direction

def move_up():
    set_direction("up")

def move_down():
    set_direction("down")

def move_left():
    set_direction("left")

def move_right():
    set_direction("right")

# ==================================================
# 14. GAME OVER
# ==================================================

def game_over():

    global game_state

    game_state = "over"

    hide_game_objects()
    ui.clear()

    write_text(
        0, 100,
        "GAME OVER!",
        40, "#fb7185"
    )

    write_text(
        0, 35,
        f"FINAL SCORE: {score}",
        22, "#facc15"
    )

    write_text(
        0, -30,
        "R = MAIN LAGI",
        18
    )

    write_text(
        0, -80,
        "M = MENU UTAMA",
        16
    )

    write_text(
        0, -130,
        "ESC = KELUAR",
        14
    )

    screen.update()

# ==================================================
# 15. KEHILANGAN NYAWA
# ==================================================

def lose_life():

    global lives, direction, next_direction

    lives -= 1

    if lives <= 0:
        game_over()
        return

    reset_snake()
    move_food()

    draw_scoreboard()
    screen.update()

    direction = "stop"
    next_direction = "stop"

    screen.ontimer(game_loop, 800)

# ==================================================
# 16. LOGIKA GERAKAN ULAR
# ==================================================

def game_loop():

    global score, high_score
    global speed, direction, next_direction

    if game_state != "playing":
        return

    if next_direction != "stop":
        direction = next_direction

    if direction == "stop":
        screen.ontimer(game_loop, speed)
        return

    x, y = snake[0]

    if direction == "up":
        y += GRID

    elif direction == "down":
        y -= GRID

    elif direction == "left":
        x -= GRID

    elif direction == "right":
        x += GRID

    new_position = (x, y)

    # Cek tabrakan dinding
    if (
        x < -340 or x > 340 or
        y < -240 or y > 240
    ):
        lose_life()
        return

    eating = new_position == food.position()

    # Cek tabrakan tubuh
    body_to_check = snake if eating else snake[:-1]

    if new_position in body_to_check:
        lose_life()
        return

    # Perbarui posisi ular
    snake.insert(0, new_position)

    if eating:

        score += 10
        high_score = max(score, high_score)

        speed = max(
            MIN_SPEED,
            speed - 3
        )

        move_food()

    else:
        snake.pop()

    draw_snake()
    draw_scoreboard()

    screen.update()

    # Hanya satu jadwal loop berikutnya
    screen.ontimer(game_loop, speed)

# ==================================================
# 17. JEDA
# ==================================================

def pause_game():

    global game_state

    if game_state != "playing":
        return

    game_state = "paused"

    ui.clear()

    write_text(
        0, 30,
        "GAME PAUSED",
        32, "#facc15"
    )

    write_text(
        0, -30,
        "Tekan P untuk melanjutkan",
        16
    )

    screen.update()

def resume_game():

    global game_state

    if game_state != "paused":
        return

    game_state = "playing"

    draw_scoreboard()
    screen.update()

    screen.ontimer(game_loop, speed)

# ==================================================
# 18. RESTART
# ==================================================

def restart_game():

    if game_state == "menu":
        return

    start_game()

# ==================================================
# 19. KEMBALI KE MENU
# ==================================================

def return_menu():

    if game_state == "menu":
        return

    show_menu()

# ==================================================
# 20. TOMBOL MOUSE
# ==================================================

def mouse_click(x, y):

    if game_state == "menu":

        if -45 < y < 40:
            start_game()

    elif game_state == "playing":

        if y < -285:

            if x < -100:
                pause_game()

            elif x < 100:
                restart_game()

            else:
                return_menu()

    elif game_state == "over":

        if -55 < y < -10:
            restart_game()

        elif -105 < y <= -55:
            return_menu()

# ==================================================
# 21. KONTROL KEYBOARD
# ==================================================

screen.listen()

screen.onkeypress(move_up, "Up")
screen.onkeypress(move_down, "Down")
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")

screen.onkeypress(move_up, "w")
screen.onkeypress(move_down, "s")
screen.onkeypress(move_left, "a")
screen.onkeypress(move_right, "d")

screen.onkeypress(start_game, "Return")
screen.onkeypress(pause_game, "space")
screen.onkeypress(resume_game, "p")
screen.onkeypress(restart_game, "r")
screen.onkeypress(return_menu, "m")
screen.onkeypress(screen.bye, "Escape")

screen.onclick(mouse_click)

# ==================================================
# 22. MENJALANKAN PROGRAM
# ==================================================

show_menu()
screen.mainloop()
