# creating the Event Handling in tkinter
import tkinter as tk
window=tk.Tk()
window.title("Event Handling in kinter")
window.geometry("600x400")
def func(event):
    print(f"My name is Fatema. you clicked on the button : {event.x} , {event.y}")
label=tk.Label(text="Event Handling in kinter ",bg="black",fg="white",font=("Arial",15,"bold"))
label.pack()
btn=tk.Button(window,text="Click me!",height="2",width="20",bg="blue",fg="white",borderwidth="2",relief="sunken")
btn.pack()

#binding the vnt
# btn.bind('<Button-1>',func)  #click
btn.bind('<Double-1>',func)  #double click
window.mainloop()