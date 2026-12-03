import tkinter as tk


class DrawingBoard(tk.Canvas):
    def __init__(self, master, store, on_full):
        super().__init__(master, bg="white", highlightthickness=0)
        self.store = store
        self.on_full = on_full
        self.kind = None
        self.current = None
        self.bind("<ButtonPress-1>", self._press)
        self.bind("<B1-Motion>", self._drag)
        self.bind("<ButtonRelease-1>", self._release)

    def choose(self, kind):
        self.kind = kind

    def _press(self, event):
        if self.kind is None:
            return
        self.current = self.kind()
        self.current.begin(event.x, event.y)

    def _drag(self, event):
        if self.current is None:
            return
        self.current.stretch(event.x, event.y)
        self.current.sketch(self)

    def _release(self, event):
        if self.current is None:
            return
        self.current.stretch(event.x, event.y)
        self.delete("rubber")
        figure, self.current = self.current, None
        if self.store.put(figure):
            self.repaint()
        else:
            self.on_full()

    def repaint(self):
        self.delete("figure")
        for figure in self.store:
            figure.show(self)
