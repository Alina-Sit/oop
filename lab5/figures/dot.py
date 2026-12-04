from icon_kit import Grid
from .base import Figure, register, LINE_COLOR


@register
class Dot(Figure):
    code = "dot"
    title = "Крапка"
    hint = "Намалювати крапку"
    order = 10
    RADIUS = 3

    def bounds(self):
        x, y = self.first
        r = self.RADIUS
        return x - r, y - r, x + r, y + r

    def draw(self, canvas, final, tag):
        if not final:
            return
        canvas.create_oval(*self.bounds(), outline=LINE_COLOR,
                           fill=LINE_COLOR, tags=tag)

    @classmethod
    def make_icon(cls):
        g = Grid()
        g.disc(11, 11, 4)
        return g.to_image()
