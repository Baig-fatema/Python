import tkinter as tk
window=tk.Tk()
window.geometry("600x600+220+90")
#frame
frame=tk.Frame()
label=tk.Label(master=frame,text="This is Frame A",bg="#460284",width="30",fg="white")
label.pack()
frameb=tk.Frame()
labelb=tk.Label(master=frameb,text="This is Frame B",bg="#463209",width="30",fg="white")
labelb.pack()
frame.pack()
frameb.pack()
#frame with border 
border={
    "flat":tk.FLAT,
    "sunken":tk.SUNKEN,
    "raised":tk.RAISED,
    "groove":tk.GROOVE,
    "ridge":tk.RIDGE
}
for relief_name, relief in border.items():
    frame=tk.Frame(master=window,relief=relief,borderwidth=5)
    frame.pack(side=tk.LEFT) #move to left
    label=tk.Label(master=frame,text="Relief_name")
    label.pack()

#frames with diffirent color
frame=tk.Frame(master=window,width=100,height=100,bg="red") 
frame.pack(fill=tk.X)
#fill   
frame2=tk.Frame(master=window,width=100,height=10,bg="yellow")
frame2.pack(fill=tk.X)
frame3=tk.Frame(master=window,width=100,height=10,bg="blue")
frame3.pack(fill=tk.X)

window.mainloop()