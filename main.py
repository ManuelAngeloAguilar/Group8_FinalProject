import tkinter as tk
from tkinter import ttk, messagebox

from Scie_Calc import create_scientific_calculator
from metric_scale_temperature_converter import create_converter
from gwa_calculator2 import create_gwa_calculator
from math_box import create_mathbox


class StudentUtilityApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Utility App")
        self.root.geometry("900x650")
        self.root.minsize(760, 560)

        title = ttk.Label(
            root,
            text="STUDENT UTILITY APP",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=20)

        subtitle = ttk.Label(
            root,
            text="Your all-in-one student toolkit",
            font=("Arial", 11)
        )
        subtitle.pack()

        # Navigation buttons
        button_frame = ttk.Frame(root)
        button_frame.pack(fill="x", padx=15, pady=15)

        self.content = ttk.Frame(root, padding=15)
        self.content.pack(fill="both", expand=True)

        buttons = [
            ("Scientific Calculator", create_scientific_calculator),
            ("Metric & Temperature Converter", create_converter),
            ("GWA Calculator", create_gwa_calculator),
            ("MathBox Game", create_mathbox)
        ]

        for column, (name, function) in enumerate(buttons):
            button = ttk.Button(
                button_frame,
                text=name,
                command=lambda f=function: self.open_tool(f)
            )
            button.grid(
                row=0,
                column=column,
                padx=5,
                pady=5,
                sticky="ew"
            )
            button_frame.columnconfigure(column, weight=1)

        self.show_home()

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_home(self):
        self.clear_content()

        ttk.Label(
            self.content,
            text="Welcome to Student Utility App!",
            font=("Arial", 20, "bold")
        ).pack(pady=40)

        ttk.Label(
            self.content,
            text=(
                "Choose a tool from the menu above.\n\n"
                "1. Scientific Calculator\n"
                "2. Metric Scale and Temperature Converter\n"
                "3. GWA Calculator\n"
                "4. MathBox Coin and Dice Game"
            ),
            font=("Arial", 12),
            justify="left"
        ).pack()

    def open_tool(self, function):
        self.clear_content()

        try:
            function(self.content)

        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Unable to open the selected tool:\n{error}"
            )


def main():
    root = tk.Tk()
    StudentUtilityApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()