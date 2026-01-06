#Entry Widget in the python
import tkinter as tk
window=tk.Tk()
window.geometry("600x300")
window.title("Entry Widget in tkinter")
heading=tk.Label(text=" Dance Class Registration ",font=("Arial",20,"bold"),bg="black",fg="white",justify="center")
heading.grid(column=6)
name=tk.Label(text="Name: ",font=("Arial",15))
father=tk.Label(text="Father's Name: ",font=("Arial",15))
address=tk.Label(text="Address : ",font=("Arial",15))
contact=tk.Label(text="Contact : ",font=("Arial",15))
name.grid(row=3,column=1)
father.grid(row=6,column=1)
address.grid(row=9,column=1)
contact.grid(row=12,column=1)
nameval=tk.StringVar()
fatherval=tk.StringVar()
addval=tk.StringVar()
conval=tk.StringVar()

nameentry=tk.Entry(window,textvariable=nameval)
fatherentry=tk.Entry(window,textvariable=fatherval)
addentry=tk.Entry(window,textvariable=addval)
conentry=tk.Entry(window,textvariable=conval)

nameentry.grid(row=3,column=3)
fatherentry.grid(row=6,column=3)
addentry.grid(row=9,column=3)
conentry.grid(row=12,column=3)
def submit():
    f=open("form.txt","a")
    f.write(nameval.get())
    f.write("\n")
    f.write(fatherval.get())
    f.write("\n")
    f.write(addval.get())
    f.write("\n")
    f.write(conval.get())
    f.write("\n")
    f.close()


btn=tk.Button(window,text="Submit",font=("Arial",15,"bold"),bg="green",fg="white",command=submit)
btn.grid(row=15,column=3)

window.mainloop()

