import tkinter as tk
window=tk.Tk()
window.title("canvas Layout")
canvas_width=800
canvas_height=400
window.geometry(f"{canvas_width}x{canvas_height}")
can_widget=tk.Canvas(window,width=canvas_width,height=canvas_height)
#the line goes from the x1 y1 to x2 y2;
can_widget.pack()
can_widget.create_line(0,0,800,400,fill="red")
can_widget.create_line(0,400,800,4,fill="red")
# top left and bottom, right coordinate
can_widget.create_rectangle(200,200,160,50,fill="blue")

#fitting the text
can_widget.create_text(200,200,text="My name is Fatema",font=("Arial",20,"bold"),fill="green")

#create the oval
# x1,y1, and x2,y2 and 
can_widget.create_oval(600,200,150,90)
can_widget.create_arc(60,60,160,200)

#creating the circle using the oval
can_widget.create_oval(200,300,600,0,fill="red")


window.mainloop()