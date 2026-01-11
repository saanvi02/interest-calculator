import tkinter as tk
import math

root = tk.Tk()
root.title("Interest Calculator")
root.geometry("400x300")

def calculate():
    P = float(principal_entry.get())
    T = float(time_entry.get())
    R = float(rate_entry.get())

    simple_interest = (P * T * R) / 100

    compound_interest = P * ((1 + R/100) ** T) - P

    si_label.config(text=f"Simple Interest: {simple_interest:.2f}")
    ci_label.config(text=f"Compound Interest: {compound_interest:.2f}")

title_label = tk.Label(root, text="Simple & Compound Interest Calculator",
                       font=("Arial", 14, "bold"))
title_label.pack(pady=10)

tk.Label(root, text="Principal Amount:").pack()
principal_entry = tk.Entry(root)
principal_entry.pack(pady=5)

tk.Label(root, text="Time Period:").pack()
time_entry = tk.Entry(root)
time_entry.pack(pady=5)

tk.Label(root, text="Rate of Interest:").pack()
rate_entry = tk.Entry(root)
rate_entry.pack(pady=5)

calculate_button = tk.Button(root, text="Calculate", command=calculate)
calculate_button.pack(pady=10)

si_label = tk.Label(root, text="Simple Interest:")
si_label.pack()

ci_label = tk.Label(root, text="Compound Interest:")
ci_label.pack()

root.mainloop()
