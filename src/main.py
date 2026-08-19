# src/main.py

try:
    # When running tests or `python -m` from project root, `src` is available as a package
    from src.calc import evaluate_expression
except Exception:
    # When running this file directly (python src\main.py) the script's directory is src,
    # so import calc from the same directory instead
    from calc import evaluate_expression

import tkinter as tk
from tkinter import ttk

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.create_widgets()

    def create_widgets(self):
        self.expr_var = tk.StringVar()
        self.entry = ttk.Entry(self, textvariable=self.expr_var, font=("Segoe UI", 14), justify="right")
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=6, pady=6)
        self.entry.focus_set()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
        ]
        for (text, r, c) in buttons:
            btn = ttk.Button(self, text=text, command=lambda t=text: self.on_button(t))
            btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3)

        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
        for i in range(5):
            self.grid_rowconfigure(i, weight=1)

        # keyboard bindings — bind to the entry widget to control default behavior and stop event propagation
        self.entry.bind('<Return>', lambda e: (self.on_button('='), "break"))
        self.entry.bind('<BackSpace>', self.on_backspace)
        self.entry.bind('<Delete>', self.on_delete)

    def on_backspace(self, event):
        widget = event.widget
        text = widget.get()
        try:
            sel_start = widget.index('sel.first')
            sel_end = widget.index('sel.last')
            new = text[:sel_start] + text[sel_end:]
            widget.delete(0, tk.END)
            widget.insert(0, new)
            widget.icursor(sel_start)
        except tk.TclError:
            pos = widget.index(tk.INSERT)
            if pos > 0:
                new = text[:pos-1] + text[pos:]
                widget.delete(0, tk.END)
                widget.insert(0, new)
                widget.icursor(pos-1)
        self.expr_var.set(widget.get())
        return "break"

    def on_delete(self, event):
        widget = event.widget
        text = widget.get()
        try:
            sel_start = widget.index('sel.first')
            sel_end = widget.index('sel.last')
            new = text[:sel_start] + text[sel_end:]
            widget.delete(0, tk.END)
            widget.insert(0, new)
            widget.icursor(sel_start)
        except tk.TclError:
            pos = widget.index(tk.INSERT)
            if pos < len(text):
                new = text[:pos] + text[pos+1:]
                widget.delete(0, tk.END)
                widget.insert(0, new)
                widget.icursor(pos)
        self.expr_var.set(widget.get())
        return "break"

    def on_button(self, char):
        if char == '=':
            expr = self.expr_var.get()
            res = evaluate_expression(expr)
            self.expr_var.set(str(res))
            return

        cur = self.expr_var.get()
        # Rule: do not allow '*' or '/' if expression already contains '+' or '-'
        if char in ('*', '/') and ('+' in cur or '-' in cur):
            # ignore the input (no change) — could provide a beep or flash in future
            return

        # Prevent adding two operators in a row (e.g., '1++') — replace the last operator instead
        if cur and cur[-1] in '+-*/' and char in '+-*/':
            # replace the trailing operator with the new one
            self.expr_var.set(cur[:-1] + char)
        else:
            self.expr_var.set(cur + char)

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
