import tkinter as tk

from editor import editor


class DrawingBoard(tk.Canvas):
    def __init__(self, master):
        super().__init__(master, bg="white", highlightthickness=0)
        self.bind("<ButtonPress-1>", self.on_press)
        self.bind("<B1-Motion>", self.on_move)
        self.bind("<ButtonRelease-1>", self.on_release)

    def on_press(self, event):
        editor.press(event.x, event.y)

    def on_move(self, event):
        editor.drag(self, event.x, event.y)

    def on_release(self, event):
        editor.release(self, event.x, event.y)
