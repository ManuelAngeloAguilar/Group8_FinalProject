import tkinter as tk
from tkinter import ttk, messagebox


def create_gwa_page(parent):
    """
    Creates the GWA Calculator interface inside the
    main Tkinter application window.
    """

    # Subject names and corresponding units
    subjects = [
        ("Chemistry for Engineers", 4),
        ("Computer Programming", 2),
        ("Civil Welfare Training Service 1", 3),
        ("Basic Electronics 1", 2),
        ("Understanding the Self", 3),
        ("Mathematics in the Modern World", 3),
        ("Calculus 1", 3),
        ("PATHFIT 1", 2),
        ("Engineering Data Analysis", 3)
    ]

    # Main calculator frame
    frame = ttk.Frame(parent, padding=20)

    # Title
    title = ttk.Label(
        frame,
        text="GENERAL WEIGHTED AVERAGE CALCULATOR",
        font=("Arial", 16, "bold")
    )
    title.pack(pady=(0, 10))

    instruction = ttk.Label(
        frame,
        text="Enter your grades for each subject."
    )
    instruction.pack(pady=(0, 15))

    # Table container
    table = ttk.Frame(frame)
    table.pack(fill="x", pady=5)

    # Table headings
    ttk.Label(
        table, text="Subject",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=0, padx=5, pady=8, sticky="w")

    ttk.Label(
        table, text="Units",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=1, padx=5, pady=8)

    ttk.Label(
        table, text="Grade",
        font=("Arial", 10, "bold")
    ).grid(row=0, column=2, padx=5, pady=8)

    # Store grade input fields
    grade_entries = []

    # Create subject rows
    for index, (subject, units) in enumerate(subjects, start=1):

        ttk.Label(
            table,
            text=subject
        ).grid(row=index, column=0, padx=5, pady=5, sticky="w")

        ttk.Label(
            table,
            text=str(units)
        ).grid(row=index, column=1, padx=15, pady=5)

        grade_entry = ttk.Entry(
            table,
            width=10
        )
        grade_entry.grid(
            row=index,
            column=2,
            padx=5,
            pady=5
        )

        grade_entries.append(grade_entry)

    # Result display
    result_label = ttk.Label(
        frame,
        text="Your GWA will appear here.",
        font=("Arial", 12, "bold")
    )
    result_label.pack(pady=15)

    # GWA computation function
    def calculate_gwa():

        total_weighted_grade = 0
        total_units = 0

        try:
            for index, (subject, units) in enumerate(subjects):

                grade = float(grade_entries[index].get())

                # Validate grade
                if not 1.00 <= grade <= 5.00:
                    messagebox.showerror(
                        "Invalid Grade",
                        f"Enter a grade between 1.00 and 5.00 "
                        f"for {subject}."
                    )
                    return

                total_weighted_grade += grade * units
                total_units += units

            # Calculate GWA
            gwa = total_weighted_grade / total_units

            result_label.config(
                text=f"Your General Weighted Average: {gwa:.2f}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numerical grades for all subjects."
            )

    # Calculate button
    calculate_button = ttk.Button(
        frame,
        text="Calculate GWA",
        command=calculate_gwa
    )
    calculate_button.pack(pady=10)

    return frame