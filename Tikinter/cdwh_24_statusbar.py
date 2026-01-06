import tkinter as tk
window=tk.Tk()
window.title("Status bar ")
window.geometry("600x400")
def upload():
    import time
    statusvar.set("Busy...")
    sbar.update()
    time.sleep(3)
    statusvar.set("Ready Now")
statusvar=tk.StringVar()
statusvar.set("Ready")
sbar=tk.Label(window,textvariable=statusvar,relief="sunken",anchor="w")
sbar.pack(side="bottom",fill="x")

tk.Button(window,text="Upload",command=upload).pack()

window.mainloop()