print("class Methods in python")
class Studetn:
    college="SBES College of Science"
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno
    # def ChangeCollege(cls,newclgname):  #taking the first argument as an instance of class
    #     cls.college=newclgname    #not changing the class var
    @classmethod
    def ChangeCollege(cls,newclgname):  #taking the first argument class
        cls.college=newclgname #changing the class var 
    def Info(self):
        print("Name: ",self.name) 
        print("roll no: ",self.rollno) 
        print("college: ",self.college) 

st1=Studetn("fatema",22)
st1.Info()
st1.ChangeCollege("Vivekanand")
print("after changing the class var: ")
st1.Info()
print("Main college: ",Studetn.college)

print("Using the Class methods as an alternative constructor: ")
class Employee:
    def __init__(self,name,sl):
        self.name=name
        self.sal=sl
    #alternative constructor
    @classmethod
    def from_str(cls,str):
        strname=str.split("-")[0] 
        strsal=int(str.split("-")[1])
        #returning the object 
        return cls(strname,strsal)   
emp=Employee("Fatema",12000)
print("Name: ",emp.name) 
print("Sal: ",emp.sal) 
#now you want to pass the name and sal into a single string       
emp2=Employee.from_str("Amena-34500")
print("Name2: ",emp2.name) 
print("Sal2: ",emp2.sal) 

print("Date and time Example: ")
class DateandTime:
    def __init__(self,day,mont,year):
        self.day=day
        self.month=mont
        self.year=year
    def display(self):
        print(f"Day {self.day} Month {self.month} Year {self.year}")
    @classmethod
    def from_dot(cls,str):
        dotday=str.split(".")[0]        
        dotmonth=str.split(".")[1]        
        dotyear=str.split(".")[2]
        return cls(dotday,dotmonth,dotyear) 
    @classmethod
    def from_slash(cls,str):
        sday=str.split("/")[0]        
        smonth=str.split("/")[1]        
        syear=str.split("/")[2]
        return cls(sday,smonth,syear) 
    @classmethod
    def from_colon(cls,str):
        colday=str.split(":")[0]        
        colmonth=str.split(":")[1]        
        colyear=str.split(":")[2]
        return cls(colday,colmonth,colyear) 
    
d1=DateandTime(2,5,2005)
d1.display()
d2=DateandTime.from_dot("17.3.20000")
d2.display()
d3=DateandTime.from_colon("13:7:2023")
d3.display()
d4=DateandTime.from_slash("5/8/2009")
d4.display()

           