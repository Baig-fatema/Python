#frames in the python
import tkinter as tk
window=tk.Tk()
window.geometry("600x300")
window.title("Frames in tkinter")
f1=tk.Frame(window,bg="grey",borderwidth=6,relief="sunken")
f1.pack(side="left",fill="y")
f2=tk.Frame(window,borderwidth=9,bg="grey",relief="sunken")
f2.pack(side="top",fill="x")
label=tk.Label(f1,text="project in tkinter - PYCHARM")
label.pack(pady=142)
label=tk.Label(f2,text="Welcome to sublime text")
label.pack()

window.mainloop()