'''
Let us say your expense for every month are listed below,
January - 2200
February - 2350
March - 2600
April - 2130
May - 2190
Create a list to store these monthly expenses and using that find out,

1. In Feb, how many dollars you spent extra compare to January?
2. Find out your total expense in first quarter (first three months) of the year.
3. Find out if you spent exactly 2000 dollars in any month
4. June month just finished and your expense is 1980 dollar. Add this item to our monthly expense list
5. You returned an item that you bought in a month of April and
got a refund of 200$. Make a correction to your monthly expense list
based on this
'''

expenses=[2200,2350,2600,2130,2190]

print("1. feb mounth expenses: ",expenses[2])
print("2.",expenses[0]+expenses[1]+expenses[2])

for i in expenses:
    if(i==2200):
        print(i)
        break
else:
    print("not present")

expenses.insert(len(expenses),1980)
print(expenses)
expenses[4]=200
print(expenses)


heros=['spider man','thor','hulk','iron man','captain america']
print(len(heros))
heros.append('Black men')

heros.remove('Black men')
heros.insert(3,'Black men')
print(heros)
heros[1:3]=['doctor strange']
print(dir(heros))
heros.sort()
print(heros)

n=int(input("enter a number : "))
lst_odd=[]
for i in range(1,n+1):
    if(i%2==1):
        lst_odd.append(i)

print(lst_odd)
