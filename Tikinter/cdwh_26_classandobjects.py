from tkinter import *
class GUI(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("600x400")
    def status(self):
        self.var=StringVar()
        self.var.set("Ready")
        self.lab=Label(self,textvariable=self.var,relief="sunken",anchor="w")
        self.lab.pack(side="bottom",fill="x")
    def click(self):
        print("Button Clicked")    
    def Createbtn(self,inptext):
        Button(text=inptext,command=self.click).pack()

if __name__=='__main__':
    window=GUI()
    window.status()
    window.Createbtn("Upload")
    window.mainloop() 
