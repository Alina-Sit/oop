import tkinter as tk
from tkinter import ttk

from window_tools import make_dialog, make_buttons

GROUPS = ["ІМ-51", "ІМ-52", "ІМ-53", "ІМ-54", "ІМ-55",
          "ІП-51", "ІП-52", "ІП-53", "ІПС-51", "ІС-51"]


def ask_group(master):
    result = {"group": None}
    win = make_dialog(master, "Робота1", 300, 280)

    ttk.Label(win, text="Оберіть групу:").pack(pady=(14, 6))
    box = tk.Listbox(win, height=7, exportselection=False)
    for name in GROUPS:
        box.insert("end", name)
    box.pack(padx=16, fill="x")

    def accept():
        picked = box.curselection()
        if picked:
            result["group"] = box.get(picked[0])
            win.destroy()

    yes = make_buttons(win, accept, win.destroy)
    yes.state(["disabled"])
    box.bind("<<ListboxSelect>>", lambda event: yes.state(["!disabled"]))
    box.bind("<Double-Button-1>", lambda event: accept())
    win.bind("<Escape>", lambda event: win.destroy())

    win.wait_window()
    return result["group"]
