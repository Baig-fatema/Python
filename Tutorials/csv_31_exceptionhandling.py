print("Error handling in python: ")
try:
    a=5/0
    print(a)
except Exception as e:
    print(e)    

try:
    file=open('fatema.txt')
    print(file.read())
except Exception as e:
    print("Error! ",e)        

print("else and finally")
try:
    file=open('people-100.csv')
    a=badvar
    # a=90
    print(a)
except Exception as e:
    print(e)
else:
    print(file.read())
    file.close()    

try:
    file=open('people-100.csv')
    a=badvar
    # a=90
    print(a)
except Exception as e:
    print(e)
finally:
    file.close()

class FatemaException(Exception):
    msg="Error Found"

try:
    name="fatema"
    if(name=="fatema"):
        raise FatemaException
except FatemaException as e:
    print(e.msg)

