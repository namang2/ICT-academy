import tkinter as tk

def on_click():
    label1.config("button is clicked")

root=tk.Tk()
root.title("this is my widget")

root.geometry("300x400")

label1=tk.Label(root,text="this is a label")
label1.grid(row=0,column=0,padx=10,pady=10,sticky="w")

button=tk.Button(root,text="click me",command=on_click)
button.grid(row=0,column=1,padx=10,pady=10,sticky="e")

entry=tk.Entry(root)
entry.grid(row=1,column=1,columnspan=2,padx=10,pady=10,sticky="ew")

text=tk.Text(root,height=5,width=30)
text.grid(row=2,column=0,columnspan=2,padx=10,pady=10,sticky="ew")

checkbutton=tk.Checkbutton(root,text="check me")
checkbutton.grid(row=3,column=0,columnspan=2,padx=10,pady=10,sticky="w")

radiobutton1=tk.Radiobutton(root,text="option 1",value=1)
radiobutton1.grid(row=3,column=1,columnspan=2,padx=10,pady=10,sticky="e")

radiobutton2=tk.Radiobutton(root,text="option 2",value=2)
radiobutton2.grid(row=4,column=1,columnspan=2,padx=10,pady=10,sticky="e")


root.mainloop()