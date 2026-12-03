import tkinter as tk
from tkinter import ttk

from module1 import ask_group
from module2 import ask_text


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lab1")
        self.geometry("460x240")

        self.shown = tk.StringVar(value="")
        ttk.Label(self, textvariable=self.shown, font=("Segoe UI", 16),
                  wraplength=420, anchor="center", justify="center"
                  ).pack(expand=True, fill="both", padx=20, pady=20)

        menubar = tk.Menu(self, tearoff=0)
        menubar.add_command(label="Робота1", command=self.work1)
        menubar.add_command(label="Робота2", command=self.work2)
        self.config(menu=menubar)

    def work1(self):
        group = ask_group(self)
        if group is not None:
            self.shown.set(group)

    def work2(self):
        text = ask_text(self)
        if text is not None:
            self.shown.set(text)


if __name__ == "__main__":
    MainWindow().mainloop()
