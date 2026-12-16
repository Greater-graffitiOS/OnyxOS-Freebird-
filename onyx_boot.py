import tkinter as tk
import time

root = tk.Tk()
root.attributes("-fullscreen", True)
root.configure(bg="#0a0a0f")

W = root.winfo_screenwidth()
H = root.winfo_screenheight()

canvas = tk.Canvas(root, width=W, height=H, bg="#0a0a0f", highlightthickness=0)
canvas.pack()

# Надписи и полоса загрузки
title = canvas.create_text(W//2, H//5, text="OnyxOS Freebird 0.1.2", fill="#89b4fa", font=("Sans", 28, "bold"))
status = canvas.create_text(W//2, H - H//6, text="Инициализация ядра...", fill="#a6adc8", font=("Sans", 14))
bar_bg = canvas.create_rectangle(W//4, H - H//8, 3*W//4, H - H//8 + 14, outline="#45475a", width=2)
bar_fg = canvas.create_rectangle(W//4, H - H//8, W//4, H - H//8 + 14, fill="#a6e3a1", width=0)

ground_y = H // 2 + 60
canvas.create_line(0, ground_y, W, ground_y, fill="#313244", width=3)

# Рисуем крысу (тело, голова, ухо, хвост, глаз)
def draw_rat(x, y):
    parts = [
        canvas.create_line(x - 45, y - 10, x - 20, y - 12, fill="#f38ba8", width=3, smooth=True), # хвост
        canvas.create_oval(x - 25, y - 28, x + 20, y, fill="#7f849c", outline=""),              # тело
        canvas.create_polygon(x + 15, y - 22, x + 42, y - 10, x + 15, y - 2, fill="#9399b2"),   # мордочка
        canvas.create_oval(x + 8, y - 34, x + 22, y - 20, fill="#f38ba8", outline=""),          # ухо
        canvas.create_oval(x + 28, y - 15, x + 33, y - 10, fill="#11111b", outline="")          # глаз
    ]
    return parts

# Рисуем птицу (крылья, тело, клюв)
def draw_bird(x, y):
    return [
        canvas.create_oval(x - 20, y - 12, x + 20, y + 12, fill="#89dceb", outline=""),         # тело
        canvas.create_polygon(x - 10, y - 5, x - 35, y - 28, x + 5, y - 8, fill="#74c7ec"),     # крыло
        canvas.create_polygon(x + 18, y - 4, x + 32, y, x + 18, y + 4, fill="#f9e2af")          # клюв
    ]

rat_x = 120
rat_parts = draw_rat(rat_x, ground_y)

bird_x = W - 120
bird_y = ground_y - 180
bird_parts = draw_bird(bird_x, bird_y)

pill = None
pill_y = 0
boosted = False

total_steps = 140
for step in range(total_steps):
    # Обновление прогресс-бара
    progress = (step + 1) / total_steps
    canvas.coords(bar_fg, W//4, H - H//8, W//4 + int((W//2) * progress), H - H//8 + 14)

    # Фаза 1: Крыса медленно идёт, птица подлетает сверху
    if step < 45:
        canvas.itemconfig(status, text="Загрузка системных модулей...")
        for p in rat_parts:
            canvas.move(p, 3, 0)
        rat_x += 3
        if bird_x > rat_x + 20:
            for p in bird_parts:
                canvas.move(p, -8, 1.5)
            bird_x -= 8
            bird_y += 1.5

    # Фаза 2: Птица сбрасывает таблетку крысе
    elif step == 45:
        canvas.itemconfig(status, text="Активация ускорителя Freebird...")
        pill_y = bird_y + 15
        pill = canvas.create_oval(rat_x + 10, pill_y, rat_x + 26, pill_y + 10, fill="#a6e3a1", outline="white")

    elif 45 < step < 65:
        if pill and pill_y < ground_y - 15:
            canvas.move(pill, 0, 7)
            pill_y += 7
        # Птица улетает вверх
        for p in bird_parts:
            canvas.move(p, 10, -6)

    # Фаза 3: Крыса съедает таблетку и начинает быстро бежать
    elif step >= 65:
        if pill:
            canvas.delete(pill)
            pill = None
            canvas.itemconfig(status, text="Турбо-режим активирован! Запуск рабочего стола...")
        for p in rat_parts:
            canvas.move(p, 18, 0)
        rat_x += 18

    root.update()
    time.sleep(0.03)

root.destroy()
