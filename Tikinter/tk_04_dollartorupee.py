import tkinter as tk
window=tk.Tk()
window.geometry("300x250")
window.config(bg='#E9967A')
window.title=("dollar to rupee convertor")

head=tk.Label(text="Dollar to Rupee Convertor",font=("Arial",20),justify="center",bg="black",fg="white",height="5",width="100")
l2=tk.Label(master=window,text="Enter Dollar Amount($): ",height="2",width="20",font=("Arial",15,"bold"),fg="white",bg="#A569BD")
l3=tk.Label(master=window,text="Amount in Rupees(rs): ",height="2",width="20",font=("Arial",15,"bold"),fg="white",bg="#A569BD")

empty_l1=tk.Label(window,bg="#E9967A")
empty_l2=tk.Label(window,bg="#E9967A")

e1=tk.Entry(master=window,font=("Arial",15),width="20",border="2")
t1=tk.Text(master=window,state="disabled",width=30,height=0)
def convert():
    c=int(e1.get())
    f=(82.71)*c
    t1.config(state="normal")
    t1.delete('1.0',tk.END)
    t1.insert(tk.END,f)
    t1.config(state="disabled")
btn1=tk.Button(master=window,text="Convert to Rupee",font=("Arial",15,"bold"),fg="#E9967A",bg="black",height="2",width="15",command=convert)#
head.pack()

l2.place(x=10,y=220)
l3.place(x=1100,y=220)
btn1.place(x=650,y=220)
e1.place(x=10,y=300)
t1.place(x=1100,y=300)
window.mainloop()
