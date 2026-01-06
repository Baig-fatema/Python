import tkinter
from PIL import ImageTk,Image
from tkinter import messagebox
import sqlite3

window=tkinter.Tk()
window.geometry("600x400")
window.title("Using the Databses With the Kinter")

# create database
con=sqlite3.connect('address_book.db')
# create cursor
con_cur=con.cursor()
# create the table
con_cur.execute('''
CREATE TABLE addresses (
                firstName text,
                lastName text,
                address text,
                City text,
                state text,
                Zipcode integer)''')



# commit changes
con.commit()
# close connection
con.close()
window.mainloop()