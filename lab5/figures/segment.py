from icon_kit import Grid
from .base import Figure, register, style, LINE_COLOR


@register
class Segment(Figure):
    code = "segment"
    title = "Лінія"
    hint = "Намалювати лінію"
    order = 20

    def paint_line(self, canvas, p, q, final, tag):
        canvas.create_line(*p, *q, fill=LINE_COLOR, tags=tag, **style(final))

    def draw(self, canvas, final, tag):
        self.paint_line(canvas, self.first, self.second, final, tag)

    @classmethod
    def make_icon(cls):
        g = Grid()
        g.line(3, 20, 20, 3)
        g.line(3, 19, 19, 3)
        return g.to_image()
