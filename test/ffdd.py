import tkinter as tk

root = tk.Tk()
root.title("Simple Dashboard")

welcome_label = tk.Label(root, text="Welcome to your Dashboard!", font=("Arial", 16))
welcome_label.pack(pady=20)

info_label = tk.Label(root, text="This is a simple dashboard.", font=("Arial", 12))
info_label.pack(pady=10)

root.mainloop()
