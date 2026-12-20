
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================
# UNIT CONVERTER APPLICATION
# =====================================

root = tk.Tk()
root.title("Unit Converter")
root.geometry("450x570")
root.resizable(False, False)
root.configure(bg="#172b42")

# =====================================
# CONVERSION OPTIONS
# =====================================

temperature_options = [
    "Celsius to Fahrenheit",
    "Fahrenheit to Celsius",
    "Celsius to Kelvin",
    "Kelvin to Celsius"
]

metric_options = [
    "Kilometer to Meter",
    "Meter to Kilometer",
    "Meter to Centimeter",
    "Centimeter to Meter",
    "Gram to Kilogram",
    "Kilogram to Gram"
]

# =====================================
# TITLE
# =====================================

title = tk.Label(
    root,
    text="UNIT CONVERTER",
    font=("Arial", 25, "bold"),
    bg="#172b42",
    fg="white"
)
title.pack(pady=(25, 5))

subtitle = tk.Label(
    root,
    text="Temperature & Metric Scale",
    font=("Arial", 12),
    bg="#172b42",
    fg="#a9c5d9"
)
subtitle.pack(pady=5)

# =====================================
# MAIN FRAME
# =====================================

frame = tk.Frame(
    root,
    bg="#28445e",
    padx=25,
    pady=25
)
frame.pack(padx=25, pady=25, fill="both")

# =====================================
# CONVERTER TYPE
# =====================================

tk.Label(
    frame,
    text="SELECT CONVERTER",
    font=("Arial", 11, "bold"),
    bg="#28445e",
    fg="white"
).pack(anchor="w", pady=5)

converter_type = ttk.Combobox(
    frame,
    values=["Temperature", "Metric Scale"],
    state="readonly",
    font=("Arial", 12)
)
converter_type.pack(fill="x", pady=8)
converter_type.set("Temperature")

# =====================================
# CONVERSION SELECTION
# =====================================

tk.Label(
    frame,
    text="SELECT CONVERSION",
    font=("Arial", 11, "bold"),
    bg="#28445e",
    fg="white"
).pack(anchor="w", pady=5)

conversion = ttk.Combobox(
    frame,
    state="readonly",
    font=("Arial", 11)
)
conversion.pack(fill="x", pady=8)

# =====================================
# INPUT VALUE
# =====================================

tk.Label(
    frame,
    text="ENTER VALUE",
    font=("Arial", 11, "bold"),
    bg="#28445e",
    fg="white"
).pack(anchor="w", pady=5)

entry = tk.Entry(
    frame,
    font=("Arial", 15),
    justify="center"
)
entry.pack(fill="x", pady=8)

# =====================================
# RESULT DISPLAY
# =====================================

tk.Label(
    frame,
    text="RESULT",
    font=("Arial", 11, "bold"),
    bg="#28445e",
    fg="white"
).pack(anchor="w", pady=5)

result_label = tk.Label(
    frame,
    text="0",
    font=("Arial", 23, "bold"),
    bg="#203950",
    fg="#67c6a5",
    pady=15
)
result_label.pack(fill="x", pady=8)

# =====================================
# UPDATE CONVERSION OPTIONS
# =====================================

def update_options(event=None):

    selected = converter_type.get()

    if selected == "Temperature":
        conversion["values"] = temperature_options
        conversion.set(temperature_options[0])

    else:
        conversion["values"] = metric_options
        conversion.set(metric_options[0])


converter_type.bind("<<ComboboxSelected>>", update_options)

# Set initial options
update_options()

# =====================================
# CONVERT FUNCTION
# =====================================

def convert():

    try:
        value = float(entry.get())
        selected = conversion.get()

        # TEMPERATURE CONVERSION

        if selected == "Celsius to Fahrenheit":
            result = (value * 9/5) + 32
            unit = "°F"

        elif selected == "Fahrenheit to Celsius":
            result = (value - 32) * 5/9
            unit = "°C"

        elif selected == "Celsius to Kelvin":
            result = value + 273.15
            unit = "K"

        elif selected == "Kelvin to Celsius":
            result = value - 273.15
            unit = "°C"

        # METRIC CONVERSION

        elif selected == "Kilometer to Meter":
            result = value * 1000
            unit = "m"

        elif selected == "Meter to Kilometer":
            result = value / 1000
            unit = "km"

        elif selected == "Meter to Centimeter":
            result = value * 100
            unit = "cm"

        elif selected == "Centimeter to Meter":
            result = value / 100
            unit = "m"

        elif selected == "Gram to Kilogram":
            result = value / 1000
            unit = "kg"

        elif selected == "Kilogram to Gram":
            result = value * 1000
            unit = "g"

        else:
            messagebox.showwarning(
                "Warning",
                "Please select a conversion."
            )
            return

        # Validate temperature
        if selected == "Kelvin to Celsius" and value < 0:
            raise ValueError("Kelvin cannot be negative.")

        if selected == "Celsius to Kelvin" and value < -273.15:
            raise ValueError("Temperature is below absolute zero.")

        if selected == "Fahrenheit to Celsius" and value < -459.67:
            raise ValueError("Temperature is below absolute zero.")

        # Display result
        result_label.config(
            text=f"{result:,.2f} {unit}"
        )

    except ValueError as error:

        messagebox.showerror(
            "Invalid Input",
            str(error) if str(error) else "Please enter a valid number."
        )


# =====================================
# CLEAR FUNCTION
# =====================================

def clear():

    entry.delete(0, tk.END)
    result_label.config(text="0")


# =====================================
# BUTTONS
# =====================================

button_frame = tk.Frame(
    root,
    bg="#172b42"
)
button_frame.pack(pady=5)

convert_button = tk.Button(
    button_frame,
    text="CONVERT",
    font=("Arial", 12, "bold"),
    bg="#67c6a5",
    fg="#172b42",
    width=15,
    command=convert
)
convert_button.grid(row=0, column=0, padx=5)

clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    font=("Arial", 12, "bold"),
    bg="#e8a5a5",
    fg="#172b42",
    width=15,
    command=clear
)
clear_button.grid(row=0, column=1, padx=5)

# =====================================
# RUN APPLICATION
# =====================================

root.mainloop()

