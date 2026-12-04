class MyEditor:
    def __init__(self):
        self.figures = []
        self.kind = None
        self.current = None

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
        self.repaint(canvas)

    def repaint(self, canvas):
        canvas.delete("figure")
        for figure in self.figures:
            figure.show(canvas)


editor = MyEditor()
