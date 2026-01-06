from tkinter import *
window=Tk()
window.title("Calculator ")
window.geometry("600x900")
window.wm_iconbitmap('calc.ico')

scval=StringVar()
scval.set("")

screen=Entry(window,textvariable=scval,font=("Arial",40,"bold"))
screen.pack(fill="x",ipadx=8,pady=10,padx=10)
def click(e):
    global scval
    text=e.widget.cget("text")
    print(text)
    if text=="=":
        if scval.get().isdigit():
            value=int(scval.get())
        else:
            try:
               value=eval(scval.get())
            except Exception   as e:
                print(e)
                value="Erorr!"
        scval.set(value)
        screen.update()        
    elif text=="C":
        scval.set("")
        screen.update()
    else:
        scval.set(scval.get() + text)
        screen.update()

f1=Frame(window,background="grey")
b=Button(f1,text="9",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="8",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="7",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
f1.pack()
# row 2
f1=Frame(window,background="grey")
b=Button(f1,text="6",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="5",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="4",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
f1.pack()
# row 3

f1=Frame(window,background="grey")
b=Button(f1,text="3",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="2",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="1",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
f1.pack()

# row 4
f1=Frame(window,background="grey")
b=Button(f1,text="0",padx="6",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="=",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="C",padx="6",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
f1.pack()

#row 5

f1=Frame(window,background="grey")
b=Button(f1,text="/",padx="10",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="*",padx="9",pady="1",font="lucida 40 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="+",padx="10",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
f1.pack()
#row 6

f1=Frame(window,background="grey")
b=Button(f1,text="-",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text="%",padx="8",pady="2",font="lucida 35 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
b=Button(f1,text=".",padx="9",pady="2",font="lucida 40 bold")
b.pack(side="left",padx="8",pady="2")
b.bind("<Button-1>",click)
f1.pack()


window.mainloop()