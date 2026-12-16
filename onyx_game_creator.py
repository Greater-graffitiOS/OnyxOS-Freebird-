import tkinter as tk
from tkinter import messagebox, scrolledtext

def run_game():
    code = editor.get("1.0", tk.END).strip()
    output.config(state=tk.NORMAL)
    output.delete("1.0", tk.END)
    
    # Проверка ограничений драйвера OnyxGameDriver
    if not code:
        output.insert(tk.END, "[OnyxGameDriver] ОШИБКА 224.24: Пустой код проекта. Ограничение сборки.\n")
        messagebox.showerror("OnyxGameDriver — Ошибка 224.24", "Ошибка 224.24: Невозможно скомпилировать пустой файл.\nНапишите хотя бы одну команду или объект.")
        output.config(state=tk.DISABLED)
        return

    if len(code.splitlines()) > 50:
        output.insert(tk.END, "[OnyxGameDriver] ОШИБКА 224.24: Превышен лимит строк (макс. 50 строк в версии 0.1.1).\n")
        messagebox.showerror("OnyxGameDriver — Ошибка 224.24", "Ошибка 224.24: Ограничение драйвера!\nПревышен лимит кода (50 строк) для текущего ядра OnyxOS.")
        output.config(state=tk.DISABLED)
        return

    try:
        # Проверка синтаксиса кода
        compile(code, "<onyx_game>", "exec")
        output.insert(tk.END, "[OnyxGameDriver] Проверка пройдена. Запуск игрового окна...\n")
        
        # Создание тестового окна игры
        game_win = tk.Toplevel(root)
        game_win.title("OnyxOS Game Runtime")
        game_win.geometry("400x300")
        game_win.configure(bg="#111111")
        
        canvas = tk.Canvas(game_win, width=380, height=260, bg="#1e1e2e", highlightthickness=0)
        canvas.pack(pady=15)
        
        # Передаем переменные в код пользователя
        env = {"canvas": canvas, "win": game_win, "tk": tk}
        exec(code, env)
        output.insert(tk.END, "[OK] Игра успешно запущена!\n")
    except Exception as e:
        err_msg = f"Ошибка 224.24: Ограничение / сбой драйвера создания игр!\n\nДетали: {e}"
        output.insert(tk.END, f"[OnyxGameDriver] {err_msg}\n")
        messagebox.showerror("OnyxGameDriver — Ошибка 224.24", err_msg)
    
    output.config(state=tk.DISABLED)

root = tk.Tk()
root.title("OnyxOS Game Creator 0.1.1")
root.geometry("600x480")
root.configure(bg="#181825")

lbl = tk.Label(root, text="OnyxOS Game Creator — Редактор кода игры", fg="#cdd6f4", bg="#181825", font=("Sans", 12, "bold"))
lbl.pack(pady=8)

editor = scrolledtext.ScrolledText(root, height=14, bg="#1e1e2e", fg="#a6e3a1", insertbackground="white", font=("Monospace", 11))
editor.pack(fill=tk.BOTH, padx=12, expand=True)

# Пример рабочего стартового кода
sample_code = """# Пример игры на OnyxGameDriver:
# Нарисуем игрока и цель на холсте (canvas)
player = canvas.create_rectangle(50, 100, 90, 140, fill="cyan")
canvas.create_text(190, 30, text="OnyxOS Engine v0.1.1", fill="white", font=("Sans", 14))
"""
editor.insert(tk.END, sample_code)

btn = tk.Button(root, text="▶ Собрать и запустить игру", command=run_game, bg="#89b4fa", fg="#111111", font=("Sans", 11, "bold"), pady=5)
btn.pack(pady=8)

output = scrolledtext.ScrolledText(root, height=5, bg="#11111b", fg="#f38ba8", font=("Monospace", 10), state=tk.DISABLED)
output.pack(fill=tk.X, padx=12, pady=(0, 12))

root.mainloop()
