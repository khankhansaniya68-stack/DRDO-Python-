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

angle = 0
enemy_pos = (200, 200)
locked = False


# 🌀 Radar rotation
def animate_radar():
    global angle

    x = 250 + 180 * math.cos(math.radians(angle))
    y = 250 + 180 * math.sin(math.radians(angle))

    canvas.coords(radar_line, 250, 250, x, y)

    # 💡 Scan pulse effect (ring flash)
    if angle % 60 == 0:
        canvas.create_oval(200, 200, 300, 300, outline="lime", width=1)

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

    # 💥 Detection flash
    canvas.itemconfig(enemy, fill="red")

    root.after(1000, move_enemy)


# 🎯 Lock Target
def lock_target():
    global locked

    locked = True

    x, y = enemy_pos

    # Highlight enemy
    canvas.coords(enemy, x-5, y-5, x+15, y+15)
    canvas.itemconfig(enemy, fill="yellow")


# 🔘 Button
btn = tk.Button(
    root,
    text="LOCK TARGET",
    command=lock_target,
    bg="black",
    fg="lime",
    font=("Consolas", 12, "bold")
)
btn.pack(pady=10)

# Status panel
panel = tk.Frame(root, bg="black")
panel.pack(pady=10)

status = tk.Label(
    panel,
    text="Mission Status: ACTIVE\nRadar: SCANNING\nEnemy: TRACKING...",
    font=("Consolas", 12),
    fg="white",
    bg="black",
    justify="left"
)
status.pack()

animate_radar()
move_enemy()

root.mainloop()