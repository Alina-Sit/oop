from abc import ABC, abstractmethod

LINE_COLOR = "black"
FILL_COLOR = "pink"
RUBBER_DASH = (4, 3)

_registry = []


def register(cls):
    _registry.append(cls)
    return cls


def all_figures():
    return sorted(_registry, key=lambda cls: cls.order)


def find_figure(code):
    for cls in _registry:
        if cls.code == code:
            return cls
    return None


def style(final):
    return {} if final else {"dash": RUBBER_DASH}


class Figure(ABC):
    code = ""
    title = ""
    hint = ""
    order = 0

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

    def bounds(self):
        (x1, y1), (x2, y2) = self.first, self.second
        return min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2)

    def to_line(self):
        return "%s %d %d %d %d" % ((self.code,) + self.first + self.second)

    @classmethod
    def from_values(cls, x1, y1, x2, y2):
        figure = cls()
        figure.begin(x1, y1)
        figure.stretch(x2, y2)
        return figure

    @classmethod
    def make_icon(cls):
        raise NotImplementedError

    @abstractmethod
    def draw(self, canvas, final, tag):
        pass
