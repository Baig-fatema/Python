# # # #find the largest number in the list
# # # l=[45,6,3,4100,678,459]
# # # l.sort(reverse=True)
# # # print(l)
# # # print("Largest:",l[0])
# # #reomve duplicate from the list
# # # l=[1,2,4,3,2,2,1,5]
# # # newlst=[]
# # # for i in l:
# # #     if newlst.__contains__(i):
# # #         continue
# # #     else:
# # #         newlst.append(i)
# # # print(newlst)                    
# # # def ispalidrome(num):
# # #     rev=0
# # #     while num!=0:
# # #         a=num%10
# # #         rev=int((rev*10)+a)
# # #         num=int(num/10)
# # #     return rev

# # # num   =121
# # # rev=ispalidrome(num)
# # # if(num==rev):
# # #     print("number is palindrome")
# # # else:
# # #     print("Number is not Palindrome")    
# # # def count(str):
# # #     upp=0
# # #     low=0
# # #     for i in str:
# # #         if i.isupper():
# # #             upp+=1
# # #         elif i.islower():
# # #             low+=1
# # #     print("Upper letters: ",upp) 
# # #     print("Lower Letters:",low)           
# # # s="Fatema"
# # # if __name__=="main":
# # #     count(s)
# # # import shutil as sh
# # # # from shutil import copyfile as cp
# # # path="E:\\pythonprog\\ApnaClgOneShort\\practice.txt"
# # # f=open(path,"r")
# # # data=f.read()
# # # print(data)
# # # lines=data.count("\n")
# # # print(lines)
# # # f.close()
# # # sh.copyfile(path,"demo1.txt")
# # class Raise(Exception):
# #     def __init__(self, msg="unsuitable datatype"):
# #         self.msg=msg
# #         super().__init__(msg)
        
# # a=10
# # b=int(input("enter any number:"))
# # try:
# #     ans=a/b
# #     print(ans)
# # except Exception as e:
# #     print(e)
# # print("end")
# # l=[1,2,3,4,5] 
# # try:
# #     print(l[9])
# # except Exception as e:
# #     print(e)
# # else:
# #     print("Not Handled")
# # finally:
# #     print("Finally always Executed..")    
# # print("Stop...")
# # x=123                   
# # try:
# #     y=int(input("Enter int number:"))
# #     print(type(y))
# #     if(type(y)==):
# #         print(x+y)
# #     else:
# #         raise Raise
# # except:
# #     print("Error:",Raise().msg)
# class Typo(ValueError):
#     def __init__(self, msg="Invalid Datatype"):
#         self.msg=msg
#         super().__init__(msg)
# x=123
# try:
#     y=int(input("enter the number: "))
#     print(x+y)
# except:
#     print(Typo().msg)
# print("end")        
# import numpy
# arr=numpy.array([[1,2,3],[4,5,6]])
# print(arr)
# print(type(arr))
# print(numpy.abs(arr))
# print(numpy.square(arr))
# print("sum:",numpy.sum(arr))
# print("max:",numpy.max(arr))
# print("min:",numpy.min(arr))
# # numpy.add([7,8,9],arr)
# # print(arr)
# newarr=numpy.add(arr,[7,8,9])
# print(newarr)
# arr=numpy.append(arr,[[7,8,9]])
# print(arr)
# import pandas
# from shutil import get_terminal_size
# pandas.read_csv("e:\\DataAnalysis\\Copy of 2023_02_18_EXCEL_002(1).xlsx",sep=" ")
import time
import re
l=[45,6,34,2,7,8,98,70,56,12,24,35,60,87]
even=filter((lambda x:x%2==0),l)
print(list(even))
print("Generate the fib series using the generator function: ")
def my_fib(num):
    x,y=0,1
    for i in range(num):
        yield x+y
        x,y=y,x+y
gen=my_fib(5)
for i in gen:
    print(i,end=" ")
print("WAP a Python Program to find the execution of function")
t1=time.perf_counter()
def Demo(n):
    sum=0
    for i in range(n):
        time.sleep(2) 
        sum+=i
    return sum     
add=Demo(5)
t2=time.time()-t1
print("Excution Time: ",t2)
print("Summition: ",add)
print("WAP python program to validate the email :")
email="fatema1012@gmail.com jhon@com  david.989@yahoo.com"
print(re.findall("[\w._%]{0-20}@[\w-].[A-Za-z]{2,3}",email))
print("phone validation")
l=["+91-1234567890","+91-9421790932","+91-7620681012","9908706754","89kjl0987","ghny656789n"]
for i in l:
    print(i," is valid") if re.findall("[+.\d{2}]-\d{10}",i) else print (i,"is not valid")

e="Fatema_1012@gmail.com" 
print(re.findall("[\w+$]\d@\d{4-6}.\d{0-3}",e))   