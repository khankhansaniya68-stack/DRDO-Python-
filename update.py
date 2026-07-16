import tkinter as tk
import random
import math

# Main Window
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

# Canvas (Radar Screen)
canvas = tk.Canvas(root, width=500, height=450, bg="black", highlightthickness=0)
canvas.pack()

# Radar Circles
canvas.create_oval(50, 50, 450, 450, outline="lime", width=2)
canvas.create_oval(100, 100, 400, 400, outline="green", width=1)
canvas.create_oval(150, 150, 350, 350, outline="green", width=1)

# Center point
canvas.create_oval(245, 245, 255, 255, fill="red")

# 🔵 Enemy dot (will move)
enemy = canvas.create_oval(0, 0, 0, 0, fill="red")

# 🌀 Radar line
radar_line = canvas.create_line(250, 250, 250, 50, fill="lime", width=2)

angle = 0

# Radar Animation Function
def animate_radar():
    global angle

    # Rotate radar line
    x = 250 + 180 * math.cos(math.radians(angle))
    y = 250 + 180 * math.sin(math.radians(angle))

    canvas.coords(radar_line, 250, 250, x, y)

    angle += 5
    if angle >= 360:
        angle = 0

    root.after(30, animate_radar)


# Enemy Random Movement
def move_enemy():
    x = random.randint(120, 380)
    y = random.randint(120, 380)

    canvas.coords(enemy, x, y, x+10, y+10)

    root.after(1000, move_enemy)


# Start animations
animate_radar()
move_enemy()

# Status Panel
panel = tk.Frame(root, bg="black")
panel.pack(pady=10)

status = tk.Label(
    panel,
    text="Mission Status: ACTIVE\nRadar: SCANNING\nEnemy: DETECTING...",
    font=("Consolas", 12),
    fg="white",
    bg="black",
    justify="left"
)
status.pack()

root.mainloop()