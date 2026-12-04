import math
import sys
import tkinter as tk

from messenger import Inbox

CLIP_HEADER = "OOP-LAB6-VECTOR"
LEFT, RIGHT, TOP, BOTTOM = 60, 20, 36, 40


def nice_step(span, wanted=6):
    raw = span / wanted
    power = 10 ** math.floor(math.log10(raw))
    for factor in (1, 2, 5, 10):
        if raw <= factor * power:
            return factor * power
    return 10 * power


def ticks(low, high, wanted=6):
    step = nice_step(high - low, wanted)
    value = math.ceil(low / step) * step
    result = []
    while value <= high + step * 1e-9:
        result.append(round(value, 10))
        value += step
    return result


def format_tick(value):
    return ("%g" % value) if abs(value) < 1e6 else ("%.1e" % value)


class Object3(tk.Tk):
    def __init__(self, inbox):
        super().__init__()
        self.title("Object3")
        self.geometry("640x420+600+20")
        self.inbox = inbox
        self.values = []
        self.note = ""

        self.canvas = tk.Canvas(self, bg="white", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda event: self.redraw())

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
        if kind == "plot":
            return ("done", self.read_clipboard())
        if kind == "place":
            self.place(*message[1:])
            return ("done", 0)
        if kind == "quit":
            self.after(100, self.finish)
            return ("bye", 0)
        return ("error", "unknown message")

    def read_clipboard(self):
        try:
            lines = self.clipboard_get().split("\n")
            if lines[0].strip() != CLIP_HEADER:
                raise ValueError
            self.values = [float(line.replace(",", ".")) for line in lines[1:] if line.strip()]
            self.note = ""
        except (tk.TclError, ValueError):
            self.values = []
            self.note = "У буфері обміну немає вектора"
        self.redraw()
        return len(self.values)

    def place(self, x, y, width, height):
        self.geometry("%dx%d+%d+%d" % (width, height, x, y))
        self.attributes("-topmost", True)
        self.after(300, lambda: self.attributes("-topmost", False))

    def redraw(self):
        c = self.canvas
        c.delete("all")
        w, h = c.winfo_width(), c.winfo_height()
        if w < 120 or h < 100:
            return
        if not self.values:
            c.create_text(w / 2, h / 2, text=self.note or "Очікування даних", fill="gray")
            return

        n = len(self.values)
        x_low, x_high = 0, max(n - 1, 1)
        y_low, y_high = min(self.values), max(self.values)
        if y_low == y_high:
            y_low, y_high = y_low - 1, y_high + 1
        pad = (y_high - y_low) * 0.05
        y_low, y_high = y_low - pad, y_high + pad

        def px(x):
            return LEFT + (x - x_low) / (x_high - x_low) * (w - LEFT - RIGHT)

        def py(y):
            return h - BOTTOM - (y - y_low) / (y_high - y_low) * (h - TOP - BOTTOM)

        for t in ticks(x_low, x_high, 8):
            c.create_line(px(t), TOP, px(t), h - BOTTOM, fill="#e6e6e6")
            c.create_line(px(t), h - BOTTOM, px(t), h - BOTTOM + 4)
            c.create_text(px(t), h - BOTTOM + 14, text=format_tick(t), font=("Segoe UI", 8))
        for t in ticks(y_low, y_high, 6):
            c.create_line(LEFT, py(t), w - RIGHT, py(t), fill="#e6e6e6")
            c.create_line(LEFT - 4, py(t), LEFT, py(t))
            c.create_text(LEFT - 8, py(t), text=format_tick(t), anchor="e", font=("Segoe UI", 8))
        c.create_line(LEFT, TOP, LEFT, h - BOTTOM, width=2)
        c.create_line(LEFT, h - BOTTOM, w - RIGHT, h - BOTTOM, width=2)
        c.create_text(w / 2, 14, text="y = f(x),  x - номер елемента вектора", font=("Segoe UI", 10, "bold"))
        c.create_text(w - RIGHT, h - 10, text="x", anchor="e")
        c.create_text(14, TOP - 12, text="y", anchor="w")

        points = []
        for i, v in enumerate(self.values):
            points += [px(i), py(v)]
        if n > 1:
            c.create_line(*points, fill="#1a56c4", width=2)
        if n <= 60:
            for i in range(n):
                x, y = points[2 * i], points[2 * i + 1]
                c.create_oval(x - 3, y - 3, x + 3, y + 3, fill="#1a56c4", outline="")

    def finish(self):
        self.inbox.close()
        self.destroy()


if __name__ == "__main__":
    try:
        box = Inbox("object3")
    except OSError:
        sys.exit(0)
    Object3(box).mainloop()
