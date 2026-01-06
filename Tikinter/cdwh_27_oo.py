import tkinter as tk
window=tk.Tk()
window.title("Objected Oriented paradigm")
window.geometry("600x400")
# changiing the icon
window.wm_iconbitmap('calc.ico')
window.config(background="red")

width=window.winfo_screenwidth()
height=window.winfo_screenheight()

print(f'width: {width} Height: {height}')

#creating the closing btn
tk.Button(text="Close",command=window.destroy).pack()


window.mainloop()

