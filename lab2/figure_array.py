class FigureArray:
    def __init__(self, capacity):
        self._slots = [None] * capacity
        self._used = 0

    @property
    def capacity(self):
        return len(self._slots)

    @property
    def used(self):
        return self._used

    def put(self, figure):
        if self._used == len(self._slots):
            return False
        self._slots[self._used] = figure
        self._used += 1
        return True

    def __iter__(self):
        for i in range(self._used):
            yield self._slots[i]
