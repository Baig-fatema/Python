import tkinter as tk
from tkinter import ttk
import csv
from tkinter import messagebox
import sqlite3
window=tk.Tk()
window.title("Data Entry Form")
window.geometry('600x444')
window.minsize(height=444,width=600)
frame=tk.Frame(window)
frame.pack()

# retrieving the data
def submit():
    accept_cond=condition_btn_var.get()
    if(accept_cond=="Accepted"):
        firstName=first_name_entry.get()
        lastName=last_name_entry.get()
        if firstName and lastName:
            titletxt=title_combobox.get()
            age=age_spinbox.get()
            nationality=natinality_combobx.get()
            # print(firstName,"  ",lastName)
            number_of_sem=numbersem_spinbox.get()
            number_of_course=numbercourse_spinbox.get()
            #check box
            registration_status=registration_statusvar.get()
            fields=["FirstName","LastName","titletxt","age","nationality","number_of_sem","number_of_course","registration_status"]
            with open('dataentryform.csv',"a") as file:
                csv_write=csv.DictWriter(file,delimiter=',',fieldnames=fields)
                # csv_write.writeheader()
                row=[{"FirstName":firstName,"LastName":lastName,"titletxt":titletxt,"age":age,"nationality":nationality,"number_of_sem":number_of_sem,"number_of_course":number_of_course,"registration_status":registration_status}]
                print(row)
                csv_write.writerows(row)
        #    saving inside the database
            con=sqlite3.Connection("dataentryform.db")
            cur=con.cursor()
            table_create='''
                CREATE TABLE IF NOT EXISTS student_data
                (fname TEXT,lname TEXT,title TEXT,age INT,nationality TEXT,
                registration_status TEXT,num_courses INT,num_semesters INT)
                '''   
            con.execute(table_create)
            # insert
            data_insert='''
                 insert into student_data(fname,lname,title,age,
                 nationality,registration_status,num_courses,num_semesters)
                 values(?,?,?,?,?,?,?,?)
            '''
            data_insert_tuple=(firstName,lastName,titletxt,age,nationality,registration_status,number_of_course,number_of_sem)
            cur.execute(data_insert,data_insert_tuple)
            con.commit()
            con.close()

            

        else:
            messagebox.showwarning("Error!","First Name or Last Name Required.")
    else:
       messagebox.showerror("Error!","Terms and Conditions not Accepted.")



#saving user info
user_info_frame=tk.LabelFrame(frame,text="User Information",padx=20,pady=10)
user_info_frame.grid(row=0,column=0)

first_name_label=tk.Label(user_info_frame,text="First Name")
first_name_label.grid(row=0,column=0)

last_name_label=tk.Label(user_info_frame,text="Last Name")
last_name_label.grid(row=0,column=1)

first_name_entry=tk.Entry(user_info_frame)
last_name_entry=tk.Entry(user_info_frame)
first_name_entry.grid(row=1,column=0)
last_name_entry.grid(row=1,column=1)

title_lable=tk.Label(user_info_frame,text="Title")
title_combobox=ttk.Combobox(user_info_frame,values=[" ","Mr. ","Miss. ","Dr. "])
title_lable.grid(row=0,column=2)
title_combobox.grid(row=1,column=2)

age_lable=tk.Label(user_info_frame,text="Age")
age_spinbox=tk.Spinbox(user_info_frame,from_=18,to=110)

age_lable.grid(row=2,column=0)
age_spinbox.grid(row=3,column=0)

nationalality_lable=tk.Label(user_info_frame,text="Nationality")
natinality_combobx=ttk.Combobox(user_info_frame,values=["India","Africa","America","Pakistan","Austrilia","Korea"])
nationalality_lable.grid(row=2,column=1)
natinality_combobx.grid(row=3,column=1)
for widget in user_info_frame.winfo_children():
    widget.grid_configure(padx=10,pady=5)

    # 
course_info=tk.LabelFrame(frame)    
course_info.grid(row=1,column=0,sticky="news",padx=20,pady=10)

registration_label=tk.Label(course_info,text="Registration Status")

registration_statusvar=tk.StringVar(value="Not registered")
registration_check=tk.Checkbutton(course_info,text="Currently Registration",variable=registration_statusvar,onvalue="registered",offvalue="not registered")

registration_label.grid(row=0,column=0)
registration_check.grid(row=1,column=0)

numbercourse_lable=tk.Label(course_info,text="A Copmplited Courses")
numbercourse_spinbox=tk.Spinbox(course_info,from_=0,to="infinity")
numbercourse_lable.grid(row=0,column=1)
numbercourse_spinbox.grid(row=1,column=1)

numbersem_lable=tk.Label(course_info,text="A Semester")
numbersem_spinbox=tk.Spinbox(course_info,from_=0,to="infinity")
numbersem_lable.grid(row=0,column=2)
numbersem_spinbox.grid(row=1,column=2)

for widget in course_info.winfo_children():
    widget.grid_configure(padx=10,pady=5)


conditions_frame=tk.LabelFrame(frame,text="Terms and Conditions")    
conditions_frame.grid(row=2,column=0,padx=20,pady=10,sticky="news")
condition_btn_var=tk.StringVar(value="Not Accepted")
condition_btn=tk.Checkbutton(conditions_frame,text="I Accept the Terms and Conditions",variable=condition_btn_var,onvalue="Accepted",offvalue="Not Accepted")
condition_btn.grid(row=0,column=0)



# Button
button=tk.Button(frame,text="Submit",command=submit)
button.grid(row=3,column=0,sticky="news",padx=20,pady=10)










window.mainloop()