print("SQLITE")
import sqlite3
# connections obj
con=sqlite3.connect("employee.db")
# cursor
var_c=con.cursor()
# create table
# var_c.execute('''CREATE TABLE employees (
#               firstname TEXT,lastname TEXT,pay INTEGER);''')

# insert
var_c.execute("insert into employees values ('Baig','Amena',90);")
var_c.execute("SELECT * FROM EMPLOYEES;")
# print(var_c.fetchall())

# 
class Emp:
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay

e1=Emp("Roman","Mirza",90)
e2=Emp("Sofiyan","Mirza",560)
e3=Emp("Uzaif","Mirza",880)

var_c.execute("insert into employees values(?,?,?)",(e1.first,e1.last,e1.pay))

var_c.execute("insert into employees values(:firstname,:lastname,:pay)",{"firstname":e2.first,"lastname":e2.last,"pay":e2.pay})

def InserEmployee(e3):
    with con:
        var_c.execute("insert into employees values(:firstname,:lastname,:pay)",{"firstname":e3.first,"lastname":e3.last,"pay":e3.pay})


def update_employee(fname,newname):
    with con:
        var_c.execute(f'''update employees set firstname={newname} where firstname={fname}
                      ''')
        

def Search(lname):
    var_c.execute(f"SELECT * FROM EMPLOYEES where lastname={lname}")
    print(var_c.fetchall())
def Delete_employee(fname,lname):
    with con:
        var_c.execute(f"delete from employees where firstname={fname} and lastname={lname}")
InserEmployee(e3)
# Search("Mirza")
# update_employee("Baig","Fatema")

# Delete_employee("Baig","Amena")
print(var_c.fetchall())



print(var_c.fetchall())

con.commit()
con.close()