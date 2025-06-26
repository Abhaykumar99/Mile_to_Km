from tkinter import *

def convert():
    # Get input, calculate, display result
    try:
        miles = float(entry.get())
        km = round(miles * 1.60934, 4)
        result_label.config(text=f"{km} Km")
    except ValueError:
        result_label.config(text="Enter a number!")

# ── Window setup ──────────────────────────
window = Tk()
window.title("Day 27 – Mile to KM Converter")
window.config(padx=20, pady=20)

# ── Widgets ───────────────────────────────
entry = Entry(width=10)
entry.grid(row=0, column=1, padx=10, pady=10)

miles_label = Label(text="Miles")
miles_label.grid(row=0, column=2)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(row=1, column=0)

result_label = Label(text="0 Km", font=("Arial", 14, "bold"))
result_label.grid(row=1, column=1)

km_label = Label(text="Km")
km_label.grid(row=1, column=2)

convert_btn = Button(text="Calculate", command=convert)
convert_btn.grid(row=2, column=1, pady=10)

window.mainloop()
