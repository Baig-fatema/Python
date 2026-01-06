#list in py
# it is buitl in data type that store data
# it is simialr as array
#
marks=[35,67,87,9,45,23,12] #diffirent  datatype
print(type(marks)) #type list
print(marks)
# list are similar to string in python
#but string are immutable
#and list are mutable
str="Hello"
print(str[0])
#str[0]="y" error
#indexing in list
print(marks[0])
print(marks[1])
#list len
print(len(marks))
student=["karan",85,"aurangabade"] #list
print("Studetn: ",student)
print(len(student))
# list are mutable
student[0]="Fatema"
print("Student After Modifying: ",student)
#error index out of bound
# print(student[6])  range out of bound

# METHODS
# 1.List Slicing
# similar to string silicing
marks=[85,94,67,66,43]
print("Sub list",marks[1:4])
print("Sub list",marks[:4])
print("Sub list",marks[1:])
# negetiver index
print("Sub list",marks[-3:-1])

list=[2,1,3]
#.append() :add to last,it changes the original list
list.append(4)
print("Append: ",list)

#sort:it changes the original list
list.sort() #ascending
print("Sort: ",list)
#descending
list.sort(reverse=True)
print("Descending sort: ",list)
lai=["Banan","Apple","Mango"]
lai.sort()
print("Sort Friuts: ",lai)
ch=['d','e','q','a','b']
ch.sort()
print("Sorted char: ",ch)
ch.sort(reverse=True)
print("Reverserd char: ",ch)
#reverse
list.reverse()
print("Reverse",list)
lai.reverse()
print("Reverse Fruits: ",lai)

#insert(ind,ele):add elemnt at perticular index
list=[2,1,3]
list.insert(1,5)
print("List: ",list)

#remove:remove the first occurence of the element
list.remove(1)
print("Remove: ",list)
#pop :delte the value at perticular index
list.pop(1)
print("POP: ",list)
#count
list=[2,3,4,3,1,4,3,2,1]
co=list.count(1)
print("count: ",co)