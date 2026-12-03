from abc import ABC, abstractmethod

LINE_COLOR = "black"
BODY_COLOR = "pink"
RUBBER_DASH = (4, 3)


class Figure(ABC):
    title = ""

    def __init__(self):
        self.anchor = (0, 0)
        self.tip = (0, 0)

    def begin(self, x, y):
        self.anchor = (x, y)
        self.tip = (x, y)

    def stretch(self, x, y):
        self.tip = (x, y)

    def sketch(self, canvas, tag="rubber"):
        canvas.delete(tag)
        self.draw(canvas, False, tag)

    def show(self, canvas, tag="figure"):
        self.draw(canvas, True, tag)

    @abstractmethod
    def draw(self, canvas, final, tag):
        pass


def _style(final):
    return {} if final else {"dash": RUBBER_DASH}


class Dot(Figure):
    title = "Крапка"
    RADIUS = 3

    def draw(self, canvas, final, tag):
        if not final:
            return
        x, y = self.anchor
        r = self.RADIUS
        canvas.create_oval(x - r, y - r, x + r, y + r,
                           outline=LINE_COLOR, fill=LINE_COLOR, tags=tag)


class Segment(Figure):
    title = "Лінія"

    def draw(self, canvas, final, tag):
        canvas.create_line(*self.anchor, *self.tip,
                           fill=LINE_COLOR, tags=tag, **_style(final))


class Box(Figure):
    title = "Прямокутник"

    def corners(self):
        cx, cy = self.anchor
        dx = abs(self.tip[0] - cx)
        dy = abs(self.tip[1] - cy)
        return cx - dx, cy - dy, cx + dx, cy + dy

    def draw(self, canvas, final, tag):
        canvas.create_rectangle(*self.corners(), outline=LINE_COLOR,
                                fill=BODY_COLOR if final else "",
                                tags=tag, **_style(final))


class Oval(Figure):
    title = "Еліпс"

    def draw(self, canvas, final, tag):
        canvas.create_oval(*self.anchor, *self.tip, outline=LINE_COLOR,
                           fill="", tags=tag, **_style(final))


ALL_FIGURES = (Dot, Segment, Box, Oval)
