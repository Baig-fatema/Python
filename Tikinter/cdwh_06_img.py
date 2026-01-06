#displaying the image in kinter
import tkinter as tk
from PIL import Image,ImageTk
import os
Window=tk.Tk()
Window.title("Displaying the Image ")
Window.geometry("600x400")
Window.minsize(400,300)
#for png images
# img=tk.PhotoImage(file="E:\\pythonprog\\Tikinter\\baig fatema.png")
# lable_img=tk.Label(image=img)
# lable_img.pack()
#kinter doesnot support jpg image
#import Image and ImageTK from PIL
#for jpg image

jpg=Image.open("E:\\pythonprog\\Tikinter\\photo.jpeg")
photo=ImageTk.PhotoImage(jpg)
jpg_label=tk.Label(image=photo)
jpg_label.pack()
# Mode to be set 
# mode = 0o666
# # flags
# flags = os.O_RDWR | os.O_CREAT
# path="E:\\pythonprog\\Tikinter\\photo.jpeg"
# fd = os.open(path, flags, mode)
# data=tk.TK(os.read(fd,90))
# d_label=tk.Label(data)
# d_label.pack()
Window.mainloop()