import tkinter as tk
from tkinter import messagebox
import re

def evaluate(expression: str) -> str:
    """Evaluate a simple arithmetic expression.
    Only digits, +, -, *, /, ., and parentheses allowed.
    """
    # Remove whitespace
    expression = expression.replace(" ", "")
    # Allow only digits, operators, parentheses, decimal point
    if not re.match(r'^[\d+\-*/().]+$', expression):
        return "Error"
    try:
        result = eval(expression)
        return str(result)
    except ZeroDivisionError:
        return "Division by zero"
    except Exception:
        return "Error"

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.resizable(False, False)
        self.expression = ""
        self.display_var = tk.StringVar()
        self.display_var.set("0")
        self.create_widgets()
    
    def create_widgets(self):
        # Entry display
        entry = tk.Entry(self.root, textvariable=self.display_var, font=('Arial', 20),
                         bd=10, insertwidth=2, width=14, justify='right')
        entry.grid(row=0, column=0, columnspan=4)
        
        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
            ('(', 5, 0), (')', 5, 1), ('**', 5, 2),
            ('=', 6, 0, 4)  # span 4 columns
        ]
        for btn_spec in buttons:
            text = btn_spec[0]
            row = btn_spec[1]
            col = btn_spec[2]
            colspan = btn_spec[3] if len(btn_spec) > 3 else 1
            if text == '=':
                action = self.calculate
            elif text == 'C':
                action = self.clear
            elif text == '**':
                action = lambda: self.append('**')
            else:
                action = lambda x=text: self.append(x)
            button = tk.Button(self.root, text=text, font=('Arial', 18),
                               command=action, height=2, width=5)
            button.grid(row=row, column=col, columnspan=colspan, sticky='nsew')
    
    def append(self, char):
        self.expression += char
        self.display_var.set(self.expression)
    
    def clear(self):
        self.expression = ""
        self.display_var.set("0")
    
    def calculate(self):
        result = evaluate(self.expression)
        self.display_var.set(result)
        if result == "Error" or result == "Division by zero":
            messagebox.showerror("Error", result)
        self.expression = ""  # reset after calculation

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()