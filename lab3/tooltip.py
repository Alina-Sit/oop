import tkinter as tk


class ToolTip:
    DELAY = 600

    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.timer = None
        self.window = None
        widget.bind("<Enter>", self.on_enter, add="+")
        widget.bind("<Leave>", self.on_leave, add="+")
        widget.bind("<ButtonPress>", self.on_leave, add="+")

    def on_enter(self, event):
        self.cancel()
        self.timer = self.widget.after(self.DELAY, self.open)

    def on_leave(self, event):
        self.cancel()
        self.close()

    def cancel(self):
        if self.timer is not None:
            self.widget.after_cancel(self.timer)
            self.timer = None

    def open(self):
        self.timer = None
        if self.window is not None:
            return
        x = self.widget.winfo_rootx() + 6
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.window = tk.Toplevel(self.widget)
        self.window.wm_overrideredirect(True)
        self.window.wm_geometry("+%d+%d" % (x, y))
        tk.Label(self.window, text=self.text, bg="#ffffe1", relief="solid",
                 borderwidth=1, padx=4, pady=1).pack()

    def close(self):
        if self.window is not None:
            self.window.destroy()
            self.window = None
