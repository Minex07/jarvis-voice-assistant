import tkinter as tk
import random
import math

root = tk.Tk()
root.title("Circle")
latime = 400
inaltime = 400
canvas = tk.Canvas(root, width = latime, height = inaltime, bg="#021e40")
canvas.pack()

cx = latime // 2
cy = inaltime // 2
r = 150
w = 6
# Inele si arce
i = r
j = w
angle = []
len_arc = []
for x in range(2) :
    canvas.create_oval(cx - i, cy - i, cx + i, cy + i, outline="#2972ca", width = j)
    i -= 25
    angle.append(random.randint(0, 360))
    len_arc.append(random.randint(90, 210))
    canvas.create_arc(cx - i, cy - i, cx + i, cy + i, start = angle[x], extent = len_arc[x], style = "arc", outline ="#a4d8e4", width = j)
    i -= 25
    j -= 3

canvas.create_text(cx, cy, text="J.A.R.V.I.S", fill="#2972ca", font=("Consolas", 16, "bold"))

tick_angle = 360 / 30
r_tickin = 105
r_tickout =120
for k in range(30): 
    rad = math.radians(tick_angle * k)
    canvas.create_line(cx + r_tickin * math.cos(rad), cy + r_tickin * math.sin(rad), cx + r_tickout * math.cos(rad), cy + r_tickout * math.sin(rad), fill = "#6a9199", width=2)

root.mainloop()
