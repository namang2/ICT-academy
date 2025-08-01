#understanding function in this

import tkinter as tk

def on_button_click():
    label.config(text="button clicked!")
    
root=tk.Tk()
root.title("gui of button and function")
root.geometry("300x200")

label=tk.Label(root,text="hello! tkinter!")
label.pack(pady=20)

button=tk.Button(root,text="click me",command=on_button_click)
button.pack(pady=20)

root.mainloop()