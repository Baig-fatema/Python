import tkinter
from PIL import ImageTk,Image
from tkinter import messagebox
import sqlite3

window=tkinter.Tk()
window.geometry("600x400")
window.title("Databases")

# con_cur.execute('''
# CREATE TABLE addresses (
#                 firstName text,
#                 lastName text,
#                 address text,
#                 City text,
#                 state text,
#                 Zipcode integer)''')
def submit():
    if(f_name.get()=="" or l_name.get()==""):
        messagebox.showerror("Error","First name Or Last name is required")
        return
    # add to data base
    con=sqlite3.connect('address_book.db')
    con_cur=con.cursor()
    # insert
    con_cur.execute("INSERT INTO addresses VALUES (:firstName,:lastName,:address,:City,:state,:Zipcode)",
                    {
                        "firstName":f_name.get(),
                        "lastName":l_name.get(),
                        "address":add.get(),
                        "City":city.get(),
                        "state":state.get(),
                        "Zipcode":zip.get()
                    })

    con.commit()
    con.close()
    # clear the text boxes
    f_name.delete(0,tkinter.END)
    l_name.delete(0,tkinter.END)
    add.delete(0,tkinter.END)
    city.delete(0,tkinter.END)
    state.delete(0,tkinter.END)
    zip.delete(0,tkinter.END)


# Show records
def Show():
    con=sqlite3.connect('address_book.db')
    con_cur=con.cursor()
    con_cur.execute("SELECT * FROM addresses")
    rows=con_cur.fetchall()
    records=""
    for i in rows:
        records+=str(i)+"\n"
    query_label=tkinter.Label(window,text=records)  
    query_label.grid(row=10,column=0,columnspan=2)  
    con.commit()
    con.close()


f_name=tkinter.Entry(window,width=30)
f_name.grid(row=0,column=2,padx=20,pady=10)

l_name=tkinter.Entry(window,width=30)
l_name.grid(row=1,column=2,padx=20,pady=10)

add=tkinter.Entry(window,width=30)
add.grid(row=2,column=2,padx=20,pady=10)

city=tkinter.Entry(window,width=30)
city.grid(row=3,column=2,padx=20,pady=10)

state=tkinter.Entry(window,width=30)
state.grid(row=4,column=2,padx=20,pady=10)

zip=tkinter.Entry(window,width=30)
zip.grid(row=5,column=2,padx=20,pady=10)


# text lable
f_name_label=tkinter.Label(window,text="First Name")
f_name_label.grid(row=0,column=1)

l_name_label=tkinter.Label(window,text="Last Name")
l_name_label.grid(row=1,column=1)
add_label=tkinter.Label(window,text="Address")
add_label.grid(row=2,column=1)
city_label=tkinter.Label(window,text="City")
city_label.grid(row=3,column=1)
state_label=tkinter.Label(window,text="State")
state_label.grid(row=4,column=1)
zip_label=tkinter.Label(window,text="Zip Code")
zip_label.grid(row=5,column=1)
# button
submit=tkinter.Button(window,bg="green",fg="white",font=("Arial",15,"bold"),text="Add Record to Database",command=submit)
submit.grid(row=7,column=1,columnspan=2,pady=10,padx=10,ipadx=100)
# show datab

query_btn=tkinter.Button(window,text="Show Records",bg="pink",fg="black",font=("Arial",15,"bold"),command=Show)
query_btn.grid(row=9,column=1,columnspan=2,pady=10,padx=10,ipadx=100)

window.mainloop()