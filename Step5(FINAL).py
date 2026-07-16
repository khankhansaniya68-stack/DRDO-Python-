import tkinter as tk
import random
import math

root = tk.Tk()
root.title("DRDO Defence Command Center")
root.geometry("900x600")
root.config(bg="black")

# ---------------- HEADER ----------------
header = tk.Label(
    root,
    text="DRDO DEFENCE COMMAND CENTER",
    font=("Consolas", 18, "bold"),
    fg="lime",
    bg="black"
)
header.pack(pady=10)

# ---------------- CANVAS ----------------
canvas = tk.Canvas(root, width=500, height=450, bg="black", highlightthickness=0)
canvas.pack()

# Radar circles
canvas.create_oval(50, 50, 450, 450, outline="lime", width=2)
canvas.create_oval(100, 100, 400, 400, outline="green", width=1)
canvas.create_oval(150, 150, 350, 350, outline="green", width=1)

canvas.create_oval(245, 245, 255, 255, fill="red")

radar_line = canvas.create_line(250, 250, 250, 50, fill="lime", width=2)

# ---------------- GAME VARIABLES ----------------
angle = 0
score = 0
fuel = 100

enemies = []
enemy_positions = []

locked_index = None
missile = canvas.create_oval(0, 0, 0, 0, fill="cyan")

# ---------------- CREATE MULTIPLE ENEMIES ----------------
def spawn_enemies():
    global enemies, enemy_positions

    for i in range(5):
        x = random.randint(120, 380)
        y = random.randint(120, 380)

        enemy = canvas.create_oval(x, y, x+10, y+10, fill="red")
        enemies.append(enemy)
        enemy_positions.append([x, y])


# ---------------- RADAR ANIMATION ----------------
def animate_radar():
    global angle

    x = 250 + 180 * math.cos(math.radians(angle))
    y = 250 + 180 * math.sin(math.radians(angle))

    canvas.coords(radar_line, 250, 250, x, y)

    angle = (angle + 5) % 360
    root.after(30, animate_radar)


# ---------------- ENEMY MOVEMENT ----------------
def move_enemies():
    global enemy_positions

    for i in range(len(enemy_positions)):
        if random.random() < 0.3:
            enemy_positions[i][0] = random.randint(120, 380)
            enemy_positions[i][1] = random.randint(120, 380)

        x, y = enemy_positions[i]
        canvas.coords(enemies[i], x, y, x+10, y+10)

    root.after(1000, move_enemies)


# ---------------- LOCK TARGET ----------------
def lock_target():
    global locked_index

    locked_index = random.randint(0, len(enemies)-1)
    x, y = enemy_positions[locked_index]

    canvas.itemconfig(enemies[locked_index], fill="yellow")


# ---------------- MISSILE ----------------
def launch_missile():
    global fuel

    if locked_index is None or fuel <= 0:
        return

    fuel -= 10

    mx, my = 250, 400
    ex, ey = enemy_positions[locked_index]

    canvas.coords(missile, mx, my, mx+8, my+8)

    move_missile(mx, my, ex, ey)


def move_missile(x, y, ex, ey):
    step_x = (ex - x) / 18
    step_y = (ey - y) / 18

    x += step_x
    y += step_y

    canvas.coords(missile, x, y, x+8, y+8)

    if abs(x - ex) < 10 and abs(y - ey) < 10:
        explode(ex, ey)
        return

    root.after(40, lambda: move_missile(x, y, ex, ey))


# ---------------- EXPLOSION + SCORE ----------------
def explode(x, y):
    global score, locked_index

    score += 10

    for i in range(6):
        canvas.create_oval(
            x-10*i, y-10*i,
            x+10*i, y+10*i,
            outline="orange"
        )

    if locked_index is not None:
        canvas.itemconfig(enemies[locked_index], fill="black")


# ---------------- UI PANEL ----------------
panel = tk.Frame(root, bg="black")
panel.pack(pady=10)

score_label = tk.Label(panel, text="Score: 0", fg="white", bg="black", font=("Consolas", 12))
score_label.pack()

fuel_label = tk.Label(panel, text="Fuel: 100%", fg="white", bg="black", font=("Consolas", 12))
fuel_label.pack()


# ---------------- UPDATE UI LOOP ----------------
def update_ui():
    score_label.config(text=f"Score: {score}")
    fuel_label.config(text=f"Fuel: {fuel}%")

    root.after(500, update_ui)


# ---------------- BUTTONS ----------------
btn_frame = tk.Frame(root, bg="black")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="LOCK TARGET", command=lock_target,
          bg="black", fg="lime", font=("Consolas", 12)).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="LAUNCH MISSILE", command=launch_missile,
          bg="black", fg="red", font=("Consolas", 12)).grid(row=0, column=1, padx=10)


# ---------------- START ----------------
spawn_enemies()
animate_radar()
move_enemies()
update_ui()

root.mainloop()