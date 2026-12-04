from tkinter import ttk

from tooltip import ToolTip


class ToolBar(ttk.Frame):
    def __init__(self, master, kinds, chosen, on_change):
        super().__init__(master, padding=2)
        self.images = [kind.make_icon() for kind in kinds]
        self.buttons = []
        for index, kind in enumerate(kinds):
            button = ttk.Radiobutton(self, style="Toolbutton",
                                     image=self.images[index],
                                     variable=chosen, value=index,
                                     command=on_change)
            button.pack(side="left", padx=1)
            ToolTip(button, kind.hint)
            self.buttons.append(button)
