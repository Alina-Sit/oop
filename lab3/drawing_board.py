import tkinter as tk


class DrawingBoard(tk.Canvas):
    def __init__(self, master, store, on_full):
        super().__init__(master, bg="white", highlightthickness=0)
        self.store = store
        self.on_full = on_full
        self.kind = None
        self.current = None
        self.bind("<ButtonPress-1>", self.on_press)
        self.bind("<B1-Motion>", self.on_move)
        self.bind("<ButtonRelease-1>", self.on_release)

    def choose(self, kind):
        self.kind = kind

    def on_press(self, event):
        if self.kind is None:
            return
        self.current = self.kind()
        self.current.begin(event.x, event.y)

    def on_move(self, event):
        if self.current is None:
            return
        self.current.stretch(event.x, event.y)
        self.current.sketch(self)

    def on_release(self, event):
        if self.current is None:
            return
        self.current.stretch(event.x, event.y)
        self.delete("rubber")
        done, self.current = self.current, None
        if self.store.add(done):
            self.repaint()
        else:
            self.on_full()

    def repaint(self):
        self.delete("figure")
        for figure in self.store:
            figure.show(self)
