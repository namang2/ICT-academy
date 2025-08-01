import tkinter as tk

root=tk.Tk()
root.title("temperature convertor")
root.geometry("600x600")

num=tk.StringVar()

def on_click():
    number=float(num.get())
    ans=float((number-32)*5/9)
    
    label.config(text=f"{num}F = {ans:2f} C")
    
    num.set("")

label=tk.Label(root,text="enter the fahrenheit value ")
label.grid(row=0,column=0)

entry=tk.Entry(root,textvariable=num)
entry.grid(row=1,column=1)

button=tk.Button(root,text="click me",command=on_click)
button.grid(row=2,column=1)

label=tk.Label(root,text="")
label.grid(row=2,column=1)

root.mainloop()