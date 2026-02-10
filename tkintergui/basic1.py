import tkinter as tk
from tkinter import messagebox

def on_button_click():

    name = entry_field.get()

    if name:
        messagebox.showinfo("Hello", f"Hello, {name}!")
        lbl_result(config(text=f"Welcome, {name}!"))

    else:
        messagebox.showwarning("Input Error", "Please enter your name.")

root = tk.Tk()
root.title("Simple Tkinter App")
root.geometry("300x200")

frame = tk.Frame(root,bg="LightGrey",pady=10)

frame.pack(fill = 'x')

lbl_instruction=tk.Label(frame, text = "Enter name: ", font = ("Arial", 12))
lbl_instruction.pack()

entry_field = tk.Entry(frame,width=20)
entry_field.pack(pady=5)

btn_submit = tk.Button(root,text="Submit", bg = "blue", fg = "white", command=on_button_click)
btn_submit.pack(pady=10)

lbl_result = tk.Label(root,text="Waiting...",fg = "red")
lbl_result.pack()

root.mainloop()