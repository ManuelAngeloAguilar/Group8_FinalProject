import tkinter as tk
import math
import ast
import operator

# =====================================
# SCIENTIFIC CALCULATOR
# =====================================

class ScientificCalculator:

    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator - ClassWiz")
        self.root.geometry("420x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#e8e8e8")

        self.expression = ""
        self.answer = 0
        self.mode = "DEG"

        # Display
        self.display = tk.Entry(
            root,
            font=("Arial", 24),
            justify="right",
            bd=5,
            relief="sunken",
            bg="#dce8df"
        )
        self.display.pack(
            fill="x", padx=15, pady=(20, 8), ipady=15
        )

        # Mode and status
        self.status = tk.Label(
            root,
            text="DEG MODE",
            font=("Arial", 11, "bold"),
            bg="#e8e8e8",
            fg="#333333"
        )
        self.status.pack(pady=5)

        # Button layout
        buttons = [
            ["sin", "cos", "tan", "log", "ln"],
            ["sin⁻¹", "cos⁻¹", "tan⁻¹", "√", "x²"],
            ["(", ")", "xʸ", "π", "e"],
            ["7", "8", "9", "÷", "AC"],
            ["4", "5", "6", "×", "DEL"],
            ["1", "2", "3", "+", "-"],
            ["0", ".", "Ans", "!", "="],
            ["DEG/RAD", "10ˣ", "1/x", "±", "%"]
        ]

        self.create_buttons(buttons)

        # Keyboard support
        self.root.bind("<Return>", lambda event: self.calculate())
        self.root.bind("<Escape>", lambda event: self.clear())

    # =====================================
    # CREATE BUTTONS
    # =====================================

    def create_buttons(self, buttons):

        frame = tk.Frame(self.root, bg="#e8e8e8")
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        for row_index, row in enumerate(buttons):

            for col_index, label in enumerate(row):

                button = tk.Button(
                    frame,
                    text=label,
                    font=("Arial", 13, "bold"),
                    bg=self.get_color(label),
                    fg="#222222",
                    activebackground="#cccccc",
                    relief="raised",
                    bd=2,
                    command=lambda value=label: self.button_click(value)
                )

                button.grid(
                    row=row_index,
                    column=col_index,
                    padx=3,
                    pady=4,
                    sticky="nsew"
                )

            frame.rowconfigure(row_index, weight=1)

        for col in range(5):
            frame.columnconfigure(col, weight=1)

    # =====================================
    # BUTTON COLORS
    # =====================================

    def get_color(self, label):

        if label in ["AC", "DEL"]:
            return "#f2a6a6"

        elif label == "=":
            return "#a5d6a7"

        elif label in ["+", "-", "×", "÷"]:
            return "#b8c9d9"

        elif label == "DEG/RAD":
            return "#d5c4ee"

        else:
            return "#d5e8e0"

    # =====================================
    # BUTTON ACTIONS
    # =====================================

    def button_click(self, value):

        if value == "AC":
            self.clear()

        elif value == "DEL":
            self.delete()

        elif value == "=":
            self.calculate()

        elif value == "DEG/RAD":
            self.mode = "RAD" if self.mode == "DEG" else "DEG"
            self.status.config(text=self.mode + " MODE")

        elif value == "Ans":
            self.insert(str(self.answer))

        elif value == "π":
            self.insert("pi")

        elif value == "e":
            self.insert("e")

        elif value == "√":
            self.insert("sqrt(")

        elif value == "x²":
            self.insert("**2")

        elif value == "xʸ":
            self.insert("**")

        elif value == "sin":
            self.insert("sin(")

        elif value == "cos":
            self.insert("cos(")

        elif value == "tan":
            self.insert("tan(")

        elif value == "sin⁻¹":
            self.insert("asin(")

        elif value == "cos⁻¹":
            self.insert("acos(")

        elif value == "tan⁻¹":
            self.insert("atan(")

        elif value == "log":
            self.insert("log(")

        elif value == "ln":
            self.insert("ln(")

        elif value == "10ˣ":
            self.insert("10**")

        elif value == "1/x":
            self.insert("1/(")

        elif value == "!":
            self.insert("!")

        elif value == "%":
            self.insert("/100")

        elif value == "±":
            self.insert("-(")

        elif value == "×":
            self.insert("*")

        elif value == "÷":
            self.insert("/")

        else:
            self.insert(value)

    # =====================================
    # INSERT TEXT
    # =====================================

    def insert(self, value):

        self.expression += value
        self.update_display()

    def update_display(self):

        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

    # =====================================
    # CLEAR AND DELETE
    # =====================================

    def clear(self):

        self.expression = ""
        self.update_display()

    def delete(self):

        self.expression = self.expression[:-1]
        self.update_display()

    # =====================================
    # SCIENTIFIC FUNCTIONS
    # =====================================

    def scientific_functions(self):

        def to_radians(x):
            return math.radians(x) if self.mode == "DEG" else x

        def from_radians(x):
            return math.degrees(x) if self.mode == "DEG" else x

        return {
            "sin": lambda x: math.sin(to_radians(x)),
            "cos": lambda x: math.cos(to_radians(x)),
            "tan": lambda x: math.tan(to_radians(x)),

            "asin": lambda x: from_radians(math.asin(x)),
            "acos": lambda x: from_radians(math.acos(x)),
            "atan": lambda x: from_radians(math.atan(x)),

            "sqrt": math.sqrt,
            "log": math.log10,
            "ln": math.log,

            "pi": math.pi,
            "e": math.e,

            "abs": abs
        }

    # =====================================
    # SAFE MATHEMATICAL CALCULATION
    # =====================================

    def safe_calculate(self, expression):

        expression = expression.replace("^", "**")
        expression = expression.replace("!", " FACT ")

        allowed_operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos,
            ast.Mod: operator.mod
        }

        functions = self.scientific_functions()

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            elif isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise ValueError("Invalid number")

            elif isinstance(node, ast.Name):
                if node.id in functions:
                    return functions[node.id]
                raise ValueError("Unknown function")

            elif isinstance(node, ast.BinOp):
                op_type = type(node.op)

                if op_type not in allowed_operators:
                    raise ValueError("Invalid operator")

                left = evaluate(node.left)
                right = evaluate(node.right)

                return allowed_operators[op_type](left, right)

            elif isinstance(node, ast.UnaryOp):
                op_type = type(node.op)

                if op_type not in allowed_operators:
                    raise ValueError("Invalid operation")

                return allowed_operators[op_type](evaluate(node.operand))

            elif isinstance(node, ast.Call):
                function = evaluate(node.func)

                if not callable(function):
                    raise ValueError("Invalid function")

                if node.keywords or len(node.args) != 1:
                    raise ValueError("Invalid arguments")

                return function(evaluate(node.args[0]))

            else:
                raise ValueError("Invalid expression")

        tree = ast.parse(expression, mode="eval")
        return evaluate(tree)

    # =====================================
    # CALCULATE ANSWER
    # =====================================

    def calculate(self):

        try:

            if not self.expression:
                return

            result = self.safe_calculate(self.expression)
            if abs(result) < 1e-12:result = 0

            if isinstance(result, float) and not math.isfinite(result):
                raise ValueError("Math error")

            self.answer = result

            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)

            self.expression = str(result)
            self.update_display()

        except Exception:
            self.display.delete(0, tk.END)
            self.display.insert(0, "Math ERROR")
            self.expression = ""


# =====================================
# RUN THE CALCULATOR
# =====================================

if __name__ == "__main__":

    window = tk.Tk()

    calculator = ScientificCalculator(window)

    window.mainloop()