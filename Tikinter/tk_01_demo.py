#used to work with GUI
import tkinter as tk
window=tk.Tk()  #creating the window
window.title("Fatema first Tkinter prog") #setting the title of window
#setting the dimenssion of the layout
window.geometry("600x500+290+10") #(widht x hieght +from x-axis, from y-axis)
#adding the widget
#label used to display text on the window
#button: contain the text and do some task
#enter: used to get any entry from the user in the form of text
#frame: rectangular widget used to give padding
#canvas
#photo object
#creating the labe;
greeting=tk.Label(text="Hello Learners and welcome to tkinter program")
#place the label on the window
greeting.place(x=190,y=190)  #coordinate
#pack()  
#place() places the widget in 2d window using the x and y absolute coordinate
#grid()  places the widget in 2d grid using the row and column abs coordinate
#use only one positioninin method through out the window
label=tk.Label(text="hello learners welocme to tikinter",fg= "white" ,bg="green") #setting text and fore ground and back ground color 
label.place(x=190,y=210)
label2=tk.Label(text="I am happy to learn tkinter",fg="black",bg="pink",width="30",height="10")
label2.place(x=190,y=10)

#button widget
bt=tk.Button(text="Click me",fg="red",bg="yellow",width="8",height="2",font="45")
e=tk.Entry(bg="pink",fg="black",width="30",border="2",name="text",)
bt.place(x=10,y=10)
e.place(x=10,y=300)
window.mainloop()

