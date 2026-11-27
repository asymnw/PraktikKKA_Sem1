import turtle
import time
import random

delay = 0.1
skor = 0
skor_tertinggi = 0

# Pengaturan Layar
layar = turtle.Screen()
layar.title("Game Snake - Python")
layar.bgcolor("#1e1e2e")
layar.setup(width=600, height=600)
layar.tracer(0)

# Kepala Ular
kepala = turtle.Turtle()
kepala.speed(0)
kepala.shape("square")
kepala.color("#a6e3a1")
kepala.penup()
kepala.goto(0, 0)
kepala.direction = "stop"

# Makanan Ular
makanan = turtle.Turtle()
makanan.speed(0)
makanan.shape("circle")
makanan.color("#f38ba8")
makanan.penup()
makanan.goto(0, 100)

segmen_tubuh = []

# Papan Skor
papan_skor = turtle.Turtle()
papan_skor.speed(0)
papan_skor.shape("square")
papan_skor.color("#cdd6f4")
papan_skor.penup()
papan_skor.hideturtle()
papan_skor.goto(0, 260)
papan_skor.write("Skor: 0   Skor Tertinggi: 0", align="center", font=("Consolas", 16, "bold"))

# Fungsi Kontrol Arah
def gerak_atas():
    if kepala.direction != "down":
        kepala.direction = "up"

def gerak_bawah():
    if kepala.direction != "up":
        kepala.direction = "down"

def gerak_kiri():
    if kepala.direction != "right":
        kepala.direction = "left"

def gerak_kanan():
    if kepala.direction != "left":
        kepala.direction = "right"

def bergerak():
    if kepala.direction == "up":
        kepala.sety(kepala.ycor() + 20)
    if kepala.direction == "down":
        kepala.sety(kepala.ycor() - 20)
    if kepala.direction == "left":
        kepala.setx(kepala.xcor() - 20)
    if kepala.direction == "right":
        kepala.setx(kepala.xcor() + 20)

def reset_game():
    global skor, delay
    time.sleep(0.8)
    kepala.goto(0, 0)
    kepala.direction = "stop"
    for segmen in segmen_tubuh:
        segmen.goto(1000, 1000)
    segmen_tubuh.clear()
    skor = 0
    delay = 0.1
    papan_skor.clear()
    papan_skor.write(f"Skor: {skor}   Skor Tertinggi: {skor_tertinggi}", align="center", font=("Consolas", 16, "bold"))

# Bind Tombol Keyboard (WASD & Panah)
layar.listen()
layar.onkeypress(gerak_atas, "w")
layar.onkeypress(gerak_bawah, "s")
layar.onkeypress(gerak_kiri, "a")
layar.onkeypress(gerak_kanan, "d")
layar.onkeypress(gerak_atas, "Up")
layar.onkeypress(gerak_bawah, "Down")
layar.onkeypress(gerak_kiri, "Left")
layar.onkeypress(gerak_kanan, "Right")

# Loop Utama Game
try:
    while True:
        layar.update()

        # Cek tabrakan dengan dinding
        if kepala.xcor() > 280 or kepala.xcor() < -280 or kepala.ycor() > 280 or kepala.ycor() < -280:
            reset_game()

        # Cek jika ular memakan makanan
        if kepala.distance(makanan) < 20:
            x = random.randint(-13, 13) * 20
            y = random.randint(-13, 13) * 20
            makanan.goto(x, y)

            # Tambah panjang tubuh ular
            segmen_baru = turtle.Turtle()
            segmen_baru.speed(0)
            segmen_baru.shape("square")
            segmen_baru.color("#94e2d5")
            segmen_baru.penup()
            segmen_tubuh.append(segmen_baru)

            delay = max(0.04, delay - 0.002)
            skor += 10
            if skor > skor_tertinggi:
                skor_tertinggi = skor

            papan_skor.clear()
            papan_skor.write(f"Skor: {skor}   Skor Tertinggi: {skor_tertinggi}", align="center", font=("Consolas", 16, "bold"))

        # Gerakkan tubuh mengikuti kepala dari belakang ke depan
        for index in range(len(segmen_tubuh) - 1, 0, -1):
            x = segmen_tubuh[index - 1].xcor()
            y = segmen_tubuh[index - 1].ycor()
            segmen_tubuh[index].goto(x, y)

        if len(segmen_tubuh) > 0:
            segmen_tubuh[0].goto(kepala.xcor(), kepala.ycor())

        bergerak()

        # Cek tabrakan dengan tubuh sendiri
        for segmen in segmen_tubuh:
            if segmen.distance(kepala) < 20:
                reset_game()

        time.sleep(delay)
except turtle.Terminator:
    pass
