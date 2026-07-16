import tkinter as tk
import random
import math

root = tk.Tk()
root.title("DRDO Defence Command Center - FINAL")
root.geometry("950x650")
root.config(bg="black")

# ---------------- GLOBAL VARIABLES ----------------
angle = 0
score = 0
fuel = 100
game_over = False

total_targets = 6
destroyed = 0

enemies = []
enemy_positions = []
locked_index = None

# ---------------- HEADER ----------------
header = tk.Label(
    root,
    text="DRDO DEFENCE COMMAND CENTER - FINAL MODE",
    font=("Consolas", 18, "bold"),
    fg="lime",
    bg="black"
)
header.pack(pady=10)

# ---------------- CANVAS ----------------
canvas = tk.Canvas(root, width=520, height=500, bg="black", highlightthickness=0)
canvas.pack()

# Radar circles
canvas.create_oval(60, 60, 460, 460, outline="lime", width=2)
canvas.create_oval(120, 120, 400, 400, outline="green", width=1)
canvas.create_oval(170, 170, 350, 350, outline="green", width=1)

canvas.create_oval(255, 255, 265, 265, fill="red")

radar_line = canvas.create_line(260, 260, 260, 80, fill="lime", width=2)

# ---------------- ENEMIES ----------------
def spawn_enemies():
    for i in range(total_targets):
        x = random.randint(130, 380)
        y = random.randint(130, 380)

        e = canvas.create_oval(x, y, x+10, y+10, fill="red")
        enemies.append(e)
        enemy_positions.append([x, y])

# ---------------- RADAR ----------------
def animate_radar():
    global angle

    x = 260 + 180 * math.cos(math.radians(angle))
    y = 260 + 180 * math.sin(math.radians(angle))

    canvas.coords(radar_line, 260, 260, x, y)

    angle = (angle + 6) % 360
    root.after(25, animate_radar)

# ---------------- MOVE ENEMIES ----------------
def move_enemies():
    for i in range(len(enemies)):
        if random.random() < 0.4:
            enemy_positions[i][0] = random.randint(130, 380)
            enemy_positions[i][1] = random.randint(130, 380)

        x, y = enemy_positions[i]
        canvas.coords(enemies[i], x, y, x+10, y+10)

    root.after(900, move_enemies)

# ---------------- LOCK TARGET ----------------
def lock_target():
    global locked_index

    locked_index = random.randint(0, len(enemies)-1)
    x, y = enemy_positions[locked_index]

    canvas.itemconfig(enemies[locked_index], fill="yellow")

# ---------------- MISSILE ----------------
def launch_missile():
    if locked_index is None:
        return

    mx, my = 260, 420
    ex, ey = enemy_positions[locked_index]

    m = canvas.create_oval(mx, my, mx+6, my+6, fill="cyan")
    move_missile(m, mx, my, ex, ey)

def move_missile(m, x, y, ex, ey):
    step_x = (ex - x) / 15
    step_y = (ey - y) / 15

    x += step_x
    y += step_y

    canvas.coords(m, x, y, x+6, y+6)

    if abs(x - ex) < 10 and abs(y - ey) < 10:
        explode(ex, ey)
        canvas.delete(m)
        return

    root.after(40, lambda: move_missile(m, x, y, ex, ey))

# ---------------- EXPLOSION + COUNTER ----------------
def explode(x, y):
    global score, destroyed

    score += 10
    destroyed += 1

    for i in range(7):
        canvas.create_oval(
            x-10*i, y-10*i,
            x+10*i, y+10*i,
            outline="orange"
        )

    update_mission()

# ---------------- MISSION STATUS ----------------
def update_mission():
    remaining = total_targets - destroyed

    mission_label.config(
        text=f"Targets: {total_targets} | Destroyed: {destroyed} | Remaining: {remaining}"
    )

    score_label.config(text=f"Score: {score}")

# ---------------- UI ----------------
panel = tk.Frame(root, bg="black")
panel.pack(pady=10)

score_label = tk.Label(panel, text="Score: 0", fg="white", bg="black", font=("Consolas", 12))
score_label.pack()

mission_label = tk.Label(
    panel,
    text="Targets: 0 | Destroyed: 0 | Remaining: 0",
    fg="yellow",
    bg="black",
    font=("Consolas", 12)
)
mission_label.pack()

# ---------------- BUTTONS ----------------
btn_frame = tk.Frame(root, bg="black")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="LOCK TARGET", command=lock_target,
          bg="black", fg="lime", font=("Consolas", 12)).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="LAUNCH MISSILE", command=launch_missile,
          bg="black", fg="red", font=("Consolas", 12)).grid(row=0, column=1, padx=10)

# ---------------- START ----------------
spawn_enemies()
update_mission()
animate_radar()
move_enemies()

root.mainloop()