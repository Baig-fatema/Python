#NEWS PAPER GUI
import tkinter as tk
from PIL import Image,ImageTk
window=tk.Tk()
window.title("NEWS PAPER GUI")
window.geometry("1100x900")
window.minsize(900,600)
heading=tk.Label(text="NEWS PAPER GUI",font=("Arial",20,"bold"),fg="white",bg="black",width="900",height="2",borderwidth="3",relief="sunken")
heading.pack(side="top",padx=10,pady=10)
for i in range(0,3):
    with open(f"img{i+1}.png") as img:
        imagep=Image.open(img)
        imagep.resize(200,200)
        photo=ImageTk.PhotoImage(image=imagep)
        photolabel=tk.Label(image=photo)

window.mainloop()