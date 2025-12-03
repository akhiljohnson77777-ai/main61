import tkinter as tk
from tkinter import messagebox
from datetime import date

def calculate_age():
    try:
        name = entry_name.get().strip()
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        birthday = date(year, month, day)
        today = date.today()

        if birthday > today:
            messagebox.showerror("Invalid Date", "Birthdate cannot be in the future.")
            return

        age = today.year - birthday.year - ((today.month, today.day) < (birthday.month, birthday.day))

        result_var.set(f"Hello {name}! You are {age} years old.")
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for date, month, and year.")

root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x400")

label_name = tk.Label(root, text="Name:")
label_name.grid(row=0, column=0, padx=10, pady=10, sticky="e")
entry_name = tk.Entry(root, width=25)
entry_name.grid(row=0, column=1, padx=10, pady=10)

label_day = tk.Label(root, text="Day:")
label_day.grid(row=1, column=0, padx=10, pady=10, sticky="e")
entry_day = tk.Entry(root, width=25)
entry_day.grid(row=1, column=1, padx=10, pady=10)

label_month = tk.Label(root, text="Month:")
label_month.grid(row=2, column=0, padx=10, pady=10, sticky="e")
entry_month = tk.Entry(root, width=25)
entry_month.grid(row=2, column=1, padx=10, pady=10)

label_year = tk.Label(root, text="Year:")
label_year.grid(row=3, column=0, padx=10, pady=10, sticky="e")
entry_year = tk.Entry(root, width=25)
entry_year.grid(row=3, column=1, padx=10, pady=10)
calc_button = tk.Button(root, text="Calculate Age", command=calculate_age)
calc_button.grid(row=4, column=0, columnspan=2, pady=20)
result_var = tk.StringVar()
result_label = tk.Label(root, textvariable=result_var, fg="blue", font=("Arial", 14))
result_label.grid(row=5, column=0, columnspan=2, pady=10)

root.mainloop()