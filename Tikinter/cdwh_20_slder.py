import tkinter as tk
import tkinter.messagebox as msg
window=tk.Tk()
window.title("Slider in python")
window.geometry("600x500")
#vertical
# myslider=tk.Scale(window,from_=0,to=455)
# myslider.pack()
def getdollar():
    msg.showinfo("Dollar Credited: ",f"you have Credited {myslider2tk.get()} dollars to your bank account!")
label=tk.Label(text="Crediting the amount to your bank account",justify="center")
label.pack()
myslider2tk=tk.Scale(window,from_=0,to=5500,orient="horizontal")  #,tickinterval=5
# setting the initial value
myslider2tk.set(10)
#setting the interval
btn=tk.Button(text="Get Dollar",padx=4,pady=2,command=getdollar)

myslider2tk.pack()
btn.pack()

label2=tk.Label(text="User Rating",pady=4,font=("Arial",15,"bold"),fg="red")

label2.pack()
def rate():
    m=msg.showinfo("Customer Rating","thanks for your rating")
    with open("rate.txt","a") as file:
        file.write(f"Customer rate: {rateslider.get()}\n")
rateslider=tk.Scale(window,from_=0,to=10,orient="horizontal")
ratebtn=tk.Button(text="Rate us",pady=2,padx=4,command=rate)
rateslider.pack()
ratebtn.pack()
window.mainloop()