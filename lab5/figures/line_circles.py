from icon_kit import Grid, PINK, INK
from .base import register
from .segment import Segment
from .oval import Oval

CIRCLE_RADIUS = 6


@register
class LineWithCircles(Segment, Oval):
    code = "circles"
    title = "Лінія з кружечками"
    hint = "Намалювати лінію з кружечками на кінцях"
    order = 50

    def bounds(self):
        (x1, y1), (x2, y2) = self.first, self.second
        r = CIRCLE_RADIUS
        return min(x1, x2) - r, min(y1, y2) - r, max(x1, x2) + r, max(y1, y2) + r

    def draw(self, canvas, final, tag):
        self.paint_line(canvas, self.first, self.second, final, tag)
        r = CIRCLE_RADIUS
        for x, y in (self.first, self.second):
            self.paint_oval(canvas, (x - r, y - r, x + r, y + r), final, tag)

    @classmethod
    def make_icon(cls):
        g = Grid()
        g.line(5, 18, 18, 5)
        g.disc(5, 18, 3, PINK, INK)
        g.disc(18, 5, 3, PINK, INK)
        return g.to_image()
