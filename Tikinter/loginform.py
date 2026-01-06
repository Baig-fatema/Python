import tkinter as tk
from tkinter import messagebox as msg
import csv
window=tk.Tk()
window.title("Login Form")
window.geometry("500x400")
window.minsize(height="300",width="400")
window.config(bg='#333333')
def login():
    if(uservar.get()==""):
        msg.showerror("Error!","Please enter the Username")
        return
    elif(passvar.get()==""):
        msg.showerror("Error!","Please enter the Password")
        return    
    with open('loginform.csv') as file:
        d=csv.reader(file)
        for line in d:
            print(line)
            if(line[0]==uservar.get() and line[1]==passvar.get()):
                msg.showinfo("Login Info",f"Login Successfull username {uservar.get()} Password {passvar.get()}")
                username_Entry.delete(0,tk.END)
                password_entry.delete(0,tk.END)
                return
            
    msg.showwarning("Invalid Credentials!",f"Username: {uservar.get()} and Password: {passvar.get()} doesn't Exist.")
                
frame=tk.Frame(bg='#333333')
lab=tk.Label(frame,text="Login Form",font=("Arial",33,"bold"),fg="#ff3399",bg="#333333",pady=50)
# creating the widgets
uservar=tk.StringVar()
passvar=tk.StringVar()
username_label=tk.Label(frame,text="Username",font=("Arial",16),bg='#333333',fg="#FFFFFF")
username_Entry=tk.Entry(frame,font=("Arial",16),textvariable=uservar)
password_entry=tk.Entry(frame,show="*",font=("Arial",16),textvariable=passvar)
password_label=tk.Label(frame,text="Password",font=("Arial",16),bg='#333333',fg="#FFFFFF")
login_btn=tk.Button(frame,font=("Arial",16),text="Login",bg="#ff3399",fg="#FFFFFF",command=login)

#placing the widgets
lab.grid(row=0,column=0,columnspan=2,sticky="news",pady=40)  #take up the size 
username_label.grid(row=1,column=0)
username_Entry.grid(row=1,column=1,pady=20)
password_label.grid(row=2,column=0)
password_entry.grid(row=2,column=1,pady=20)
login_btn.grid(row=3,column=0,columnspan=2,pady=30)

frame.pack()

window.mainloop()