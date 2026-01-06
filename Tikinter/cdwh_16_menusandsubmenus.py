import tkinter as tk
window=tk.Tk()
window.geometry("600x400")
window.title("Menues and submenus in tkinter")
def myfile():
    print("This is the File Menu Tab")
#creating the non drop down menu    
mymenu=tk.Menu(window)
mymenu.add_command(label="File",command=myfile)
mymenu.add_command(label="Exit",command=quit) # inbuikt quit

window.config(menu=mymenu)

yourmenu=tk.Menu(window,tearoff=0)
m1=tk.Menu(yourmenu,tearoff=0)
m1.add_command(label="Save",command=myfile)
m1.add_separator()
m1.add_command(label="Save as",command=myfile)
m1.add_command(label="Print",command=myfile)
window.config(menu=yourmenu)
yourmenu.add_cascade(label="File",menu=m1)  #putting the vertical menu in the horizontal menu
window.mainloop()