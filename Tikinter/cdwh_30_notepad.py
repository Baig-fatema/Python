from tkinter import *
from tkinter.messagebox import *
from tkinter.filedialog import askopenfilename,asksaveasfile
import os
window=Tk()
window.title("Untitled - Notepad GUI")
window.geometry("644x500")
window.wm_iconbitmap('calc.ico')
def newFile():
    global file
    window.title("Untitled - Notepad")
    file=None
    TextArea.delete(1.0,END)   #cleaning the text area
def openFile():
    global file
    file=askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
    if file=="":  #if file is empty
        file=None
    else:
        window.title(os.path.basename(file)+" - Notepad") 
        TextArea.delete(1.0,END)
        f=open(file,"r")
        TextArea.insert(1.0,f.read())
        f.close()




def saveFile():
    global file
    if file==None:
        file=asksaveasfile(initialfile="Untitled.txt",defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
        if file=="":
            file=None
        else:
            # save as a new file
              f=open(file,"w")
              f.write(TextArea.get(1.0,END))
              f.close()
              window.title(os.path.basename(file)+" - Notepad")
    else:
        # save the file
        f=open(file,"w")
        f.write(TextArea.get(1.0,END))
        f.close()

def quit():
    window.destroy()
def cut():
    TextArea.event_generate(("<<Cut>>")) #internally handle the cut

def copy():
    TextArea.event_generate(("<<Copy>>"))

def paste():
    TextArea.event_generate(("<<Paste>>"))

def about():
    showinfo("Notepad","Notepad by Baig Fatema 22-07-2024")
#add text Area
TextArea=Text(window,font=("lucida 13"))
TextArea.pack(fill="both",expand=True)  #whole widht

file=None

# menue bar
menubar=Menu(window)
# file menue 
Filemenu=Menu(menubar,tearoff=0)

# to open new file
Filemenu.add_command(label="New ",command=newFile)
#to open a file
Filemenu.add_command(label="Open",command=openFile)
#svae
Filemenu.add_command(label="Save",command=saveFile)
Filemenu.add_separator()
Filemenu.add_command(label="Exit",command=quit)
menubar.add_cascade(label="File",menu=Filemenu)

#Edit Menue
Editmenu=Menu(menubar,tearoff=0)
Editmenu.add_command(label="Cut",command=cut)
Editmenu.add_command(label="Copy",command=copy)
Editmenu.add_command(label="Paste",command=paste)
menubar.add_cascade(label="Edit",menu=Editmenu)

#help
Helpmenu=Menu(menubar,tearoff=0)
Helpmenu.add_command(label="About Notepad",command=about)
menubar.add_cascade(label="Help",menu=Helpmenu)

window.config(menu=menubar)

# adding the scrolbar
scrolb=Scrollbar(TextArea)
scrolb.pack(side="right",fill="y")
scrolb.config(command=TextArea.yview)
TextArea.config(yscrollcommand=scrolb.set)
window.
window.mainloop()