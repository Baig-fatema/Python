import tkinter as tk
window=tk.Tk()
window.geometry("600x600+220+90")
def cmd():
    label=tk.Label(text="hi learners! welcome to tikinter program",fg="red",bg="pink").pack()
#for adding the functionality use command
btn=tk.Button(text="clikc me",bg="green",fg="black" ,width="20" ,height="2",command=cmd)
btn.pack()
# label=tk.Label(text="Name: ").pack()
# entry=tk.Entry().pack()

name=tk.Label(window,text="Name").place(x=30,y=50)
email=tk.Label(window,text="Email: ").place(x=30,y=90)
password=tk.Label(window,text="Password: ").place(x=30,y=120)
e1=tk.Entry(window).place(x=80,y=50)  #here window is master attribute
e2=tk.Entry(window).place(x=80,y=90)
e3=tk.Entry(window).place(x=80,y=120)
def sub():
    leb=tk.Label(text="submitted Successfully!",fg="red",bg="blue").place(x=30,y=190)
btn2=tk.Button(text="submit",fg="black",bg="green",command=sub).place(x=45,y=160)

window.mainloop()