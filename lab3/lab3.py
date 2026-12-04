import tkinter as tk
from tkinter import messagebox, ttk

from figures import ALL_FIGURES
from figure_store import FigureStore, MAX_FIGURES
from drawing_board import DrawingBoard
from tool_bar import ToolBar


class EditorWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lab3")
        self.geometry("640x420")
        self.store = FigureStore()
        self.chosen = tk.IntVar(value=0)

        self.toolbar = ToolBar(self, ALL_FIGURES, self.chosen, self.on_pick)
        self.toolbar.pack(side="top", fill="x")
        ttk.Separator(self).pack(side="top", fill="x")
        self.board = DrawingBoard(self, self.store, self.on_full)
        self.board.pack(fill="both", expand=True)

        self.build_menu()
        self.on_pick()

    def build_menu(self):
        bar = tk.Menu(self, tearoff=0)

        file_menu = tk.Menu(bar, tearoff=0)
        file_menu.add_command(label="Вихід", command=self.destroy)
        bar.add_cascade(label="Файл", menu=file_menu)

        kinds = tk.Menu(bar, tearoff=0)
        for index, kind in enumerate(ALL_FIGURES):
            kinds.add_radiobutton(label=kind.title, variable=self.chosen,
                                  value=index, command=self.on_pick)
        bar.add_cascade(label="Об'єкти", menu=kinds)

        help_menu = tk.Menu(bar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.on_about)
        bar.add_cascade(label="Довідка", menu=help_menu)

        self.config(menu=bar)

    def on_pick(self):
        self.board.choose(ALL_FIGURES[self.chosen.get()])

    def on_full(self):
        messagebox.showinfo("Lab3", "Масив заповнено: %d об'єктів" % MAX_FIGURES)

    def on_about(self):
        messagebox.showinfo("Довідка", "Графічний редактор. Лабораторна робота 3")


if __name__ == "__main__":
    EditorWindow().mainloop()
