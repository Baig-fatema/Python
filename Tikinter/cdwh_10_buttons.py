#buttons in the python
import tkinter as tk
window=tk.Tk()
window.geometry("600x300")
window.title("Buttons in tkinter")
frame=tk.Frame(window,borderwidth=6,bg="grey",relief="sunken")
frame.pack(side="left",anchor="nw")
def hello():
    print("Hello Tinter Button")
b1=tk.Button(frame,fg="red",text="Print Now!",command=hello)
b1.pack(side="left")
def Name():
    print("Name is Fatema")
b2=tk.Button(frame,fg="red",text="Tell me Name Now!",command=Name)
b2.pack(side="left")
def Age():
    print("My Age is 19")
b3=tk.Button(frame,fg="red",text="Tell me Age Now!",command=Age)
b3.pack(side="left")
window.mainloop()