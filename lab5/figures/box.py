from icon_kit import Grid
from .base import Figure, register, style, LINE_COLOR


@register
class Box(Figure):
    code = "box"
    title = "Прямокутник"
    hint = "Намалювати прямокутник"
    order = 30

    def paint_box(self, canvas, p, q, final, tag):
        canvas.create_rectangle(*p, *q, outline=LINE_COLOR, fill="",
                                tags=tag, **style(final))

    def draw(self, canvas, final, tag):
        self.paint_box(canvas, self.first, self.second, final, tag)

    @classmethod
    def make_icon(cls):
        g = Grid()
        g.rect(3, 6, 20, 17)
        return g.to_image()
