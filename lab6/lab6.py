import os
import queue
import subprocess
import sys
import threading
import time
import tkinter as tk
from tkinter import messagebox, ttk

from messenger import ask, is_alive

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = {"object2": "object2.py", "object3": "object3.py"}
MAX_COUNT = 1000


class ParamsDialog(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Параметри")
        self.resizable(False, False)
        self.transient(master)
        self.result = None

        form = ttk.Frame(self, padding=14)
        form.pack()
        self.fields = {}
        for row, (key, caption, start) in enumerate([("n", "n (кількість)", "20"),
                                                     ("low", "Min", "-10"),
                                                     ("high", "Max", "10")]):
            ttk.Label(form, text=caption).grid(row=row, column=0, sticky="w", pady=3)
            entry = ttk.Entry(form, width=16)
            entry.insert(0, start)
            entry.grid(row=row, column=1, padx=(10, 0), pady=3)
            self.fields[key] = entry
        self.error = tk.StringVar()
        ttk.Label(form, textvariable=self.error, foreground="#b00020").grid(
            row=3, column=0, columnspan=2, pady=(4, 0))

        bar = ttk.Frame(form)
        bar.grid(row=4, column=0, columnspan=2, pady=(10, 0))
        ttk.Button(bar, text="Так", width=10, command=self.accept).pack(side="left", padx=6)
        ttk.Button(bar, text="Відміна", width=10, command=self.destroy).pack(side="left", padx=6)

        self.bind("<Return>", lambda event: self.accept())
        self.bind("<Escape>", lambda event: self.destroy())
        self.fields["n"].focus_set()
        self.grab_set()

    def accept(self):
        try:
            count = int(self.fields["n"].get())
            low = float(self.fields["low"].get().replace(",", "."))
            high = float(self.fields["high"].get().replace(",", "."))
        except ValueError:
            self.error.set("Введіть числа: n - ціле, Min і Max - дійсні")
            return
        if not 1 <= count <= MAX_COUNT:
            self.error.set("n має бути від 1 до %d" % MAX_COUNT)
            return
        if low > high:
            self.error.set("Min не може бути більшим за Max")
            return
        self.result = (count, low, high)
        self.destroy()


class Lab6(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Lab6")
        self.geometry("460x230+20+20")
        self.events = queue.Queue()
        self.busy = False

        self.status = tk.StringVar(value="Оберіть «Робота - Ввести параметри»")
        ttk.Label(self, textvariable=self.status, wraplength=420,
                  justify="center", font=("Segoe UI", 11)).pack(expand=True, padx=20)
        self.state_text = tk.StringVar(value="Object2: не запущено    Object3: не запущено")
        ttk.Label(self, textvariable=self.state_text, foreground="gray").pack(pady=(0, 16))

        bar = tk.Menu(self, tearoff=0)
        work = tk.Menu(bar, tearoff=0)
        work.add_command(label="Ввести параметри...", command=self.on_params)
        bar.add_cascade(label="Робота", menu=work)
        file_menu = tk.Menu(bar, tearoff=0)
        file_menu.add_command(label="Вихід", command=self.on_exit)
        bar.add_cascade(label="Файл", menu=file_menu)
        self.config(menu=bar)

        self.protocol("WM_DELETE_WINDOW", self.on_exit)
        self.after(100, self.poll_events)

    def on_params(self):
        if self.busy:
            return
        dialog = ParamsDialog(self)
        self.wait_window(dialog)
        if dialog.result is None:
            return
        self.busy = True
        threading.Thread(target=self.worker, args=dialog.result, daemon=True).start()

    def worker(self, count, low, high):
        try:
            self.do_job(count, low, high, lambda text: self.events.put(("status", text)))
            self.events.put(("status", "Готово: вектор з %d чисел передано і показано на графіку" % count))
        except Exception as error:
            self.events.put(("error", str(error)))
        self.events.put(("idle", ""))

    def do_job(self, count, low, high, report):
        for name in PROGRAMS:
            report("Перевірка %s..." % name.capitalize())
            self.ensure_running(name)
        self.refresh_states()
        self.arrange()
        report("Object2 створює вектор...")
        reply = ask("object2", ("generate", count, low, high), 10)
        if not reply or reply[0] != "done":
            raise RuntimeError("Object2 не відповів")
        report("Object3 будує графік...")
        reply = ask("object3", ("plot",), 10)
        if not reply or reply[0] != "done":
            raise RuntimeError("Object3 не відповів")
        if reply[1] != count:
            raise RuntimeError("Object3 отримав %s чисел замість %d" % (reply[1], count))

    def ensure_running(self, name):
        if is_alive(name):
            return
        subprocess.Popen([sys.executable, os.path.join(HERE, PROGRAMS[name])], cwd=HERE)
        for _ in range(80):
            time.sleep(0.1)
            if is_alive(name):
                return
        raise RuntimeError("Не вдалося запустити " + name.capitalize())

    def arrange(self):
        width, height = self.winfo_screenwidth(), self.winfo_screenheight()
        margin = 80
        half = width // 2
        ask("object2", ("place", 10, 290, half - 20, height - 290 - margin), 3)
        ask("object3", ("place", half, 10, width - half - 10, height - 10 - margin), 3)

    def refresh_states(self):
        parts = []
        for name in PROGRAMS:
            parts.append("%s: %s" % (name.capitalize(), "працює" if is_alive(name) else "не запущено"))
        self.events.put(("states", "    ".join(parts)))

    def poll_events(self):
        while True:
            try:
                kind, text = self.events.get_nowait()
            except queue.Empty:
                break
            if kind == "status":
                self.status.set(text)
            elif kind == "states":
                self.state_text.set(text)
            elif kind == "error":
                self.status.set("Помилка: " + text)
                messagebox.showerror("Lab6", text)
            elif kind == "idle":
                self.busy = False
        self.after(100, self.poll_events)

    def on_exit(self):
        for name in PROGRAMS:
            ask(name, ("quit",), 1.0)
        self.destroy()


if __name__ == "__main__":
    Lab6().mainloop()
