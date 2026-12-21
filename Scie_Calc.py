
import tkinter as tk
from tkinter import ttk, messagebox
import math
import ast
import operator


# Allowed mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg
}

FUNCTIONS = {
    "sqrt": math.sqrt,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "log": math.log10,
    "ln": math.log,
    "factorial": math.factorial,
    "abs": abs
}

CONSTANTS = {
    "pi": math.pi,
    "e": math.e
}


def evaluate_expression(expression):

    expression = expression.replace("^", "**")
    expression = expression.replace("×", "*")
    expression = expression.replace("÷", "/")

    tree = ast.parse(expression, mode="eval")

    def calculate(node):

        if isinstance(node, ast.Expression):
            return calculate(node.body)

        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        elif isinstance(node, ast.BinOp):
            operation = type(node.op)

            if operation in OPERATORS:
                left = calculate(node.left)
                right = calculate(node.right)

                if operation == ast.Pow and abs(right) > 1000:
                    raise ValueError("Exponent is too large.")

                return OPERATORS[operation](left, right)

        elif isinstance(node, ast.UnaryOp):
            operation = type(node.op)

            if operation in UNARY_OPERATORS:
                return UNARY_OPERATORS[operation](
                    calculate(node.operand)
                )

        elif isinstance(node, ast.Name):
            if node.id in CONSTANTS:
                return CONSTANTS[node.id]

        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):

                name = node.func.id

                if name in FUNCTIONS and not node.keywords:
                    arguments = [
                        calculate(argument)
                        for argument in node.args
                    ]

                    return FUNCTIONS[name](*arguments)

        raise ValueError("Invalid mathematical expression.")

    result = calculate(tree)

    if isinstance(result, complex):
        raise ValueError("Complex answers are not supported.")

    if not math.isfinite(float(result)):
        raise ValueError("Invalid result.")

    return result


def create_scientific_calculator(parent):

    frame = ttk.Frame(parent, padding=15)
    frame.pack(fill="both", expand=True)

    ttk.Label(
        frame,
        text="SCIENTIFIC CALCULATOR",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    expression = tk.StringVar()

    display = ttk.Entry(
        frame,
        textvariable=expression,
        font=("Arial", 18),
        justify="right"
    )

    display.pack(fill="x", pady=10, ipady=8)

    def add(value):
        expression.set(expression.get() + value)

    def clear():
        expression.set("")

    def delete():
        expression.set(expression.get()[:-1])

    def calculate():
        try:
            answer = evaluate_expression(expression.get())
            expression.set(str(answer))

        except ZeroDivisionError:
            messagebox.showerror(
                "Math Error",
                "Cannot divide by zero."
            )

        except (ValueError, SyntaxError, TypeError,
                OverflowError) as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    buttons = [
        ["7", "8", "9", "/", "C"],
        ["4", "5", "6", "*", "DEL"],
        ["1", "2", "3", "-", "("],
        ["0", ".", "^", "+", ")"],
        ["sin(", "cos(", "tan(", "sqrt(", "log("],
        ["ln(", "factorial(", "pi", "e", "="]
    ]

    grid = ttk.Frame(frame)
    grid.pack(fill="both", expand=True)

    for row_index, row in enumerate(buttons):

        grid.rowconfigure(row_index, weight=1)

        for col_index, value in enumerate(row):

            grid.columnconfigure(col_index, weight=1)

            if value == "C":
                command = clear

            elif value == "DEL":
                command = delete

            elif value == "=":
                command = calculate

            else:
                command = lambda v=value: add(v)

            ttk.Button(
                grid,
                text=value,
                command=command
            ).grid(
                row=row_index,
                column=col_index,
                padx=3,
                pady=3,
                sticky="nsew",
                ipady=7
            )

    display.bind("<Return>", lambda event: calculate())
    display.bind("<Escape>", lambda event: clear())

    ttk.Label(
        frame,
        text="Trigonometric functions use radians. Use ^ for powers.",
        font=("Arial", 9)
    ).pack(pady=8)

    return frame
