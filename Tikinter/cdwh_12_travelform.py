#grid layout
import tkinter as tk
window=tk.Tk()
window.geometry("600x300")
window.title("Grid Layout: ")
label=tk.Label(text="Welcome to Fatema's Travel's",font=("Arial",20,"bold"))
label.grid()
name=tk.Label(window,text="Name: ")
phone=tk.Label(window,text="Phone Number: ")
gender=tk.Label(window,text="Gender: ")
emergency=tk.Label(window,text="Emergency Contact: ")
paymentmode=tk.Label(window,text="Payment Mode: ")
name.grid(row=3,column=2)
phone.grid(row=5,column=2)
gender.grid(row=7,column=2)
emergency.grid(row=9,column=2)
paymentmode.grid(row=11,column=2)
nameval=tk.StringVar()
phoneval=tk.StringVar()
genderval=tk.StringVar()
emergencyval=tk.StringVar()
payval=tk.StringVar()
def getvals():
    print("Name: ",nameval.get())

#check box
foodserviceval=tk.IntVar()
# Entry widget
nameentry=tk.Entry(window,textvariable=name)
phoneentry=tk.Entry(window,textvariable=phone)
genderentry=tk.Entry(window,textvariable=gender)
emergencyentry=tk.Entry(window,textvariable=emergency)
payentry=tk.Entry(window,textvariable=paymentmode)

nameentry.grid(row=3,column=6)
phoneentry.grid(row=5,column=6)
genderentry.grid(row=7,column=6)
emergencyentry.grid(row=9,column=6)
payentry.grid(row=11,column=6)

# check button
foodservice=tk.Checkbutton(text="Want to get your meal's: ",variable=foodserviceval)
foodservice.grid(row=13,column=6)
# button and packing it and asingining the commandto it
btn=tk.Button(text="Submit.",command=getvals).grid(row=17,column=5)
window.mainloop()