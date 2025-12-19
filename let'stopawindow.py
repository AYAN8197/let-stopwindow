# Import necessary libraries
from tkinter import *

#setting up the main Window
root = Tk()
root.geometry("400x300")
root.title("main")

# Function to open New (Top Level) Window
def topwin():
    # Setting up Top Window
    top = Toplevel()
    top.geometry("180x180")
    top.title("toplevel")
    # Adding a label widget to Top Window
    l2 = Label(top, text= "This is toplevel window")
    l2.Pack()

    top.mainloop()

# Adding a label and button Widget to Root (Main) Top Window
l = Label(root, text= "This is root window")
btn = Button(root, text = "click here to open another window", command= topwin)

# Arranging widgets
l.pack()
btn.pack()
