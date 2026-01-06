import tkinter as tk
window=tk.Tk()
window.title("List Box widget")
window.geometry("600x400")
lbx=tk.Listbox(window)
i=0
def add():
    global i
    lbx.insert(1,f"{i+1}")
    i=i+1
lbx.pack()
lbx.insert(1,"First Item of a List box")
tk.Button(text="Add Item",master=window,command=add).pack()
window.mainloop()