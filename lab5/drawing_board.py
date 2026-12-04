import tkinter as tk

from editor import MyEditor

MARK_COLOR = "#1a73e8"


class DrawingBoard(tk.Canvas):
    def __init__(self, master):
        super().__init__(master, bg="white", highlightthickness=0)
        self.editor = MyEditor.instance()
        self.bind("<ButtonPress-1>", self.on_press)
        self.bind("<B1-Motion>", self.on_move)
        self.bind("<ButtonRelease-1>", self.on_release)

    def on_press(self, event):
        self.editor.press(event.x, event.y)

    def on_move(self, event):
        self.editor.drag(self, event.x, event.y)

    def on_release(self, event):
        self.editor.release(self, event.x, event.y)

    def repaint(self):
        self.delete("figure")
        self.delete("mark")
        for figure in self.editor.figures:
            figure.show(self)
        index = self.editor.selected
        if index is not None:
            x1, y1, x2, y2 = self.editor.figures[index].bounds()
            self.create_rectangle(x1 - 4, y1 - 4, x2 + 4, y2 + 4,
                                  outline=MARK_COLOR, width=2, dash=(3, 2),
                                  tags="mark")
