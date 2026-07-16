import tkinter as tk

# ---------------- WINDOW ---------------- #

root = tk.Tk()
root.title("DRDO Defence Command Center")
root.geometry("1000x700")
root.configure(bg="#111111")

# ---------------- HEADER ---------------- #

header = tk.Label(
    root,
    text="DRDO DEFENCE COMMAND CENTER",
    bg="#1b1b1b",
    fg="lime",
    font=("Consolas",22,"bold"),
    pady=15
)

header.pack(fill="x")

# ---------------- MAIN FRAME ---------------- #

main_frame = tk.Frame(root,bg="#111111")
main_frame.pack(fill="both",expand=True,padx=15,pady=15)

# ---------------- RADAR ---------------- #

radar_frame = tk.Frame(
    main_frame,
    bg="black",
    bd=3,
    relief="ridge"
)

radar_frame.pack(side="left",fill="both",expand=True,padx=10)

radar_title = tk.Label(
    radar_frame,
    text="RADAR SCREEN",
    bg="black",
    fg="lime",
    font=("Consolas",16,"bold")
)

radar_title.pack(pady=10)

canvas = tk.Canvas(
    radar_frame,
    width=500,
    height=500,
    bg="black",
    highlightthickness=0
)

canvas.pack()

# Radar circles

canvas.create_oval(50,50,450,450,outline="lime",width=2)

canvas.create_oval(120,120,380,380,outline="lime")

canvas.create_oval(190,190,310,310,outline="lime")

canvas.create_line(250,50,250,450,fill="lime")
canvas.create_line(50,250,450,250,fill="lime")

# Center

canvas.create_oval(245,245,255,255,fill="lime",outline="lime")

# ---------------- STATUS PANEL ---------------- #

status = tk.Frame(
    main_frame,
    bg="#202020",
    width=280,
    bd=3,
    relief="ridge"
)

status.pack(side="right",fill="y")

title = tk.Label(
    status,
    text="MISSION STATUS",
    bg="#202020",
    fg="cyan",
    font=("Consolas",16,"bold")
)

title.pack(pady=15)

labels = [

"Radar : ONLINE",

"GPS : ONLINE",

"Fuel : 100%",

"Enemy : NONE",

"Missile : READY"

]

for item in labels:

    tk.Label(
        status,
        text=item,
        bg="#202020",
        fg="white",
        font=("Consolas",13)
    ).pack(anchor="w",padx=20,pady=6)

# Buttons

tk.Button(
    status,
    text="SCAN",
    bg="green",
    fg="white",
    width=20
).pack(pady=15)

tk.Button(
    status,
    text="LOCK TARGET",
    bg="orange",
    fg="black",
    width=20
).pack()

tk.Button(
    status,
    text="LAUNCH",
    bg="red",
    fg="white",
    width=20
).pack(pady=15)

# ---------------- LOG ---------------- #

log = tk.Text(
    root,
    height=8,
    bg="black",
    fg="lime",
    font=("Consolas",11)
)

log.pack(fill="x")

log.insert("end","[SYSTEM] Defence Console Started...\n")
log.insert("end","[SYSTEM] Radar Online.\n")
log.insert("end","[SYSTEM] GPS Connected.\n")

root.mainloop()