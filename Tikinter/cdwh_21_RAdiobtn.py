import tkinter as tk
import tkinter.messagebox as msg
window=tk.Tk()
window.title("Radio Button")
window.geometry("600x400")
def Order():
    msg.showinfo("Your Order",f"You Have Ordered {val.get()} thank you")
# creating the radio button
val=tk.StringVar()
val.set("Radio")
tk.Label(text="What would you like to have sir? ",justify="left",padx=14,font=("Arial",15,"bold")).pack()
radio=tk.Radiobutton(window,text="Dosa",padx=14,variable=val,value="Dosa").pack(anchor="w")
radio=tk.Radiobutton(window,text="Idli",padx=14,variable=val,value="Idli").pack(anchor="w")
radio=tk.Radiobutton(window,text="Paratha",padx=14,variable=val,value="Paratha").pack(anchor="w")
radio=tk.Radiobutton(window,text="Samosa",padx=14,variable=val,value="Samosa").pack(anchor="w")
# retriving the value
tk.Button(text="Order Now.",command=Order).pack()



window.mainloop()