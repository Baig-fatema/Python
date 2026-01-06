import tkinter as tk
# import pyshortner as p
import pyshorteners
import pyshorteners.shorteners
window=tk.Tk()
window.title("URL Shortner")
window.geometry("500x404")
window.config(background="#333333")
window.minsize(height=280,width=350)
def generator():
    short=pyshorteners.Shortener()
    short_url=short.tinyurl.short(strvar.get())
    strvar2.set(short_url)

heading=tk.Label(text="Short URL Generator",bg="purple",fg="pink",font=("Arial",30,"bold"),justify="center").pack()
label1=tk.Label(window,text="Enter the Long URL: ",bg="#333333",fg="white",font=("Arial",20)).pack(pady=22)
strvar=tk.StringVar()
entry1=tk.Entry(window,textvariable=strvar,font=("Arial",10),width=40).pack(pady=22)
strvar2=tk.StringVar()
label2=tk.Label(window,text="Short URL generated",bg="#333333",fg="white",font=("Arial",20)).pack(pady=22)
entry2=tk.Entry(window,font=("Arial",10),width=40,textvariable=strvar2).pack(pady=22)
btn=tk.Button(text="Generate",command=generator,bg="#ff3399",fg="white",font="Arial 15 bold",justify="center",).pack()
window.mainloop()