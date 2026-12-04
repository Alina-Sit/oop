import tkinter as tk
from tkinter import ttk


class MyTable(tk.Toplevel):
    HEADERS = (("n", "№", 40), ("type", "Тип", 150), ("x1", "x1", 55),
               ("y1", "y1", 55), ("x2", "x2", 55), ("y2", "y2", 55))

    def __init__(self, master, on_select, on_delete, on_close):
        super().__init__(master)
        self.title("Таблиця об'єктів")
        self.geometry("470x300")
        self.on_select = on_select
        self.on_delete = on_delete
        self.on_close = on_close
        self.silent = False

        names = [h[0] for h in self.HEADERS]
        self.tree = ttk.Treeview(self, columns=names, show="headings",
                                 selectmode="browse")
        for name, caption, width in self.HEADERS:
            self.tree.heading(name, text=caption)
            self.tree.column(name, width=width, anchor="center")
        scroll = ttk.Scrollbar(self, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)

        bottom = ttk.Frame(self, padding=6)
        bottom.pack(side="bottom", fill="x")
        ttk.Button(bottom, text="Видалити", command=self.delete_row).pack(side="right")
        scroll.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.row_picked)
        self.tree.bind("<Delete>", lambda event: self.delete_row())
        self.protocol("WM_DELETE_WINDOW", self.close)

    def fill(self, rows, selected):
        self.silent = True
        self.tree.delete(*self.tree.get_children())
        for i, row in enumerate(rows):
            self.tree.insert("", "end", iid=str(i), values=row)
        if selected is not None and str(selected) in self.tree.get_children():
            self.tree.selection_set(str(selected))
            self.tree.see(str(selected))
        self.silent = False

    def row_picked(self, event):
        if self.silent:
            return
        picked = self.tree.selection()
        self.on_select(int(picked[0]) if picked else None)

    def delete_row(self):
        picked = self.tree.selection()
        if picked:
            self.on_delete(int(picked[0]))

    def close(self):
        self.destroy()
        self.on_close()
