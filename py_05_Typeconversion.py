#type conversion automatic

a=2
b=4.25
sum=a+b
print(sum, type(sum))

c="2"
# print(a+c) error 


#type casting  -  manually
s=a+int(c)
print(s,type(s))
s=a+float(c)
print(s,type(s))

a=3.14
a=str(a)
print(a,str(a))