import turtle
import random
import math

# --- Ekran ---
screen = turtle.Screen()
screen.title("Catch the Turtle")
screen.bgcolor("black")
screen.setup(width=800, height=600)

# --- Oyun durumları ---
game_over = False
score = 0

# --- Sayaç yazısı ---
timer_turtle = turtle.Turtle()
timer_turtle.hideturtle()
timer_turtle.color("white")
timer_turtle.penup()
timer_turtle.goto(0, 270)  # üst merkez

# --- Skor yazısı ---
score_writer = turtle.Turtle()
score_writer.hideturtle()
score_writer.color("white")
score_writer.penup()
score_writer.goto(0, 240)

def update_score():
    score_writer.clear()
    score_writer.write(f"Puan: {score}", align="center", font=("Arial", 16, "normal"))

update_score()

# --- Kaplumbağa (hedef) ---
runner = turtle.Turtle()
runner.shape("turtle")
runner.color("green")
runner.penup()
runner.speed(0)   # anında hareket

# Rastgele güvenli konum (ekran içinde)
MIN_X, MAX_X = -350, 350
MIN_Y, MAX_Y = -250, 250

def random_jump():
    new_x = random.randint(MIN_X, MAX_X)
    new_y = random.randint(MIN_Y, MAX_Y)
    runner.goto(new_x, new_y)

# --- Yaklaşınca kaçma ---
def mouse_move(x, y):
    if game_over:
        return
    tx, ty = runner.position()
    if math.hypot(x - tx, y - ty) < 10:  # 80 px yaklaşınca
        runner.color(random.choice(["green","yellowgreen","mediumseagreen","lime","palegreen"]))
        random_jump()

# Tkinter motion event'ini turtle koordinatlarına çevirerek bağla
canvas = screen.getcanvas()
canvas.bind(
    "<Motion>",
    lambda event: mouse_move(event.x - screen.window_width()/2,
                             screen.window_height()/2 - event.y)
)

# --- Tıklayınca puan kazan ---
HIT_RADIUS = 25

def on_click(x, y):
    global score
    if game_over:
        return
    tx, ty = runner.position()
    if math.hypot(x - tx, y - ty) <= HIT_RADIUS:
        score += 1
        update_score()
        runner.color(random.choice(["red","orange","deepskyblue","violet","gold","turquoise"]))
        random_jump()

screen.onscreenclick(on_click)

# --- Geri sayım (saniye cinsinden) ---
time_left = 90  # burayı 90 yaparsan 90 sn olur

def update_timer_text(msg):
    timer_turtle.clear()
    timer_turtle.write(msg, align="center", font=("Arial", 14, "normal"))

def countdown():
    global time_left, game_over
    if game_over:
        return

    if time_left > 0:
        update_timer_text(f"Kalan Süre: {time_left} sn")
        time_left -= 1
        screen.ontimer(countdown, 1000)   # 1 saniye sonra tekrar
    else:
        # Oyun bitti
        game_over = True
        update_timer_text("Süre Doldu ⏰")
        screen.bgcolor("red")
        # Mouse hareketini ve tıklamayı kapat
        canvas.unbind("<Motion>")
        screen.onscreenclick(lambda *_: None)
        # Final skoru göster
        score_writer.goto(0, 0)
        score_writer.write(f"Oyun Bitti! Skor: {score}",
                           align="center", font=("Arial", 20, "bold"))

# Başlangıç yerini rastgele ayarla ve sayaç başlat
random_jump()
countdown()

turtle.done()

