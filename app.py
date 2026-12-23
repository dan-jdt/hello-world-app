import tkinter as tk

root = tk.Tk()
root.title("Hello World App")
root.geometry("320x150")

label = tk.Label(root, text="Hello World", font=("Arial", 20))
label.pack(expand=True)

root.mainloop()
