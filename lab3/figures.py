from abc import ABC, abstractmethod

LINE_COLOR = "black"
ELLIPSE_FILL = "pink"


class Figure(ABC):
    title = ""
    hint = ""

    def __init__(self):
        self.first = (0, 0)
        self.second = (0, 0)

    def begin(self, x, y):
        self.first = (x, y)
        self.second = (x, y)

    def stretch(self, x, y):
        self.second = (x, y)

    def sketch(self, canvas, tag="rubber"):
        canvas.delete(tag)
        self.draw(canvas, False, tag)

    def show(self, canvas, tag="figure"):
        self.draw(canvas, True, tag)

    @abstractmethod
    def draw(self, canvas, final, tag):
        pass


class Dot(Figure):
    title = "Крапка"
    hint = "Намалювати крапку"
    RADIUS = 3

    def draw(self, canvas, final, tag):
        if not final:
            return
        x, y = self.first
        r = self.RADIUS
        canvas.create_oval(x - r, y - r, x + r, y + r,
                           outline=LINE_COLOR, fill=LINE_COLOR, tags=tag)


class Segment(Figure):
    title = "Лінія"
    hint = "Намалювати лінію"

    def draw(self, canvas, final, tag):
        canvas.create_line(*self.first, *self.second, fill=LINE_COLOR, tags=tag)


class Box(Figure):
    title = "Прямокутник"
    hint = "Намалювати прямокутник"

    def draw(self, canvas, final, tag):
        canvas.create_rectangle(*self.first, *self.second,
                                outline=LINE_COLOR, fill="", tags=tag)


class Oval(Figure):
    title = "Еліпс"
    hint = "Намалювати еліпс"

    def bounds(self):
        cx, cy = self.first
        dx = abs(self.second[0] - cx)
        dy = abs(self.second[1] - cy)
        return cx - dx, cy - dy, cx + dx, cy + dy

    def draw(self, canvas, final, tag):
        canvas.create_oval(*self.bounds(), outline=LINE_COLOR,
                           fill=ELLIPSE_FILL if final else "", tags=tag)


ALL_FIGURES = (Dot, Segment, Box, Oval)
