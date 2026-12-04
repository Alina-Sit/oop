import tkinter as tk

SIZE = 24
INK = "#000000"
PINK = "#ffc0cb"


def _blank():
    return [[None] * SIZE for _ in range(SIZE)]


def _to_image(grid):
    img = tk.PhotoImage(width=SIZE, height=SIZE)
    for y, row in enumerate(grid):
        for x, color in enumerate(row):
            if color is None:
                img.transparency_set(x, y, True)
            else:
                img.put(color, (x, y))
    return img


def dot_icon():
    g = _blank()
    c = SIZE // 2
    for y in range(SIZE):
        for x in range(SIZE):
            if (x - c) ** 2 + (y - c) ** 2 <= 16:
                g[y][x] = INK
    return _to_image(g)


def line_icon():
    g = _blank()
    for i in range(3, 21):
        g[SIZE - 1 - i][i] = INK
        g[SIZE - 2 - i][i] = INK
    return _to_image(g)


def box_icon():
    g = _blank()
    for x in range(3, 21):
        g[6][x] = g[17][x] = INK
    for y in range(6, 18):
        g[y][3] = g[y][20] = INK
    return _to_image(g)


def oval_icon():
    g = _blank()
    cx, cy = 11.5, 11.5
    for y in range(SIZE):
        for x in range(SIZE):
            v = ((x - cx) / 9.5) ** 2 + ((y - cy) / 6.5) ** 2
            if v <= 0.72:
                g[y][x] = PINK
            elif v <= 1.0:
                g[y][x] = INK
    return _to_image(g)


def make_all():
    return [dot_icon(), line_icon(), box_icon(), oval_icon()]
