import tkinter as tk
def check_strength(*args):
    password = password_entry.get()
    length = len(password)
    if length == 0:
        result_label.config(text="Enter a password", fg="black")
    elif length < 5:
        result_label.config(text="Strength: Weak 🔴", fg="red")
    elif length < 10:
        result_label.config(text="Strength: Medium 🟠", fg="orange")
    else:
        result_label.config(text="Strength: Strong 🟢", fg="green")
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x250")
root.config(padx=30, pady=30)
title = tk.Label(root, text="Password Checker", font=("Arial", 18, "bold"))
title.pack(pady=10)
tk.Label(root, text="Enter Password:", font=("Arial", 10)).pack()
password_var = tk.StringVar()
password_var.trace_add("write", check_strength)
password_entry = tk.Entry(root, textvariable=password_var, show="*", font=("Arial", 12), width=25)
password_entry.pack(pady=5)
result_label = tk.Label(root, text="Enter a password", font=("Arial", 12, "bold"))
result_label.pack(pady=20)
root.mainloop()