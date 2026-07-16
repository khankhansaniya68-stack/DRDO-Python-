import tkinter as tk
import random
import math

root = tk.Tk()
root.title("DRDO Defence Command Center")
root.geometry("900x600")
root.config(bg="black")

# Header
header = tk.Label(
    root,
    text="DRDO DEFENCE COMMAND CENTER",
    font=("Consolas", 18, "bold"),
    fg="lime",
    bg="black"
)
header.pack(pady=10)

canvas = tk.Canvas(root, width=500, height=450, bg="black", highlightthickness=0)
canvas.pack()

# Radar circles
canvas.create_oval(50, 50, 450, 450, outline="lime", width=2)
canvas.create_oval(100, 100, 400, 400, outline="green", width=1)
canvas.create_oval(150, 150, 350, 350, outline="green", width=1)

# Center
canvas.create_oval(245, 245, 255, 255, fill="red")

# Radar line
radar_line = canvas.create_line(250, 250, 250, 50, fill="lime", width=2)

# Enemy
enemy = canvas.create_oval(0, 0, 0, 0, fill="red")

# Missile (initial hidden)
missile = canvas.create_oval(0, 0, 0, 0, fill="cyan")

angle = 0
enemy_pos = (200, 200)
locked = False
firing = False


# 🌀 Radar
def animate_radar():
    global angle

    x = 250 + 180 * math.cos(math.radians(angle))
    y = 250 + 180 * math.sin(math.radians(angle))

    canvas.coords(radar_line, 250, 250, x, y)

    angle += 5
    if angle >= 360:
        angle = 0

    root.after(30, animate_radar)


# 📡 Enemy movement
def move_enemy():
    global enemy_pos, locked

    if not locked:
        x = random.randint(120, 380)
        y = random.randint(120, 380)
        enemy_pos = (x, y)
        canvas.coords(enemy, x, y, x+10, y+10)

    root.after(1000, move_enemy)


# 🎯 Lock Target
def lock_target():
    global locked

    locked = True
    x, y = enemy_pos

    canvas.coords(enemy, x-5, y-5, x+15, y+15)
    canvas.itemconfig(enemy, fill="yellow")


# 🚀 Missile Launch
def launch_missile():
    global firing

    if not locked:
        return

    firing = True

    mx, my = 250, 400
    ex, ey = enemy_pos

    # Start missile at bottom
    canvas.coords(missile, mx, my, mx+8, my+8)

    move_missile(mx, my, ex, ey)


def move_missile(x, y, ex, ey):
    global firing

    if not firing:
        return

    # Move step towards enemy
    step_x = (ex - x) / 20
    step_y = (ey - y) / 20

    x += step_x
    y += step_y

    canvas.coords(missile, x, y, x+8, y+8)

    # Hit condition
    if abs(x - ex) < 10 and abs(y - ey) < 10:
        explode(ex, ey)
        return

    root.after(50, lambda: move_missile(x, y, ex, ey))


# 💥 Explosion effect
def explode(x, y):
    global firing

    firing = False

    # Explosion circles
    for i in range(5):
        canvas.create_oval(
            x-10*i, y-10*i,
            x+10*i, y+10*i,
            outline="orange"
        )

    canvas.itemconfig(enemy, fill="black")


# 🔘 Buttons
btn_frame = tk.Frame(root, bg="black")
btn_frame.pack(pady=10)

lock_btn = tk.Button(
    btn_frame,
    text="LOCK TARGET",
    command=lock_target,
    bg="black",
    fg="lime",
    font=("Consolas", 12, "bold")
)
lock_btn.grid(row=0, column=0, padx=10)

launch_btn = tk.Button(
    btn_frame,
    text="LAUNCH MISSILE",
    command=launch_missile,
    bg="black",
    fg="red",
    font=("Consolas", 12, "bold")
)
launch_btn.grid(row=0, column=1, padx=10)


# Status panel
panel = tk.Frame(root, bg="black")
panel.pack(pady=10)

status = tk.Label(
    panel,
    text="Mission Status: READY\nRadar: ACTIVE\nWeapon: STANDBY",
    font=("Consolas", 12),
    fg="white",
    bg="black",
    justify="left"
)
status.pack()

animate_radar()
move_enemy()

root.mainloop()