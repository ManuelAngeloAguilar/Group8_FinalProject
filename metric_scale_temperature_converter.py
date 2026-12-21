import tkinter as tk
from tkinter import ttk, messagebox


def create_converter(parent):

    frame = ttk.Frame(parent, padding=15)
    frame.pack(fill="both", expand=True)

    ttk.Label(
        frame,
        text="METRIC SCALE & TEMPERATURE CONVERTER",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    notebook = ttk.Notebook(frame)
    notebook.pack(fill="both", expand=True)

    metric_tab = ttk.Frame(notebook, padding=20)
    temperature_tab = ttk.Frame(notebook, padding=20)

    notebook.add(metric_tab, text="Metric Scale")
    notebook.add(temperature_tab, text="Temperature")

    # METRIC CONVERTER

    ttk.Label(
        metric_tab,
        text="Metric Length Converter",
        font=("Arial", 14, "bold")
    ).pack(pady=10)

    metric_value = tk.StringVar()
    metric_from = tk.StringVar(value="Meter (m)")
    metric_to = tk.StringVar(value="Centimeter (cm)")
    metric_result = tk.StringVar(value="Result will appear here.")

    units = {
        "Millimeter (mm)": 0.001,
        "Centimeter (cm)": 0.01,
        "Meter (m)": 1,
        "Kilometer (km)": 1000
    }

    ttk.Label(metric_tab, text="Enter Value:").pack()

    ttk.Entry(
        metric_tab,
        textvariable=metric_value
    ).pack(fill="x", pady=5)

    choices = list(units.keys())

    ttk.Label(metric_tab, text="Convert From:").pack()

    ttk.Combobox(
        metric_tab,
        textvariable=metric_from,
        values=choices,
        state="readonly"
    ).pack(fill="x", pady=5)

    ttk.Label(metric_tab, text="Convert To:").pack()

    ttk.Combobox(
        metric_tab,
        textvariable=metric_to,
        values=choices,
        state="readonly"
    ).pack(fill="x", pady=5)

    def convert_metric():

        try:
            value = float(metric_value.get())

            meters = value * units[metric_from.get()]

            result = meters / units[metric_to.get()]

            metric_result.set(
                f"Result: {result:.6g} {metric_to.get()}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number."
            )

    ttk.Button(
        metric_tab,
        text="Convert",
        command=convert_metric
    ).pack(pady=12)

    ttk.Label(
        metric_tab,
        textvariable=metric_result,
        font=("Arial", 12, "bold")
    ).pack(pady=10)

    # TEMPERATURE CONVERTER

    ttk.Label(
        temperature_tab,
        text="Temperature Converter",
        font=("Arial", 14, "bold")
    ).pack(pady=10)

    temp_value = tk.StringVar()
    temp_from = tk.StringVar(value="Celsius (°C)")
    temp_to = tk.StringVar(value="Fahrenheit (°F)")
    temp_result = tk.StringVar(value="Result will appear here.")

    temp_units = [
        "Celsius (°C)",
        "Fahrenheit (°F)",
        "Kelvin (K)"
    ]

    ttk.Label(
        temperature_tab,
        text="Enter Temperature:"
    ).pack()

    ttk.Entry(
        temperature_tab,
        textvariable=temp_value
    ).pack(fill="x", pady=5)

    ttk.Label(
        temperature_tab,
        text="Convert From:"
    ).pack()

    ttk.Combobox(
        temperature_tab,
        textvariable=temp_from,
        values=temp_units,
        state="readonly"
    ).pack(fill="x", pady=5)

    ttk.Label(
        temperature_tab,
        text="Convert To:"
    ).pack()

    ttk.Combobox(
        temperature_tab,
        textvariable=temp_to,
        values=temp_units,
        state="readonly"
    ).pack(fill="x", pady=5)

    def to_celsius(value, unit):

        if unit == "Celsius (°C)":
            return value

        elif unit == "Fahrenheit (°F)":
            return (value - 32) * 5 / 9

        else:
            return value - 273.15

    def from_celsius(value, unit):

        if unit == "Celsius (°C)":
            return value

        elif unit == "Fahrenheit (°F)":
            return (value * 9 / 5) + 32

        else:
            return value + 273.15

    def convert_temperature():

        try:
            value = float(temp_value.get())

            celsius = to_celsius(
                value,
                temp_from.get()
            )

            if celsius < -273.15:
                raise ValueError(
                    "Temperature cannot be below absolute zero."
                )

            result = from_celsius(
                celsius,
                temp_to.get()
            )

            temp_result.set(
                f"Result: {result:.2f} {temp_to.get()}"
            )

        except ValueError as error:
            messagebox.showerror(
                "Invalid Input",
                str(error) or "Please enter a valid number."
            )

    ttk.Button(
        temperature_tab,
        text="Convert",
        command=convert_temperature
    ).pack(pady=12)

    ttk.Label(
        temperature_tab,
        textvariable=temp_result,
        font=("Arial", 12, "bold")
    ).pack(pady=10)

    return frame