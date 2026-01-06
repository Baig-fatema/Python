name=input("enter your name: ")
print("Good Afternoon",name)
print(f"good morning {name}")

letter='''Dear <|name|>, You are Selected! <|Date|>'''
letter=letter.replace("<|name|>",name)
import datetime
letter=letter.replace("<|Date|>",str(datetime.date.today()))
print(letter)

name="Harry is good   boy and  verry  funny"
print(name.find("  "))
name=name.replace("  "," ")
print(name)