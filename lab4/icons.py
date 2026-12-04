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


def _line(g, x0, y0, x1, y1):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(steps + 1):
        x = round(x0 + (x1 - x0) * i / steps)
        y = round(y0 + (y1 - y0) * i / steps)
        g[y][x] = INK


def _rect(g, x0, y0, x1, y1):
    _line(g, x0, y0, x1, y0)
    _line(g, x0, y1, x1, y1)
    _line(g, x0, y0, x0, y1)
    _line(g, x1, y0, x1, y1)


def _disc(g, cx, cy, r, inside, edge):
    for y in range(SIZE):
        for x in range(SIZE):
            d = (x - cx) ** 2 + (y - cy) ** 2
            if d <= (r - 1) ** 2:
                g[y][x] = inside
            elif d <= r * r:
                g[y][x] = edge


def dot_icon():
    g = _blank()
    _disc(g, 11, 11, 4, INK, INK)
    return _to_image(g)


def line_icon():
    g = _blank()
    _line(g, 3, 20, 20, 3)
    _line(g, 3, 19, 19, 3)
    return _to_image(g)


def box_icon():
    g = _blank()
    _rect(g, 3, 6, 20, 17)
    return _to_image(g)


def oval_icon():
    g = _blank()
    for y in range(SIZE):
        for x in range(SIZE):
            v = ((x - 11.5) / 9.5) ** 2 + ((y - 11.5) / 6.5) ** 2
            if v <= 0.72:
                g[y][x] = PINK
            elif v <= 1.0:
                g[y][x] = INK
    return _to_image(g)


def circles_icon():
    g = _blank()
    _line(g, 5, 18, 18, 5)
    _disc(g, 5, 18, 3, PINK, INK)
    _disc(g, 18, 5, 3, PINK, INK)
    return _to_image(g)


def cube_icon():
    g = _blank()
    _rect(g, 3, 9, 15, 20)
    _rect(g, 8, 4, 20, 15)
    for x, y in ((3, 9), (15, 9), (3, 20), (15, 20)):
        _line(g, x, y, x + 5, y - 5)
    return _to_image(g)


def make_all():
    return [dot_icon(), line_icon(), box_icon(), oval_icon(), circles_icon(), cube_icon()]
