from icon_kit import Grid
from .base import register
from .box import Box
from .segment import Segment


@register
class Cube(Box, Segment):
    code = "cube"
    title = "Каркас куба"
    hint = "Намалювати каркас куба"
    order = 60

    def shift(self):
        (x1, y1), (x2, y2) = self.first, self.second
        return int(0.3 * min(abs(x2 - x1), abs(y2 - y1)))

    def bounds(self):
        (x1, y1), (x2, y2) = self.first, self.second
        k = self.shift()
        return min(x1, x2), min(y1, y2) - k, max(x1, x2) + k, max(y1, y2)

    def draw(self, canvas, final, tag):
        (x1, y1), (x2, y2) = self.first, self.second
        k = self.shift()
        self.paint_box(canvas, (x1, y1), (x2, y2), final, tag)
        self.paint_box(canvas, (x1 + k, y1 - k), (x2 + k, y2 - k), final, tag)
        for x, y in ((x1, y1), (x2, y1), (x1, y2), (x2, y2)):
            self.paint_line(canvas, (x, y), (x + k, y - k), final, tag)

    @classmethod
    def make_icon(cls):
        g = Grid()
        g.rect(3, 9, 15, 20)
        g.rect(8, 4, 20, 15)
        for x, y in ((3, 9), (15, 9), (3, 20), (15, 20)):
            g.line(x, y, x + 5, y - 5)
        return g.to_image()
