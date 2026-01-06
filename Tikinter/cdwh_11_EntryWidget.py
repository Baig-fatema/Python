#Entry Widget in the python
import tkinter as tk
window=tk.Tk()
window.geometry("600x300")
window.title("Entry Widget in tkinter")
#grid LAyout
lab1=tk.Label(window,text="User Name: ")
lab2=tk.Label(window,text="Password: ")
lab1.grid()
lab2.grid(row=1)

#entry (input )
#var classes in tkinter
#boolean var,tuple_var,int_Vat,String_var
userval=tk.StringVar()
passval=tk.StringVar()
def getvals():
    print("USer name:",userval.get())
    print("Password: ",passval.get())
userentry=tk.Entry(window,textvariable=userval)
passentry=tk.Entry(window,textvariable=passval)
userentry.grid(row=0,column=1)
passentry.grid(row=1,column=1)
btn=tk.Button(window,text="Submit",borderwidth=2,relief="sunken",bg="green",command=getvals).grid(row=3,column=1)
window.mainloop()