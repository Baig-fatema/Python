import tkinter
from PIL import ImageTk,Image
from tkinter import messagebox
window=tkinter.Tk()
window.geometry("600x400")
window.title("Check box")
def show():
    print(var.get())
    if(var.get()=="On"):
        messagebox.showinfo("Chech value:","the Check box is Selected")
        

var=tkinter.StringVar()
c=tkinter.Checkbutton(window,text="Check this box",variable=var,onvalue="On",offvalue="Off")
c.deselect()
c.pack()

mybtn=tkinter.Button(window,text="Show thw Selection",command=show).pack()
window.mainloop()