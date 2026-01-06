import tkinter
from PIL import ImageTk,Image
from tkinter import messagebox
window=tkinter.Tk()
def show():
    mylabel=tkinter.Label(window,text=f"Value: {var.get()}").pack()
window.geometry("600x400")
window.title("Drop down Box")
var=tkinter.StringVar()
var.set("Monday")
drop=tkinter.OptionMenu(window,var,"Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")
drop.pack(pady=10,padx=10)

mybtn=tkinter.Button(window,text="Show Selection",command=show).pack(padx=10,pady=10)
# mybtn=tkinter.Button(window,text="Show Selection",command=show)
window.mainloop()