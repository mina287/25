import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Price Calculator")
root.geometry("300x150")

tk.Label(root, text="Price:").grid(row=0, column=0, padx=5, pady=5)
price = tk.Entry(root)
price.grid(row=0, column=1, padx=5, pady=5)

tk.Label(root, text="Discount (%):").grid(row=1, column=0, padx=5, pady=5)
discount = tk.Entry(root)
discount.grid(row=1, column=1, padx=5, pady=5)

result = tk.Label(root, text="Net Price: 0.00", fg="blue")
result.grid(row=2, column=0, columnspan=2, pady=10)

def calc():
    try:
        p = float(price.get())
        d = float(discount.get())
        net = p - (p * d / 100)
        result.config(text=f"Net Price: {net:.2f}")
    except:
        messagebox.showerror("Error", "Invalid input!")

tk.Button(root, text="Calculate", command=calc).grid(row=3, column=0, columnspan=2, pady=5)

root.mainloop()