from figures import find_figure


class MyEditor:
    _allowed = False

    def __init__(self):
        if not MyEditor._allowed:
            raise RuntimeError("Use MyEditor.instance()")
        self.figures = []
        self.kind = None
        self.current = None
        self.selected = None
        self.listeners = []

    @staticmethod
    def instance():
        holder = MyEditor.instance
        if not hasattr(holder, "static_obj"):
            MyEditor._allowed = True
            try:
                holder.static_obj = MyEditor()
            finally:
                MyEditor._allowed = False
        return holder.static_obj

    def add_listener(self, callback):
        self.listeners.append(callback)

    def notify(self):
        for callback in self.listeners:
            callback()

    def choose(self, kind):
        self.kind = kind

    def press(self, x, y):
        if self.kind is None:
            return
        self.current = self.kind()
        self.current.begin(x, y)

    def drag(self, canvas, x, y):
        if self.current is None:
            return
        self.current.stretch(x, y)
        self.current.sketch(canvas)

    def release(self, canvas, x, y):
        if self.current is None:
            return
        self.current.stretch(x, y)
        canvas.delete("rubber")
        self.figures.append(self.current)
        self.current = None
        self.selected = None
        self.notify()

    def select(self, index):
        if index is not None and not 0 <= index < len(self.figures):
            index = None
        if index != self.selected:
            self.selected = index
            self.notify()

    def remove(self, index):
        if 0 <= index < len(self.figures):
            del self.figures[index]
            self.selected = None
            self.notify()

    def rows(self):
        result = []
        for i, figure in enumerate(self.figures):
            result.append((i + 1, figure.title) + figure.first + figure.second)
        return result

    def save(self, path):
        with open(path, "w", encoding="utf-8") as out:
            for figure in self.figures:
                out.write(figure.to_line() + "\n")

    def load(self, path):
        loaded = []
        skipped = 0
        with open(path, encoding="utf-8") as src:
            for line in src:
                parts = line.split()
                if not parts:
                    continue
                kind = find_figure(parts[0])
                try:
                    numbers = [int(p) for p in parts[1:]]
                except ValueError:
                    numbers = []
                if kind is None or len(numbers) != 4:
                    skipped += 1
                    continue
                loaded.append(kind.from_values(*numbers))
        self.figures = loaded
        self.selected = None
        self.notify()
        return len(loaded), skipped
