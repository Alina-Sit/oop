import tkinter as tk

SIZE = 24
INK = "#000000"
PINK = "#ffc0cb"


class Grid:
    def __init__(self):
        self.cells = [[None] * SIZE for _ in range(SIZE)]

    def line(self, x0, y0, x1, y1, color=INK):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for i in range(steps + 1):
            x = round(x0 + (x1 - x0) * i / steps)
            y = round(y0 + (y1 - y0) * i / steps)
            self.cells[y][x] = color

    def rect(self, x0, y0, x1, y1):
        self.line(x0, y0, x1, y0)
        self.line(x0, y1, x1, y1)
        self.line(x0, y0, x0, y1)
        self.line(x1, y0, x1, y1)

    def disc(self, cx, cy, r, inside=INK, edge=INK):
        for y in range(SIZE):
            for x in range(SIZE):
                d = (x - cx) ** 2 + (y - cy) ** 2
                if d <= (r - 1) ** 2:
                    self.cells[y][x] = inside
                elif d <= r * r:
                    self.cells[y][x] = edge

    def ellipse(self, cx, cy, a, b, inside=PINK, edge=INK):
        for y in range(SIZE):
            for x in range(SIZE):
                v = ((x - cx) / a) ** 2 + ((y - cy) / b) ** 2
                if v <= 0.72:
                    self.cells[y][x] = inside
                elif v <= 1.0:
                    self.cells[y][x] = edge

    def to_image(self):
        img = tk.PhotoImage(width=SIZE, height=SIZE)
        for y, row in enumerate(self.cells):
            for x, color in enumerate(row):
                if color is None:
                    img.transparency_set(x, y, True)
                else:
                    img.put(color, (x, y))
        return img
