import tkinter as tk
from tkinter import PhotoImage

root=tk.Tk()

root.title("hello,this is a simple gui program using tkinter")

# it is used for importing photo and adding the photo in component
icon=PhotoImage(file='google.png')

# isme hum default true bhej raha hai
root.iconphoto(True,icon) 

root.geometry("300x200")

#run the main event loop
root.mainloop()

