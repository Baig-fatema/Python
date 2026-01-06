#widgets and attributes
import tkinter as tk
Window=tk.Tk()
Window.title("widgets and Attributes")
#pack()  block wise positioning
#grid()  row and column wise
#place()   x cordinates  and y coordinates positioning
Window.geometry("600x300") #widht x height
#max size
#label ,geometry ,maxsize,minsize
Window.minsize(400,100)  #width, height
Window.maxsize(1000,900)  #width, height
#creating the label
label=tk.Label(text="This is our fist tkinter program",bg="yellow",fg="green",height=2,width=40,font=("Arial",15,"bold"))
label.pack()  
# label.place(x=30,y=100)
# label.grid(row=2)

Window.mainloop()
