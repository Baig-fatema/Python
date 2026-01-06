import tkinter as tk
import tkinter.messagebox as msg
window=tk.Tk()
window.title("Message Box in python")
window.geometry("600x500")
def myfile():
    print("Clicked on the main menu tab")

mainmenu=tk.Menu(window,takefocus=0)
filesub=tk.Menu(mainmenu,takefocus=0)
filesub.add_command(label="New File",command=myfile)
filesub.add_command(label="New Text File",command=myfile)
filesub.add_command(label="Open File",command=myfile)
filesub.add_separator()
filesub.add_command(label="Open Folder",command=myfile)
filesub.add_command(label="Open Recent",command=myfile)
window.config(menu=mainmenu)
mainmenu.add_cascade(label="File",menu=filesub)

editsub=tk.Menu(mainmenu,tearoff=0)
editsub.add_command(label="Undo",command=myfile)
editsub.add_command(label="Redo",command=myfile)
editsub.add_separator()
editsub.add_command(label="Cut",command=myfile)
editsub.add_command(label="Copy",command=myfile)
editsub.add_command(label="Paste",command=myfile)
window.config(menu=mainmenu)
mainmenu.add_cascade(label="Edit",menu=editsub)

selectionsub=tk.Menu(mainmenu,tearoff=0)
selectionsub.add_command(label="Select All",command=myfile)
selectionsub.add_command(label="Expand Selection",command=myfile)
selectionsub.add_separator()
selectionsub.add_command(label="Srink selection",command=myfile)
selectionsub.add_command(label="Copy Line Up",command=myfile)

selectionsub.add_command(label="Copy Line Down",command=myfile)
window.config(menu=mainmenu)
mainmenu.add_cascade(label="Selection",menu=selectionsub)

viewsub=tk.Menu(mainmenu,tearoff=0)
viewsub.add_command(label="Command Pallete",command=myfile)
viewsub.add_command(label="Open View",command=myfile)
viewsub.add_separator()
viewsub.add_command(label="Appearance",command=myfile)
viewsub.add_command(label="Explore",command=myfile)
viewsub.add_command(label="Search",command=myfile)
window.config(menu=mainmenu)
mainmenu.add_cascade(label="View",menu=viewsub)
def helpme():
    print("Clicked on the help tab")
    a=msg.showinfo("Help",message="Harry will help you with this GUI")
def rate():
    print("Rate US: ")
    value=msg.askquestion("was your Experience is Good?")
    print(value)
    if value=="yes":
        m="Great! Rate us on Play Store"
        msg.showinfo("Message",message=m)
    else:
        nm="Tell us what went wrong, we will call you"
        msg.showinfo("Message",message=nm)
def Divya():
    ans=msg.askretrycancel("Divya se Dosti karogi?","Sorry! divya nahi banegi tumhari dost")
    if ans:
        print("Retry karne par bhi kuch nahi hoga")
    else:
        print("thank you for cancelling")    

help=tk.Menu(mainmenu,takefocus=0)
help.add_command(label="go to help",command=helpme)
help.add_command(label="Rate Us",command=rate)
help.add_command(label="Befriend Divya",command=Divya)
window.config(menu=mainmenu)
mainmenu.add_cascade(label="Help",menu=help)

window.mainloop()