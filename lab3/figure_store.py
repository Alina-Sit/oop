MAX_FIGURES = 128


class FigureStore:
    def __init__(self):
        self._cells = [None] * MAX_FIGURES
        self._count = 0

    @property
    def count(self):
        return self._count

    def add(self, figure):
        if self._count >= MAX_FIGURES:
            return False
        self._cells[self._count] = figure
        self._count += 1
        return True

    def __iter__(self):
        for i in range(self._count):
            yield self._cells[i]
