import tkinter as tk
from tkinter import ttk, messagebox


def create_gwa_calculator(parent):

    frame = ttk.Frame(parent, padding=15)
    frame.pack(fill="both", expand=True)

    ttk.Label(
        frame,
        text="GWA CALCULATOR",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    ttk.Label(
        frame,
        text="Enter your subject, grade, and units."
    ).pack(pady=5)

    table = ttk.Frame(frame)
    table.pack(pady=10)

    ttk.Label(
        table,
        text="Subject",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=0, padx=5)

    ttk.Label(
        table,
        text="Grade",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=1, padx=5)

    ttk.Label(
        table,
        text="Units",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=2, padx=5)

    rows = []

    def add_subject():

        row_number = len(rows) + 1

        subject = ttk.Entry(table, width=25)
        grade = ttk.Entry(table, width=12)
        units = ttk.Entry(table, width=12)

        subject.grid(
            row=row_number,
            column=0,
            padx=5,
            pady=4
        )

        grade.grid(
            row=row_number,
            column=1,
            padx=5,
            pady=4
        )

        units.grid(
            row=row_number,
            column=2,
            padx=5,
            pady=4
        )

        rows.append((subject, grade, units))

    # Initial subjects
    for _ in range(5):
        add_subject()

    result = tk.StringVar(
        value="Your GWA will appear here."
    )

    def calculate_gwa():

        total_weighted_grade = 0
        total_units = 0
        count = 0

        try:

            for subject, grade, units in rows:

                subject_name = subject.get().strip()
                grade_text = grade.get().strip()
                units_text = units.get().strip()

                if not subject_name and not grade_text and not units_text:
                    continue

                if not grade_text or not units_text:
                    raise ValueError(
                        "Please complete the grade and units."
                    )

                grade_value = float(grade_text)
                units_value = float(units_text)

                if grade_value < 0 or grade_value > 100:
                    raise ValueError(
                        "Grade must be between 0 and 100."
                    )

                if units_value <= 0:
                    raise ValueError(
                        "Units must be greater than zero."
                    )

                total_weighted_grade += (
                    grade_value * units_value
                )

                total_units += units_value
                count += 1

            if count == 0:
                raise ValueError(
                    "Please enter at least one subject."
                )

            gwa = total_weighted_grade / total_units

            result.set(
                f"GWA: {gwa:.2f}\n"
                f"Total Units: {total_units:g}"
            )

        except ValueError as error:

            messagebox.showerror(
                "Calculation Error",
                str(error)
            )

    def clear_fields():

        for subject, grade, units in rows:

            subject.delete(0, tk.END)
            grade.delete(0, tk.END)
            units.delete(0, tk.END)

        result.set("Your GWA will appear here.")

    buttons = ttk.Frame(frame)
    buttons.pack(pady=10)

    ttk.Button(
        buttons,
        text="Add Subject",
        command=add_subject
    ).pack(side="left", padx=5)

    ttk.Button(
        buttons,
        text="Calculate GWA",
        command=calculate_gwa
    ).pack(side="left", padx=5)

    ttk.Button(
        buttons,
        text="Clear",
        command=clear_fields
    ).pack(side="left", padx=5)

    ttk.Label(
        frame,
        textvariable=result,
        font=("Arial", 14, "bold")
    ).pack(pady=15)

    ttk.Label(
        frame,
        text="Note: This calculator uses percentage grades (0–100).",
        font=("Arial", 9)
    ).pack()