import tkinter as tk
from tkinter import ttk


def make_dialog(master, title, width, height):
    win = tk.Toplevel(master)
    win.title(title)
    win.resizable(False, False)
    win.transient(master)
    master.update_idletasks()
    x = master.winfo_rootx() + (master.winfo_width() - width) // 2
    y = master.winfo_rooty() + (master.winfo_height() - height) // 2
    win.geometry("%dx%d+%d+%d" % (width, height, x, y))
    win.grab_set()
    return win


def make_buttons(win, on_yes, on_no):
    bar = ttk.Frame(win)
    bar.pack(side="bottom", pady=12)
    yes = ttk.Button(bar, text="Так", width=10, command=on_yes)
    no = ttk.Button(bar, text="Відміна", width=10, command=on_no)
    yes.pack(side="left", padx=8)
    no.pack(side="left", padx=8)
    return yes
