from abc import ABC, abstractmethod

LINE_COLOR = "black"
FILL_COLOR = "pink"
RUBBER_DASH = (4, 3)
CIRCLE_RADIUS = 6


def _style(final):
    return {} if final else {"dash": RUBBER_DASH}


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

    def paint_line(self, canvas, p, q, final, tag):
        canvas.create_line(*p, *q, fill=LINE_COLOR, tags=tag, **_style(final))

    def draw(self, canvas, final, tag):
        self.paint_line(canvas, self.first, self.second, final, tag)


class Box(Figure):
    title = "Прямокутник"
    hint = "Намалювати прямокутник"

    def paint_box(self, canvas, p, q, final, tag):
        canvas.create_rectangle(*p, *q, outline=LINE_COLOR, fill="",
                                tags=tag, **_style(final))

    def draw(self, canvas, final, tag):
        self.paint_box(canvas, self.first, self.second, final, tag)


class Oval(Figure):
    title = "Еліпс"
    hint = "Намалювати еліпс"

    def bounds(self):
        cx, cy = self.first
        dx = abs(self.second[0] - cx)
        dy = abs(self.second[1] - cy)
        return cx - dx, cy - dy, cx + dx, cy + dy

    def paint_oval(self, canvas, box, final, tag):
        canvas.create_oval(*box, outline=LINE_COLOR,
                           fill=FILL_COLOR if final else "",
                           tags=tag, **_style(final))

    def draw(self, canvas, final, tag):
        self.paint_oval(canvas, self.bounds(), final, tag)


class LineWithCircles(Segment, Oval):
    title = "Лінія з кружечками"
    hint = "Намалювати лінію з кружечками на кінцях"

    def draw(self, canvas, final, tag):
        self.paint_line(canvas, self.first, self.second, final, tag)
        r = CIRCLE_RADIUS
        for x, y in (self.first, self.second):
            self.paint_oval(canvas, (x - r, y - r, x + r, y + r), final, tag)


class Cube(Box, Segment):
    title = "Каркас куба"
    hint = "Намалювати каркас куба"

    def draw(self, canvas, final, tag):
        (x1, y1), (x2, y2) = self.first, self.second
        k = int(0.3 * min(abs(x2 - x1), abs(y2 - y1)))
        self.paint_box(canvas, (x1, y1), (x2, y2), final, tag)
        self.paint_box(canvas, (x1 + k, y1 - k), (x2 + k, y2 - k), final, tag)
        for x, y in ((x1, y1), (x2, y1), (x1, y2), (x2, y2)):
            self.paint_line(canvas, (x, y), (x + k, y - k), final, tag)


ALL_FIGURES = (Dot, Segment, Box, Oval, LineWithCircles, Cube)
