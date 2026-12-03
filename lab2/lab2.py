import tkinter as tk
from tkinter import messagebox

from figures import ALL_FIGURES
from figure_array import FigureArray
from drawing_board import DrawingBoard

STUDENT_NO = 27
CAPACITY = STUDENT_NO + 100


class EditorWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("640x420")
        self.store = FigureArray(CAPACITY)
        self.board = DrawingBoard(self, self.store, self.store_is_full)
        self.board.pack(fill="both", expand=True)
        self.chosen = tk.IntVar(value=0)
        self.build_menu()
        self.pick_figure()

    def build_menu(self):
        bar = tk.Menu(self, tearoff=0)

        file_menu = tk.Menu(bar, tearoff=0)
        file_menu.add_command(label="Вихід", command=self.destroy)
        bar.add_cascade(label="Файл", menu=file_menu)

        kinds = tk.Menu(bar, tearoff=0)
        for index, kind in enumerate(ALL_FIGURES):
            kinds.add_radiobutton(label=kind.title, variable=self.chosen,
                                  value=index, command=self.pick_figure)
        bar.add_cascade(label="Об'єкти", menu=kinds)

        help_menu = tk.Menu(bar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.about)
        bar.add_cascade(label="Довідка", menu=help_menu)

        self.config(menu=bar)

    def pick_figure(self):
        kind = ALL_FIGURES[self.chosen.get()]
        self.board.choose(kind)
        self.title("Lab2 - " + kind.title)

    def store_is_full(self):
        messagebox.showinfo("Lab2", "Масив заповнено: %d об'єктів" % self.store.capacity)

    def about(self):
        messagebox.showinfo("Довідка", "Графічний редактор. Лабораторна робота 2")


if __name__ == "__main__":
    EditorWindow().mainloop()
