from icon_kit import Grid
from .base import Figure, register, style, LINE_COLOR, FILL_COLOR


@register
class Oval(Figure):
    code = "oval"
    title = "Еліпс"
    hint = "Намалювати еліпс"
    order = 40

    def bounds(self):
        cx, cy = self.first
        dx = abs(self.second[0] - cx)
        dy = abs(self.second[1] - cy)
        return cx - dx, cy - dy, cx + dx, cy + dy

    def paint_oval(self, canvas, box, final, tag):
        canvas.create_oval(*box, outline=LINE_COLOR,
                           fill=FILL_COLOR if final else "",
                           tags=tag, **style(final))

    def draw(self, canvas, final, tag):
        self.paint_oval(canvas, self.bounds(), final, tag)

    @classmethod
    def make_icon(cls):
        g = Grid()
        g.ellipse(11.5, 11.5, 9.5, 6.5)
        return g.to_image()
