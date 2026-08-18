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
        entry = ttk.Entry(self, textvariable=self.expr_var, font=("Segoe UI", 14), justify="right")
        entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=6, pady=6)
        entry.focus_set()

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

        # keyboard bindings
        self.bind('<Return>', lambda e: self.on_button('='))
        self.bind('<BackSpace>', lambda e: self.expr_var.set(self.expr_var.get()[:-1]))

    def on_button(self, char):
        if char == '=':
            expr = self.expr_var.get()
            res = evaluate_expression(expr)
            self.expr_var.set(str(res))
        else:
            cur = self.expr_var.get()
            self.expr_var.set(cur + char)

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
