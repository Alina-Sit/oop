import tkinter as tk
from tkinter import ttk

from window_tools import make_dialog, make_buttons


def ask_text(master):
    result = {"text": None}
    win = make_dialog(master, "Робота2", 340, 140)

    ttk.Label(win, text="Введіть рядок тексту:").pack(pady=(16, 6))
    field = ttk.Entry(win, width=38)
    field.pack(padx=16)
    field.focus_set()

    def accept():
        result["text"] = field.get()
        win.destroy()

    make_buttons(win, accept, win.destroy)
    win.bind("<Return>", lambda event: accept())
    win.bind("<Escape>", lambda event: win.destroy())

    win.wait_window()
    return result["text"]
