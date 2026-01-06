print(" Reverse the String: ")
str="Hello World"
print("Original String is: ",str)
rev=""
i=len(str)-1
while i>=0:
    rev+=str[i]
    i=i-1

print("REverse: ",rev)
print("Reverse the list: ")
lst=[1,2,3,4,5,6,7]
print(lst)
lst.reverse()
print(lst)

print("reverse the number: ")
num=12345
print("Original =",num)
rev=0
while num!=0:
    a=num%10
    rev=int((rev*10)+a)
    num=int(num/10)
print("reverse: ",rev)
def palindrome(n):
    m=n
    rev=0
    while n!=0:
        a=n%10
        rev=int((rev*10)+a)
        n=int(n/10)
    if m==rev:
        print(f"{m} is palindrome.")
    else:
        print(f"{m} is not plindrome.")

n=121
palindrome(n)
n=1234
palindrome(n)