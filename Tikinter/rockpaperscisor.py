import tkinter as tk
import random
window=tk.Tk()
window.title("Rock,Paper and Scisor Game")
window.geometry("600x600")
heading=tk.Label(window,width="600",text="Rock,Paper and Scisor Game",font=("Arial",25,"bold"),bg="black",fg="white")
heading.pack()
def sub():
     if((userEntry.get().upper()=="SCISOR" and comEntry.get().upper()=="PAPER") or (userEntry.get().upper()=="PAPER" and comEntry.get().upper()=="ROCK") or (userEntry.get().upper()=="ROCK" and comEntry.get().upper()=="SCISOR")):
          win=tk.Label(text=f"User Win! computer Choice: {comEntry.get().upper()}, User Choice: {userEntry.get().upper()}",font=("Arial",15,"bold"),bg="pink",fg="green",width=300,padx="20",pady="10")
          win.pack()
     elif((comEntry.get().upper()=="SCISOR" and userEntry.get().upper()=="PAPER") or (comEntry.get().upper()=="PAPER" and userEntry.get().upper()=="ROCK") or(comEntry.get().upper()=="ROCK" and userEntry.get().upper()=="SCISOR") ):
         win=tk.Label(text=f"Computer Win! computer Choice: {comEntry.get().upper()}, User Choice: {userEntry.get().upper()}",font=("Arial",15,"bold"),bg="pink",fg="green",width=300,padx="20",pady="10")
         win.pack()
     else:
        win=tk.Label(text=f"Tie! computer Choice: {comEntry.get().upper()}, User Choice: {userEntry.get().upper()}",font=("Arial",15,"bold"),bg="pink",fg="green",width=300,padx="20",pady="10")
        win.pack()

               
userlabel=tk.Label(text="User Choice: ",font=("Arial",15,"bold"),padx="20",pady="30")
complabel=tk.Label(text="Computer Choice: ",font=("Arial",15,"bold"),padx="20",pady="30")
rand=random.choice(["ROCK","PAPER","SCISOR"])
user=tk.StringVar()
comp=tk.StringVar()
comp.set(rand)
userEntry=tk.Entry(window,textvariable=user,justify="center",font=("Arial",15,"bold"),width="20",fg="blue",border=1)
comEntry=tk.Entry(window,textvariable=comp,justify="center",font=("Arial",15,"bold"),width="20",fg="blue",border=1)
userlabel.pack()
userEntry.pack()
complabel.pack()
comEntry.pack()
btn=tk.Button(text="Play!",font=("Arial",20,"bold"),padx="20",pady="10",bg="green",fg="white",borderwidth="3",relief="sunken",border=2,command=sub)
btn.pack()
window.mainloop()