import random
print("Random module in the Python")

value=random.random()
print(value)
print(value)
print(value)
print(random.randint(1,10))
print(random.randint(1,10))
print(random.randint(1,10))

val=random.choice([1,2,3,4,5,6])
print(val)
print(random.choice(["hii","bye","tie","try"]))
print(random.choices(["hii","bye","tie","try"],k=10))

deck =list(range(1,53))
print(deck)
print("shuffle the deck: ")
random.shuffle(deck)
print(deck)
print("Pick the 5 randomly unique cards from the deck")
hand=random.sample(deck,k=5)
print(hand)


print("use of the random module")
f_names=["jhon","Doe","Dalley","james","kames","barlin","memea","Abhi","Jayshri"]
l_names=["doe","Kirputi","fernandis","Hawkins","Bardin","Franklin","Jaye","Biradar"]
states=["AL","BL","KL","ML","AP","MP","RT","PB","KS","Up","ST"]
cities=["Arunganbsd","Ldhyina","Jalna","Kannad","Lahore","Delhi","Mumbai","Alibagh","Malegaon"]
for i in range(1,50):
    firstname=random.choice(f_names)
    lastname=random.choice(l_names)
    phone_num=f'{random.randint(100,999)}-555-{random.randint(1000,9999)}'
    pincode=random.randint(10000,99999)
    st=random.choice(states)
    city=random.choice(cities)
    street=random.randint(10,55)
    add=f'{street} st,{city}-{pincode},{st}'
    email=f'{firstname.lower()}{random.randint(1,10)}{lastname.lower()}@hotmail.com'

    print(f'"Name: "{firstname} {lastname}\nphone number:{phone_num}\nAddress:{add}\nEmail:{email}')
    print()
