import random
import sys
import tkinter as tk
from tkinter import ttk

from messenger import Inbox

COLUMNS = 5
CLIP_HEADER = "OOP-LAB6-VECTOR"


class Object2(tk.Tk):
    def __init__(self, inbox):
        super().__init__()
        self.title("Object2")
        self.geometry("560x360+20+300")
        self.inbox = inbox

        self.caption = tk.StringVar(value="Вектор ще не створено")
        ttk.Label(self, textvariable=self.caption, padding=6).pack(anchor="w")

        names = ["c%d" % i for i in range(COLUMNS)]
        self.table = ttk.Treeview(self, columns=names, show="headings")
        for name in names:
            self.table.heading(name, text="елемент [номер]")
            self.table.column(name, width=100, anchor="center")
        scroll = ttk.Scrollbar(self, command=self.table.yview)
        self.table.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.table.pack(fill="both", expand=True)

        self.protocol("WM_DELETE_WINDOW", self.finish)
        self.after(80, self.poll)

    def poll(self):
        while True:
            item = self.inbox.take()
            if item is None:
                break
            message, conn = item
            reply = self.handle(message)
            try:
                conn.send(reply)
            except Exception:
                pass
            conn.close()
        self.after(80, self.poll)

    def handle(self, message):
        kind = message[0]
        if kind == "generate":
            return ("done", self.generate(message[1], message[2], message[3]))
        if kind == "place":
            self.place(*message[1:])
            return ("done", 0)
        if kind == "quit":
            self.after(100, self.finish)
            return ("bye", 0)
        return ("error", "unknown message")

    def generate(self, n, low, high):
        values = [random.uniform(low, high) for _ in range(n)]
        self.table.delete(*self.table.get_children())
        for start in range(0, n, COLUMNS):
            row = ["%.3f  [%d]" % (v, start + k) for k, v in enumerate(values[start:start + COLUMNS])]
            self.table.insert("", "end", values=row)
        self.caption.set("Вектор з %d дробових чисел у діапазоні [%g; %g]" % (n, low, high))
        text = CLIP_HEADER + "\n" + "\n".join("%.6f" % v for v in values)
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update()
        return n

    def place(self, x, y, width, height):
        self.geometry("%dx%d+%d+%d" % (width, height, x, y))
        self.attributes("-topmost", True)
        self.after(300, lambda: self.attributes("-topmost", False))

    def finish(self):
        self.inbox.close()
        self.destroy()


if __name__ == "__main__":
    try:
        box = Inbox("object2")
    except OSError:
        sys.exit(0)
    Object2(box).mainloop()
