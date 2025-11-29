import turtle
import random
import time
import json
import os

# Konfigurasi UI (warna lebih kontras dan indah)
TILE_SIZE = 60
TILE_MARGIN = 6
SCREEN_WIDTH = 900
SCREEN_HEIGHT = 900
BUTTON_COLOR = "#FFFFFF"  # Putih untuk kontras
BUTTON_BORDER = "#4A90E2"  # Biru cerah
BG_COLOR = "#2C3E50"  # Biru gelap untuk kontras
TILE_BACK_COLOR = "#34495E"  # Abu gelap
TILE_FRONT_COLOR = "#ECF0F1"  # Putih abu
TEXT_COLOR = "#2C3E50"  # Biru gelap
BOX_COLOR = "#ECF0F1"  # Putih abu
BOX_BORDER = "#BDC3C7"  # Abu terang
SHADOW_COLOR = "#BDC3C7"  # Shadow untuk efek

# Setup layar (SCREEN)
screen = turtle.Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.title("Memory Game")
screen.bgcolor(BG_COLOR)
screen.tracer(0)
# Turtle general
drawer = turtle.Turtle()
drawer.hideturtle()
drawer.penup()
drawer.speed(0)
# Turtle untuk background pattern
bg_turtle = turtle.Turtle()
bg_turtle.hideturtle()
bg_turtle.penup()
bg_turtle.speed(0)


# File untuk menyimpan records
RECORDS_FILE = "memory_records.json"

def load_records():
    if os.path.exists(RECORDS_FILE):
        with open(RECORDS_FILE, 'r') as f:
            return json.load(f)
    return {"6x6": float('inf'), "8x8": float('inf'), "10x10": float('inf')}

def save_records(records):
    with open(RECORDS_FILE, 'w') as f:
        json.dump(records, f)

records = load_records()

def rounded_rect(w, h, r=15):
    drawer.pendown()
    for _ in range(2):
        drawer.forward(w - r*2)
        drawer.circle(r, 90)
        drawer.forward(h - r*2)
        drawer.circle(r, 90)
    drawer.penup()

def draw_button(x, y, text, width=180, height=60):
    # Shadow effect
    drawer.goto(x - width/2 + 3, y - height/2 - 3)
    drawer.fillcolor(SHADOW_COLOR)
    drawer.pencolor(SHADOW_COLOR)
    drawer.begin_fill()
    rounded_rect(width, height, 18)
    drawer.end_fill()

    # Main button
    drawer.goto(x - width/2, y - height/2)
    drawer.fillcolor(BUTTON_COLOR)
    drawer.pencolor(BUTTON_BORDER)
    drawer.begin_fill()
    rounded_rect(width, height, 18)
    drawer.end_fill()

    drawer.goto(x, y - 10)
    drawer.pencolor(TEXT_COLOR)
    drawer.write(text, align="center", font=("Arial", 18, "bold"))

def draw_text_box(x, y, text, width=300, height=50):
    # Shadow
    drawer.goto(x - width/2 + 2, y - height/2 - 2)
    drawer.fillcolor(SHADOW_COLOR)
    drawer.pencolor(SHADOW_COLOR)
    drawer.begin_fill()
    rounded_rect(width, height, 10)
    drawer.end_fill()
    # Main box
    drawer.goto(x - width/2, y - height/2)
    drawer.fillcolor(BOX_COLOR)
    drawer.pencolor(BOX_BORDER)
    drawer.begin_fill()
    rounded_rect(width, height, 10)
    drawer.end_fill()
    drawer.goto(x, y - 5)  # Adjust posisi teks agar lebih tengah
    drawer.pencolor(TEXT_COLOR)
    drawer.write(text, align="center", font=("Arial", 16, "bold"))

def is_click_on_button(x, y, bx, by, width=180, height=60):
    return bx - width/2 < x < bx + width/2 and by - height/2 < y < by + height/2

def draw_background_pattern():
    bg_turtle.clear()
    # Grid halus
    bg_turtle.pencolor("#34495E")
    for i in range(-450, 450, 50):
        bg_turtle.goto(i, -450)
        bg_turtle.pendown()
        bg_turtle.goto(i, 450)
        bg_turtle.penup()
        bg_turtle.goto(-450, i)
        bg_turtle.pendown()
        bg_turtle.goto(450, i)
        bg_turtle.penup()
    
    # Tambahan bintang untuk mempercantik
    bg_turtle.pencolor("#F39C12")  # Oranye
    for _ in range(20):
        x = random.randint(-400, 400)
        y = random.randint(-400, 400)
        bg_turtle.goto(x, y)
        bg_turtle.pendown()
        for _ in range(5):
            bg_turtle.forward(10)
            bg_turtle.right(144)
        bg_turtle.penup()

# Global Variables
current_level = 1
rows = 2
cols = 3
symbols = []
tiles = []
revealed = []
clicks = []
level_selected = False
game_started = False
game_finished = False
is_advanced = False
advanced_size = 0
start_time = 0
current_time = 0

# Level Selection ------------------------------------------------------
def show_level_selection():
    drawer.clear()
    draw_background_pattern()
    draw_text_box(0, 350, "Pilih Level Memory Game", width=400, height=60)
    draw_text_box(0, 300, "Temukan pasangan angka yang sama!", width=450, height=50)

    # Grid level utama
    y_start = 200
    x_start = -320
    level = 1

    for r in range(2):
        for c in range(5):
            x = x_start + c * 160
            y = y_start - r * 140
            draw_button(x, y, f"Level {level}")
            draw_text_box(x, y - 40, f"{level+1} x {level+2}", width=100, height=30)  # Bungkus dalam box
            level += 1

    # Tombol Advanced Levels
    draw_button(0, -200, "Advanced Levels", width=250)
    screen.update()

# Advanced Level Selection ---------------------------------------------
def show_advanced_selection():
    drawer.clear()
    draw_background_pattern()
    draw_text_box(0, 350, "Advanced Levels", width=400, height=60)
    draw_text_box(0, 300, "Level dengan timer dan best record!", width=450, height=50)

    draw_button(-200, 100, "6x6", width=150)
    draw_text_box(-200, 40, f"Best: {records['6x6']:.2f}s" if records['6x6'] != float('inf') else "Best: --", width=150, height=40)
    draw_button(0, 100, "8x8", width=150)
    draw_text_box(0, 40, f"Best: {records['8x8']:.2f}s" if records['8x8'] != float('inf') else "Best: --", width=150, height=40)
    draw_button(200, 100, "10x10", width=150)
    draw_text_box(200, 40, f"Best: {records['10x10']:.2f}s" if records['10x10'] != float('inf') else "Best: --", width=150, height=40)

    draw_button(0, -200, "Back to Menu", width=250)
    screen.update()

# Start Screen ---------------------------------------------------------
def show_start_screen():
    drawer.clear()
    draw_background_pattern()
    if is_advanced:
        draw_text_box(0, 100, f"Advanced Level: {advanced_size}x{advanced_size}", width=400, height=60)
        draw_text_box(0, 50, "Klik kartu untuk membaliknya dan temukan pasangan! Timer aktif.", width=550, height=50)
    else:
        draw_text_box(0, 100, f"Level {current_level}: {rows} x {cols}", width=400, height=60)
        draw_text_box(0, 50, "Klik kartu untuk membaliknya dan temukan pasangan!", width=500, height=50)

    draw_button(0, -50, "Start Game")
    draw_button(0, -140, "Back to Menu")
    screen.update()

# Finish Screen ----------------------------------------------------------
def show_finish_screen():
    global current_time
    drawer.clear()
    draw_background_pattern()
    if is_advanced:
        elapsed = time.time() - start_time
        current_time = elapsed
        is_new_record = elapsed < records[f"{advanced_size}x{advanced_size}"]
        if is_new_record:
            records[f"{advanced_size}x{advanced_size}"] = elapsed
            save_records(records)
        draw_text_box(0, 120, f"🎉 Advanced {advanced_size}x{advanced_size} Selesai!", width=500, height=60)
        draw_text_box(0, 70, f"Waktu: {elapsed:.2f}s", width=300, height=50)
        if is_new_record:
            draw_text_box(0, 20, "🎉 New Record!", width=300, height=50)
        else:
            draw_text_box(0, 20, f"Best: {records[f'{advanced_size}x{advanced_size}']:.2f}s", width=300, height=50)
    else:
        draw_text_box(0, 120, f"🎉 Level {current_level} Selesai!", width=400, height=60)
        draw_text_box(0, 70, "Bagus! Lanjutkan ke level berikutnya.", width=450, height=50)

    draw_button(-150, -40, "Retry")
    if not is_advanced and current_level < 10:
        draw_button(150, -40, "Next Level")
    draw_button(0, -140, "Back to Menu")
    screen.update()

# Tile Drawing --------------------------------------------------------------
def draw_tile(x, y, number=None):
    # Shadow untuk tile
    drawer.goto(x + 2, y - 2)
    drawer.fillcolor(SHADOW_COLOR)
    drawer.begin_fill()
    for _ in range(4):
        drawer.forward(TILE_SIZE)
        drawer.right(90)
    drawer.end_fill()

    drawer.goto(x, y)
    drawer.fillcolor(TILE_FRONT_COLOR if number is not None else TILE_BACK_COLOR)
    drawer.pencolor(BUTTON_BORDER)
    drawer.begin_fill()
    for _ in range(4):
        drawer.forward(TILE_SIZE)
        drawer.right(90)
    drawer.end_fill()

    if number is not None:
        drawer.goto(x + TILE_SIZE/2, y - TILE_SIZE + 12)
        drawer.write(str(number), align="center", font=("Arial", 18, "bold"))

def draw_board():
    if not game_started or game_finished:
        return

    drawer.clear()
    draw_background_pattern()

    offset_x = - (cols * (TILE_SIZE + TILE_MARGIN)) / 2 + TILE_SIZE/2
    offset_y = (rows * (TILE_SIZE + TILE_MARGIN)) / 2 - TILE_SIZE/2

    for r in range(rows):
        for c in range(cols):
            x = offset_x + c * (TILE_SIZE + TILE_MARGIN)
            y = offset_y - r * (TILE_SIZE + TILE_MARGIN)
            draw_tile(x, y, tiles[r][c] if revealed[r][c] else None)

    # Tampilkan timer jika advanced
    if is_advanced:
        elapsed = time.time() - start_time
        draw_text_box(0, 400, f"Time: {elapsed:.2f}s", width=200, height=40)

    screen.update()

# Utility
def get_tile(x, y):
    offset_x = - (cols * (TILE_SIZE + TILE_MARGIN)) / 2 + TILE_SIZE/2
    offset_y = (rows * (TILE_SIZE + TILE_MARGIN)) / 2 - TILE_SIZE/2

    for r in range(rows):
        for c in range(cols):
            tx = offset_x + c * (TILE_SIZE + TILE_MARGIN)
            ty = offset_y - r * (TILE_SIZE + TILE_MARGIN)
            if tx < x < tx + TILE_SIZE and ty - TILE_SIZE < y < ty:
                return (r, c)
    return None

# Game Logic -------------------------------------------------------------
def initialize_game():
    global rows, cols, symbols, tiles, revealed, clicks, game_finished, start_time

    if is_advanced:
        rows = cols = advanced_size
    else:
        rows = current_level + 1
        cols = current_level + 2

    total = rows * cols
    symbols = list(range(1, total//2 + 1)) * 2
    random.shuffle(symbols)

    tiles = [symbols[i:i+cols] for i in range(0, len(symbols), cols)]
    revealed = [[False]*cols for _ in range(rows)]
    clicks = []
    game_finished = False
    start_time = time.time()

def check_match():
    global clicks, game_finished
    r1, c1 = clicks[0]
    r2, c2 = clicks[1]

    if tiles[r1][c1] != tiles[r2][c2]:
        revealed[r1][c1] = False
        revealed[r2][c2] = False

    clicks = []
    draw_board()

    if all(all(row) for row in revealed):
        game_finished = True
        show_finish_screen()

# Click Handler ------------------------------------------------------------
def on_click(x, y):
    global level_selected, game_started, game_finished, current_level, is_advanced, advanced_size

    # LEVEL SELECTION
    if not level_selected:
        # Cek tombol level utama
        level = 1
        y_start = 200
        x_start = -320
        for r in range(2):
            for c in range(5):
                bx = x_start + c * 160
                by = y_start - r * 140
                if is_click_on_button(x, y, bx, by):
                    current_level = level
                    level_selected = True
                    is_advanced = False
                    initialize_game()
                    show_start_screen()
                    return
                level += 1
        # Cek tombol Advanced Levels
        if is_click_on_button(x, y, 0, -200, width=250):
            is_advanced = True
            level_selected = True  # Perbaikan: Set level_selected = True untuk advanced
            show_advanced_selection()
            return
        return

    # ADVANCED SELECTION
    if level_selected and not game_started and is_advanced and advanced_size == 0:
        if is_click_on_button(x, y, -200, 100, width=150):
            advanced_size = 6
        elif is_click_on_button(x, y, 0, 100, width=150):
            advanced_size = 8
        elif is_click_on_button(x, y, 200, 100, width=150):
            advanced_size = 10
        elif is_click_on_button(x, y, 0, -200, width=250):  # Back to Menu
            level_selected = False
            is_advanced = False
            show_level_selection()
            return
        else:
            return
        # Jika memilih ukuran, lanjutkan
        initialize_game()
        show_start_screen()
        return

    # START SCREEN
    if level_selected and not game_started:
        if is_click_on_button(x, y, 0, -50):  # Start Game
            game_started = True
            draw_board()
            return
        if is_click_on_button(x, y, 0, -140):  # Back to Menu
            level_selected = False
            game_started = False
            is_advanced = False
            advanced_size = 0
            show_level_selection()
            return
        return

    # GAME BOARD
    if game_started and not game_finished:
        tile = get_tile(x, y)
        if tile and not revealed[tile[0]][tile[1]] and len(clicks) < 2:
            r, c = tile
            revealed[r][c] = True
            clicks.append((r, c))
            draw_board()
            if len(clicks) == 2:
                screen.ontimer(check_match, 1000)  # Delay 1 detik untuk melihat pasangan
        return

    # FINISH SCREEN
    if game_finished:
        if is_click_on_button(x, y, -150, -40):  # Retry
            initialize_game()
            game_started = True
            draw_board()
            return
        if not is_advanced and current_level < 10 and is_click_on_button(x, y, 150, -40):  # Next Level
            current_level += 1
            initialize_game()
            game_started = True
            draw_board()
            return
        if is_click_on_button(x, y, 0, -140):  # Back to Menu
            level_selected = False
            game_started = False
            game_finished = False
            is_advanced = False
            advanced_size = 0
            show_level_selection()
            return

# Main -------------------------------------------------------------------
screen.onclick(on_click)
show_level_selection()
turtle.done()
