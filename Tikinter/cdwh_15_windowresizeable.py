import tkinter as tk
window=tk.Tk()
window.geometry("600x400")
window.title("Resize the Window")
def fun():
    window.geometry(f"{x_entry.get()}x{y_entry.get()}")
lab1=tk.Label(window,text=" Window Resizeable ",width="600",bg="black",fg="white",font=("Arial",20,"bold"))
lab1.pack()
x_axis=tk.Label(text="Enter the x-axis coordinate: ",font=("Arial",15,"bold"),padx="20",pady="50")
y_axis=tk.Label(text="Enter the y-axis coordinate: ",font=("Arial",15,"bold"),padx="20",pady="50")
x_axis.pack()

x=tk.StringVar()
y=tk.StringVar()
x_entry=tk.Entry(window,textvariable=x)
x_entry.pack()
y_entry=tk.Entry(window,textvariable=y)
y_axis.pack()
y_entry.pack()

btn=tk.Button(text="Click me",width="30",font=("Arial",15,"bold"),bg="green",fg="red",borderwidth="2",relief="sunken",padx="20",pady="30",command=fun)
btn.pack()
# btn.bind('<Button-1>',fun)
window.mainloop()