import tkinter as tk
from tkinter import ttk, messagebox

trainings = [
    {"title": "Таңғы жүгіру", "duration": 30, "level": "EASY", "type": "CARDIO", "spots": 2, "active": True},
    {"title": "Күш залы", "duration": 60, "level": "HARD", "type": "STRENGTH", "spots": 0, "active": True},
    {"title": "Созылу", "duration": 45, "level": "MEDIUM", "type": "YOGA", "spots": 5, "active": False},
]


def can_join(spots, active_member):
    return spots > 0 and active_member


def refresh_table():
    selected = filter_var.get()
    for row in tree.get_children():
        tree.delete(row)
    for item in trainings:
        if selected != "ALL" and item["type"] != selected:
            continue
        status = "Жазылуға болады" if can_join(item["spots"], item["active"]) else "Жабық"
        tree.insert("", "end", values=(item["title"], f'{item["duration"]} мин', item["level"], item["type"], status))


def add_training():
    title = title_entry.get().strip()
    if not title:
        messagebox.showwarning("Қате", "Жаттығу атауын жаз.")
        return
    try:
        duration = int(duration_entry.get())
        spots = int(spots_entry.get())
    except ValueError:
        messagebox.showwarning("Қате", "Минут пен бос орын тек сан болуы керек.")
        return

    trainings.append({
        "title": title,
        "duration": duration,
        "level": level_var.get(),
        "type": type_var.get(),
        "spots": spots,
        "active": active_var.get(),
    })
    title_entry.delete(0, tk.END)
    refresh_table()


root = tk.Tk()
root.title("Спорт клубы — жаттығу кестесі")
root.geometry("680x420")

form = ttk.Frame(root, padding=10)
form.pack(fill="x")

ttk.Label(form, text="Атауы:").grid(row=0, column=0, sticky="w")
title_entry = ttk.Entry(form, width=20)
title_entry.grid(row=0, column=1, padx=4, pady=3)

ttk.Label(form, text="Минут:").grid(row=0, column=2, sticky="w")
duration_entry = ttk.Entry(form, width=8)
duration_entry.insert(0, "45")
duration_entry.grid(row=0, column=3, padx=4, pady=3)

ttk.Label(form, text="Деңгей:").grid(row=1, column=0, sticky="w")
level_var = tk.StringVar(value="MEDIUM")
ttk.Combobox(form, textvariable=level_var, values=["EASY", "MEDIUM", "HARD"], width=17, state="readonly").grid(row=1, column=1, padx=4, pady=3)

ttk.Label(form, text="Түрі:").grid(row=1, column=2, sticky="w")
type_var = tk.StringVar(value="CARDIO")
ttk.Combobox(form, textvariable=type_var, values=["CARDIO", "STRENGTH", "YOGA"], width=12, state="readonly").grid(row=1, column=3, padx=4, pady=3)

ttk.Label(form, text="Бос орын:").grid(row=2, column=0, sticky="w")
spots_entry = ttk.Entry(form, width=8)
spots_entry.insert(0, "3")
spots_entry.grid(row=2, column=1, sticky="w", padx=4, pady=3)

active_var = tk.BooleanVar(value=True)
ttk.Checkbutton(form, text="Белсенді мүше", variable=active_var).grid(row=2, column=2, columnspan=2, sticky="w")

ttk.Button(form, text="Қосу", command=add_training).grid(row=3, column=0, columnspan=4, pady=6)

filter_frame = ttk.Frame(root, padding=(10, 0))
filter_frame.pack(fill="x")
ttk.Label(filter_frame, text="Сүзгі:").pack(side="left")
filter_var = tk.StringVar(value="ALL")
filter_box = ttk.Combobox(filter_frame, textvariable=filter_var, values=["ALL", "CARDIO", "STRENGTH", "YOGA"], width=15, state="readonly")
filter_box.pack(side="left", padx=6)
filter_box.bind("<<ComboboxSelected>>", lambda e: refresh_table())

cols = ("title", "duration", "level", "type", "status")
tree = ttk.Treeview(root, columns=cols, show="headings", height=10)
for col, text in zip(cols, ["Атауы", "Уақыт", "Деңгей", "Түрі", "Жазылу"]):
    tree.heading(col, text=text)
    tree.column(col, width=125)
tree.pack(fill="both", expand=True, padx=10, pady=10)

refresh_table()
root.mainloop()
