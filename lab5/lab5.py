import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from figures import all_figures
from editor import MyEditor
from drawing_board import DrawingBoard
from tool_bar import ToolBar
from my_table import MyTable


class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lab5")
        self.geometry("720x460")
        self.kinds = all_figures()
        self.editor = MyEditor.instance()
        self.chosen = tk.IntVar(value=0)
        self.table_shown = tk.BooleanVar(value=False)
        self.table = None

        self.toolbar = ToolBar(self, self.kinds, self.chosen, self.on_pick)
        self.toolbar.pack(side="top", fill="x")
        ttk.Separator(self).pack(side="top", fill="x")
        self.board = DrawingBoard(self)
        self.board.pack(fill="both", expand=True)

        self.build_menu()
        self.editor.add_listener(self.on_editor_changed)
        self.on_pick()

    def build_menu(self):
        bar = tk.Menu(self, tearoff=0)

        file_menu = tk.Menu(bar, tearoff=0)
        file_menu.add_command(label="Відкрити...", command=self.on_open)
        file_menu.add_command(label="Зберегти...", command=self.on_save)
        file_menu.add_separator()
        file_menu.add_command(label="Вихід", command=self.destroy)
        bar.add_cascade(label="Файл", menu=file_menu)

        kinds_menu = tk.Menu(bar, tearoff=0)
        for index, kind in enumerate(self.kinds):
            kinds_menu.add_radiobutton(label=kind.title, variable=self.chosen,
                                       value=index, command=self.on_pick)
        bar.add_cascade(label="Об'єкти", menu=kinds_menu)

        window_menu = tk.Menu(bar, tearoff=0)
        window_menu.add_checkbutton(label="Таблиця об'єктів",
                                    variable=self.table_shown,
                                    command=self.on_table_toggle)
        bar.add_cascade(label="Вікно", menu=window_menu)

        help_menu = tk.Menu(bar, tearoff=0)
        help_menu.add_command(label="Про програму", command=self.on_about)
        bar.add_cascade(label="Довідка", menu=help_menu)

        self.config(menu=bar)

    def on_pick(self):
        self.editor.choose(self.kinds[self.chosen.get()])

    def on_editor_changed(self):
        self.board.repaint()
        if self.table is not None:
            self.table.fill(self.editor.rows(), self.editor.selected)

    def on_table_toggle(self):
        if self.table_shown.get():
            self.table = MyTable(self, self.editor.select, self.editor.remove,
                                 self.on_table_closed)
            self.table.fill(self.editor.rows(), self.editor.selected)
        elif self.table is not None:
            self.table.close()

    def on_table_closed(self):
        self.table = None
        self.table_shown.set(False)

    def on_save(self):
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Текстові файли", "*.txt")])
        if path:
            self.editor.save(path)

    def on_open(self):
        path = filedialog.askopenfilename(filetypes=[("Текстові файли", "*.txt")])
        if not path:
            return
        loaded, skipped = self.editor.load(path)
        if skipped:
            messagebox.showwarning("Lab5", "Завантажено: %d, пропущено рядків: %d" % (loaded, skipped))

    def on_about(self):
        messagebox.showinfo("Довідка", "Графічний редактор. Лабораторна робота 5")


if __name__ == "__main__":
    MainWindow().mainloop()
