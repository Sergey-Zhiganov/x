import tkinter as tk
from tkinter import ttk

def calculate():
    result_field.config(state="normal")
    result_field.delete(0, tk.END)
    result_field.insert(0, "Hello World!")
    result_field.config(state="readonly")

def validate_input(P):
    if P == "" or P == "-":
        return True
    try:
        float(P)
        return True
    except ValueError:
        return False

def check_fields():
    if input1.get() and input2.get():
        equals_button.config(state=tk.NORMAL)
    else:
        equals_button.config(state=tk.DISABLED)

root = tk.Tk()
root.title("Calculator")
root.geometry("300x200")

vcmd = (root.register(validate_input), '%P')

input1 = tk.StringVar()
input1.trace('w', lambda *args: check_fields())
field1 = ttk.Entry(root, textvariable=input1, validate="key", validatecommand=vcmd)
field1.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

plus_label = ttk.Label(root, text="+", font=("Arial", 14))
plus_label.grid(row=1, column=0, pady=5)

input2 = tk.StringVar()
input2.trace('w', lambda *args: check_fields())
field2 = ttk.Entry(root, textvariable=input2, validate="key", validatecommand=vcmd)
field2.grid(row=2, column=0, padx=10, pady=5, sticky="ew")

equals_button = ttk.Button(root, text="=", command=calculate, state=tk.DISABLED)
equals_button.grid(row=3, column=0, pady=10)

result_field = ttk.Entry(root, state="readonly")
result_field.grid(row=4, column=0, padx=10, pady=5, sticky="ew")

root.columnconfigure(0, weight=1)

root.mainloop()